"""Redibuja el distrito 1 de Santa Fe para que PU gane y el resto quede conectado."""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix, csr_matrix
from scipy.sparse.csgraph import dijkstra

from optimizar_pu import components, describe, distances, election_rows, payload


def coastal_seed(original, graph, population, outline):
    """Abre los pasos más cortos contra el límite y absorbe los huecos para orientar la búsqueda."""
    boundary_groups = components(graph, original & outline)
    selected = original.copy()
    for group in boundary_groups[1:]:
        selected[group] = False
    main = max(components(graph, selected), key=lambda group: population[group].sum())
    selected[:] = False
    selected[main] = True
    for pocket in components(graph, ~selected)[1:]:
        selected[pocket] = True
    return selected


def vote_metrics(population, results):
    metrics = [population]
    for parties, votes, pu in results:
        metrics.extend(votes[:, pu] - votes[:, rival] for rival in range(len(parties)) if rival != pu)
    return np.column_stack(metrics)


def optimize(original, template, eligible, graph, links, metrics, quota, rng):
    size = len(graph)
    boundary = [i for i in np.flatnonzero(template) if any(not template[j] for j in graph[i])]
    inside = distances(graph, boundary, template)
    deep = template & (inside < size)
    deep &= inside >= np.quantile(inside[deep], .75)
    root_district = int(rng.choice(np.flatnonzero(deep)))
    root_free = int(rng.choice(np.flatnonzero(~eligible & ~template)))
    roots = [root_district, root_free]

    mutable = eligible.copy()
    mutable[roots] = False
    fixed_district = template & ~mutable
    fixed_free = ~template & ~mutable
    variable = np.full(size, -1, dtype=int)
    variables = mutable.sum()
    variable[mutable] = np.arange(variables)
    row_numbers, column_numbers, values, lower_bounds, upper_bounds = [], [], [], [], []

    def constrain(nodes, coefficients, low, high=np.inf):
        offset = (fixed_district[nodes] * coefficients).sum()
        active = variable[nodes] >= 0
        row_numbers.extend([len(lower_bounds)] * active.sum())
        column_numbers.extend(variable[nodes[active]])
        values.extend(coefficients[active])
        lower_bounds.append(low - offset)
        upper_bounds.append(high - offset)

    for column, metric in enumerate(metrics.T):
        minimum = .98 * quota if column == 0 else 1
        maximum = 1.02 * quota if column == 0 else np.inf
        constrain(np.arange(size), metric, minimum, maximum)

    source, destination = links.T
    separation = np.where(template[source] == template[destination], 0., float(rng.choice([2, 15, 10000])))
    edge_cost = .05 + rng.uniform(0, 1.5, len(links)) + separation
    network = csr_matrix((edge_cost, (source, destination)), shape=(size, size))
    for district, fixed, root in ((True, fixed_district, root_district), (False, fixed_free, root_free)):
        distance = dijkstra(network, indices=root)
        sign = 1 if district else -1
        for node in np.flatnonzero(mutable | fixed):
            if node == root:
                continue
            closer = np.asarray([neighbor for neighbor in graph[node] if distance[neighbor] < distance[node]], dtype=int)
            if fixed[closer].any():
                continue
            closer = closer[mutable[closer]]
            # Todo radio de cada lado debe alcanzar otro del mismo lado con
            # distancia estrictamente menor. Las cadenas terminan en su raíz.
            nodes = np.r_[closer, node]
            coefficients = np.r_[np.full(len(closer), sign), -sign]
            constraint_minimum = 0 if district else 1 - len(closer)
            constrain(nodes, coefficients, constraint_minimum)

    matrix = coo_matrix((values, (row_numbers, column_numbers)),
                        shape=(len(lower_bounds), variables)).tocsc()
    cost = np.where(original[mutable], -1., 1.) + .001 * rng.random(variables)
    result = milp(cost, integrality=np.ones(variables), bounds=Bounds(0, 1),
                  constraints=LinearConstraint(matrix, lower_bounds, upper_bounds),
                  options={"time_limit": 6, "mip_rel_gap": .08})
    if result.x is None:
        return None
    selected = fixed_district.copy()
    selected[mutable] = result.x > .5
    assert len(components(graph, selected)) == len(components(graph, ~selected)) == 1
    totals = metrics[selected].sum(axis=0)
    if .98 * quota <= totals[0] <= 1.02 * quota and np.all(totals[1:] >= 1 - 1e-8):
        return selected
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("datos", type=Path, help="carpeta datos del Editor 257")
    parser.add_argument("salida", type=Path)
    parser.add_argument("--preservar-radios-d2", action="store_true",
                        help="deja sin asignar todos los radios que eran del distrito 2")
    parser.add_argument("--intentos", type=int, default=16)
    args = parser.parse_args()
    if args.plan.resolve() == args.salida.resolve():
        parser.error("Elegí otro nombre para el JSON de salida.")
    document = json.loads(args.plan.read_text(encoding="utf-8-sig"))
    base = payload(args.datos / "21-radios.js")
    atlas = payload(args.datos / "21-locales.js")
    if document["jurisdiccion"] != "21" or document["unidad"] != "radios" or base["version"] != document["version"]:
        parser.error("Se necesita un JSON de radios de Santa Fe compatible con la base.")
    if base["partesExtra"]:
        parser.error("Esta versión trabaja con un nodo de continuidad por radio.")

    units = base["unidades"]
    index = {unit[0]: i for i, unit in enumerate(units)}
    assignments = dict(document["asignaciones"])
    if assignments.keys() != index.keys() or len(document["asignaciones"]) != len(index) or set(assignments.values()) - {0, 1, 2}:
        parser.error("Se espera un plan con solo los distritos 1 y 2 dibujados.")
    labels = np.array([assignments[unit[0]] for unit in units])
    original = labels == 1
    edges = np.array(base["vecinos"]).reshape(-1, 2)
    links = np.vstack((edges, edges[:, ::-1]))
    graph = [[] for _ in units]
    for first, second in edges:
        graph[first].append(second)
        graph[second].append(first)
    if len(components(graph, original)) != 1 or len(components(graph, np.ones(len(units), dtype=bool))) != 1:
        parser.error("La búsqueda necesita un distrito 1 y un grafo provincial conectados de partida.")

    population = np.array([unit[2] for unit in units])
    quota = population.sum() / document["bancas"]
    results = list(election_rows(base, atlas))
    metrics = vote_metrics(population, results)
    outline = np.zeros(len(units), dtype=bool)
    outline[[i for i, length in base["exteriorPartes"] if length > 1e-5]] = True
    coastal = coastal_seed(original, graph, population, outline)
    outward = distances(graph, np.flatnonzero(original | coastal), np.ones(len(units), dtype=bool))
    eligible = outward <= 3
    if args.preservar_radios_d2:
        eligible &= labels != 2
        coastal[labels == 2] = False

    rng = np.random.default_rng(257)
    for attempt in range(args.intentos):
        template = coastal if attempt % 4 != 3 else original
        selected = optimize(original, template, eligible, graph, links, metrics, quota, rng)
        if selected is not None:
            break
    else:
        raise SystemExit("No se encontró un trazado factible en esta banda de búsqueda.")

    for row in document["asignaciones"]:
        row[1] = int(selected[index[row[0]]])
    document["bloqueados"] = sorted(set(document.get("bloqueados", [])) - {2})
    args.salida.write_text(json.dumps(document, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print(json.dumps({
        "cuota": float(quota), "cambios_distrito_1": int(np.count_nonzero(selected != original)),
        "radios_libres": int((~selected).sum()),
        "circuitos_con_radios_libres": len({unit[1] for unit, assigned in zip(units, selected) if not assigned}),
        "radios_del_distrito_2_reasignados_al_1": int(np.count_nonzero((labels == 2) & selected)),
        "resultado": describe(selected, population, results),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
