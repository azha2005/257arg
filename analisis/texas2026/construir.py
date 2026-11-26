import json
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
BASE = "https://live.txelectionresults.com/"
RACES = ["2026-republican-primary/races/5", "2026-republican-primary-runoff/races/33715"]
NAMES = ["CORNYN", "PAXTON", "HUNT", "CANADY", "BENDER", "KHAN", "ADEFOPE", "BIERSCHWALE"]

def read_race(route, candidates):
    table, = pd.read_html(BASE + route)
    assert len(table) == 254
    result = table.set_index(("County", "County"), verify_integrity=True).sort_index()
    for name in candidates:
        assert (result[name]["Early"] + result[name]["E-day"] == result[name]["Total"]).all()
    assert (sum(result[name]["Total"] for name in candidates) == result["Total"]["Total"]).all()
    return result.drop(columns="Total", level=0)

primary = read_race(RACES[0], NAMES)
runoff = read_race(RACES[1], NAMES[:2])
assert primary.index.equals(runoff.index)
data = primary.join(runoff, lsuffix="_mar", rsuffix="_may")
data.columns = [f"{round_name}_{candidate.lower()}_{mode.lower()}"
                for round_name, table in [("mar", primary), ("may", runoff)]
                for candidate, mode in table.columns]
data.to_csv(HERE / "condados.csv", index_label="county")
rows = {county: [int(primary.loc[county, (name, "Total")]) for name in NAMES] +
                [int(runoff.loc[county, (name, "Total")]) for name in NAMES[:2]]
        for county in primary.index}
print([sum(values[i] for values in rows.values()) for i in range(10)])
template = (HERE / "visor.html.in").read_text(encoding="utf-8")
(HERE / "index.html").write_text(template.replace("__DATA__", json.dumps(rows)), encoding="utf-8")
