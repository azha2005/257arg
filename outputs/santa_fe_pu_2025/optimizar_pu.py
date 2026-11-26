"""Ajusta un distrito de Santa Fe con el grafo y los votos del Editor 257.

Minimiza los cambios de asignación en una banda de radios vecinos. Respeta
el 2 % de tolerancia poblacional del editor y exige una ventaja de 0,5 pp
sobre cada rival con las dos estimaciones de Diputados 2025.
"""

import argparse
from collections import deque
from pathlib import Path
import json

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csr_matrix


def payload(path):
    return json.loads(path.read_text(encoding="utf-8").strip().split("(", 1)[1][:-2])


def distances(graph, starts, allowed):
    dist = np.full(len(graph), len(graph), dtype=int)
    queue = deque(starts)
    dist[list(queue)] = 0
    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if allowed[neighbor] and dist[neighbor] == len(graph):
                dist[neighbor] = dist[node] + 1
                queue.append(neighbor)
    return dist


def components(graph, selected):
    pending = set(np.flatnonzero(selected))
    groups = []
    while pending:
        queue = [pending.pop()]
        for node in queue:
            for neighbor in graph[node]:
                if neighbor in pending:
                    pending.remove(neighbor)
                    queue.append(neighbor)
        groups.append(queue)
    return sorted(groups, key=lambda group: (-len(group), min(group)))


def election_rows(base, atlas):
    units = base["unidades"]
    for data, rows in (
        (base, [unit[4] for unit in units]),
        (atlas, [atlas["votos"][unit[0]] for unit in units]),
    ):
        election = next(item for item in data["elecciones"] if item["id"] == "25")
        parties = election["partidos"]
        offset = election["desde"]
        votes = np.array(rows, dtype=float)[:, offset : offset + len(parties)]
        yield parties, votes, parties.index("Provincias Unidas")


def optimize(graph, assignments, district, population, quota, results, margin, radius):
    original = assignments == district
    available = original | (assignments == 0)
    main = components(graph, original)[0]
    in_main = np.zeros(len(graph), dtype=bool)
    in_main[main] = True
    boundary = [node for node in main if any(not original[n] for n in graph[node])]
    depth = distances(graph, boundary, in_main)
    anchor = max(main, key=lambda node: (depth[node], -node))
    ring = distances(graph, np.flatnonzero(original), available)
    editable = available & ((~original & (ring <= radius)) | (in_main & (depth < radius)) | (original & ~in_main))
    editable[anchor] = False
    fixed = original & ~editable
    metrics = [population]
    limits = [(.98 * quota, 1.02 * quota)]
    for parties, votes, pu in results:
        total = votes.sum(axis=1)
        for rival in range(len(parties)):
            if rival != pu:
                metrics.append(votes[:, pu] - votes[:, rival] - margin * total)
                limits.append((0, np.inf))
    objective = np.where(original[editable], -1.0, 1.0)
    rows, lower, upper = [], [], []

    def constrain(coefficients, low, high):
        shift = coefficients[fixed].sum()
        rows.append(coefficients[editable])
        lower.append(low - shift)
        upper.append(high - shift)

    for coefficients, (low, high) in zip(metrics, limits):
        constrain(coefficients, low, high)

    print(f"Banda {radius}: {editable.sum()} radios editables", flush=True)
    for attempt in range(24):
        result = milp(
            objective,
            integrality=np.ones(len(objective)),
            bounds=Bounds(0, 1),
            constraints=LinearConstraint(csr_matrix(np.array(rows)), lower, upper),
            options={"time_limit": 12, "mip_rel_gap": 0.0},
        )
        if result.x is None:
            print(result.message, flush=True)
            return None
        candidate = fixed.copy()
        candidate[editable] = result.x > .5
        groups = components(graph, candidate)
        if len(groups) == 1:
            print(f"Solución con {attempt} rondas de cortes. {result.message}", flush=True)
            return candidate
        # Cada componente que no contiene el ancla debe conectar con alguno
        # de sus vecinos, o perder todos los radios que lo forman.
        for group in groups:
            if anchor in group:
                continue
            neighbors = {neighbor for node in group for neighbor in graph[node] if not candidate[neighbor]}
            coefficients = np.zeros(len(graph))
            coefficients[list(neighbors)] = len(group)
            coefficients[group] = -1
            constrain(coefficients, 0, np.inf)
    return None


def describe(selected, population, results):
    report = {"radios": int(selected.sum()), "poblacion": int(population[selected].sum())}
    for method, (parties, votes, pu) in zip(("circuito", "locales"), results):
        totals = votes[selected].sum(axis=0)
        winners = sorted(range(len(parties)), key=lambda party: -totals[party])
        report[method] = {
            "primeros": [[parties[i], round(float(totals[i]), 3), round(float(100 * totals[i] / totals.sum()), 4)]
                         for i in winners[:3]],
            "margen_pu_pp": round(float(100 * (totals[pu] - max(totals[i] for i in range(len(parties)) if i != pu))
                                       / totals.sum()), 4),
        }
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("datos", type=Path, help="carpeta datos del Editor 257 publicado")
    parser.add_argument("salida", type=Path)
    parser.add_argument("--distrito", type=int, default=1)
    parser.add_argument("--margen", type=float, default=.5, help="ventaja mínima en puntos porcentuales")
    parser.add_argument("--desbloquear", type=int, action="append", default=[])
    args = parser.parse_args()
    document = json.loads(args.plan.read_text(encoding="utf-8-sig"))
    if document["jurisdiccion"] != "21" or document["unidad"] != "radios":
        raise ValueError("Se necesita un plan por radios de Santa Fe.")
    if not 1 <= args.distrito <= document["bancas"] or not args.margen > 0:
        raise ValueError("Elegí un distrito válido y una ventaja estrictamente positiva.")
    if args.plan.resolve() == args.salida.resolve():
        raise ValueError("Usá otra ruta de salida para conservar el archivo de entrada.")
    base = payload(args.datos / "21-radios.js")
    atlas = payload(args.datos / "21-locales.js")
    if base["version"] != document["version"] or base.get("partesExtra"):
        raise ValueError("La base o el grafo de Santa Fe no coincide con el esperado.")
    locked = set(document.get("bloqueados", [])) - set(args.desbloquear)
    if args.distrito in locked:
        raise ValueError("El distrito a optimizar está bloqueado.")
    index = {unit[0]: i for i, unit in enumerate(base["unidades"])}
    if len(document["asignaciones"]) != len(index) or {row[0] for row in document["asignaciones"]} != index.keys():
        raise ValueError("Las asignaciones no cubren exactamente los radios de la base.")
    assignments = np.zeros(len(index), dtype=int)
    for code, district in document["asignaciones"]:
        assignments[index[code]] = district
    if not np.any(assignments == args.distrito):
        raise ValueError("El distrito necesita radios de partida.")
    graph = [[] for _ in index]
    for a, b in zip(base["vecinos"][::2], base["vecinos"][1::2]):
        graph[a].append(b)
        graph[b].append(a)
    population = np.array([unit[2] for unit in base["unidades"]])
    quota = population.sum() / document["bancas"]
    results = list(election_rows(base, atlas))
    for radius in (2, 3, 4):
        candidate = optimize(graph, assignments, args.distrito, population, quota, results, args.margen / 100, radius)
        if candidate is not None:
            break
    else:
        raise SystemExit("No se encontró un trazado factible en la banda de búsqueda.")
    previous = assignments == args.distrito
    before = describe(previous, population, results)
    after = describe(candidate, population, results)
    assert len(components(graph, candidate)) == 1
    assert abs(after["poblacion"] / quota - 1) <= .02
    assert all(after[method]["margen_pu_pp"] >= args.margen for method in ("circuito", "locales"))
    assert np.all((~candidate) | previous | (assignments == 0))
    after["desvio_poblacional_pct"] = round(100 * (after["poblacion"] / quota - 1), 4)
    after["agregados"] = int((candidate & ~previous).sum())
    after["quitados"] = int((previous & ~candidate).sum())
    document["bloqueados"] = sorted(locked)
    for row in document["asignaciones"]:
        i = index[row[0]]
        if candidate[i]:
            row[1] = args.distrito
        elif previous[i]:
            row[1] = 0
    args.salida.write_text(json.dumps(document, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print(json.dumps({"cuota": quota, "antes": before, "despues": after}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
