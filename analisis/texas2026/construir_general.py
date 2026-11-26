import csv
import json
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

HERE = Path(__file__).resolve().parent

def read(name):
    with (HERE / f"votehub_{name}.csv").open(encoding="utf-8", newline="") as file:
        rows = csv.reader(file)
        next(rows)
        return {key: (tag, label, list(map(int, votes))) for key, tag, label, *votes in rows}

dem, rep, runoff = map(read, ("dem_marzo", "marzo", "mayo"))
general, counties = map(read, ("general_precinct", "general_county"))
general_precinct = {key: r for key,r in general.items() if r[0] == "us_precincts_general_2026"}
county_ids = {r[1].casefold(): key for key, r in counties.items()}
precinct_counties = {key[:5] for key in general_precinct}

def assemble(sources, widths):
    result = defaultdict(list)
    matched = set.intersection(*(set(source) for source in sources))
    # Only exact shared precinct IDs qualify. County rows and unmatched precincts
    # are reconciled in one remainder for each county.
    matched = {key for key in matched if key in general_precinct}
    residual = defaultdict(lambda: [[0]*n for n in widths])
    for stage, source in enumerate(sources):
        for key, (tag, _, values) in source.items():
            if key not in matched:
                fips = key[:5] if key[:5] in counties else county_ids[tag.casefold()]
                target = residual[fips][stage]
                for i,value in enumerate(values):
                    target[i] += value
    for key in sorted(matched):
        result[counties[key[:5]][1]].append([source[key][2] for source in sources])
    for fips, (_, county, official) in counties.items():
        # November's county layer is the benchmark. The precinct layer can
        # omit residual ballots or use a county fallback for the entire county.
        remaining = [a-b for a,b in zip(official, [sum(s[-1][i] for s in result[county]) for i in range(4)])]
        assert min(remaining) >= 0, (county, remaining)
        residual[fips][-1] = remaining
        if any(map(sum,residual[fips])):
            result[county].append(residual[fips])
        assert [sum(s[-1][i] for s in result[county]) for i in range(4)] == official
    for stage, source in enumerate(sources[:-1]):
        assert sum(sum(row[stage]) for rows in result.values() for row in rows) == sum(sum(r[2]) for r in source.values())
    assert len(result) == 254
    return dict(sorted(result.items())), len(matched)

dem_data, dem_matched = assemble((dem, general_precinct), (3,4))
super_data, super_matched = assemble((dem,rep,runoff,general_precinct), (3,4,2,4))
print("Counties with November precincts",len(precinct_counties), "matched", dem_matched, super_matched)
def estimate(pairs):
    origins = np.array([a for a, b in pairs], dtype=float)
    targets = np.array([b for a, b in pairs], dtype=float)
    shape = origins.shape[1], targets.shape[1]
    scale = targets.sum()

    def objective(flat):
        rates = flat.reshape(shape)
        predicted = np.maximum(origins @ rates, 1e-12)
        return -(targets * np.log(predicted)).sum() / scale, (-(origins.T @ (targets / predicted)) / scale).ravel()

    constraints = np.repeat(np.eye(shape[0]), shape[1], axis=1)
    fit = minimize(objective, np.full(shape, 1 / shape[1]).ravel(), jac=True,
                   method="SLSQP", bounds=[(1e-8, 1)] * np.prod(shape),
                   constraints={"type": "eq", "fun": lambda x: constraints @ x - 1,
                                "jac": lambda x: constraints}, options={"ftol": 1e-9, "maxiter": 1000})
    assert fit.success, fit.message
    return fit.x.reshape(shape).tolist()


def observed_pairs(rows, full):
    first, second = [], []
    for units in rows.values():
        for row in units:
            dem, nov = row[0], row[-1]
            if full:
                _, rep, may, _ = row
                total = max(sum(dem) + sum(rep), sum(dem) + sum(may), sum(nov))
                pool = total - sum(dem)
                first.append((rep + [pool - sum(rep)], may + [pool - sum(may)]))
                second.append((dem + may + [pool - sum(may)], nov + [total - sum(nov)]))
            else:
                total = max(sum(dem), sum(nov))
                second.append((dem + [total - sum(dem)], nov + [total - sum(nov)]))
    return ([estimate(first)] if full else []) + [estimate(second)]


template = (HERE/"general_visor.html.in").read_text(encoding="utf-8")
for name, rows, matched, full in [
    ("democrata",dem_data,dem_matched,False),("super_sankey",super_data,super_matched,True)
]:
    config = dict(full=full, matched=matched, precinctCounties=len(precinct_counties), rows=rows, rates=observed_pairs(rows, full))
    (HERE/f"{name}.html").write_text(template.replace("__DATA__", json.dumps(config,separators=(",",":"))),encoding="utf-8")


