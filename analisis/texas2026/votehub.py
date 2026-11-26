import csv,json,subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import mapbox_vector_tile

HERE = Path(__file__).resolve().parent
LAYERS = ("2026_tx_primary_precinct", "2026_tx_primary_roff_pct")
KEYS = ("John_Cornyn", "Ken_Paxton", "Wesley_Hunt", "ROther")
BASE = "https://geoserver.votehub.com/geoserver/gwc/service/tms/1.0.0/VoteHub:"

def tile(job):
    layer, x, y = job
    url = f"{BASE}{layer}@EPSG:900913@pbf/6/{x}/{y}.pbf"
    raw = subprocess.check_output(["curl.exe", "-sSL", "--retry", "2", "--max-time", "30", "-w", "%{http_code}", url])
    raw, status = raw[:-3], raw[-3:]
    if status == b"404":
        return []
    assert status == b"200", (url, status)
    return mapbox_vector_tile.decode(raw).get(layer, {}).get("features", []) if raw else []

def read_layer(layer, candidates, pool):
    rows = {}
    for features in pool.map(tile, [(layer, x, y) for x in range(12,16) for y in range(36,40)]):
        for feature in features:
            p = feature["properties"]
            key = p["GEO_KEY"]
            row = (p["L_County"], p.get("LABEL",""), *(int(p.get("C_TOT_"+name,0)) for name in candidates))
            if key in rows:
                assert rows[key] == row, (key, rows[key], row)
            rows[key] = row
    return rows

if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=6) as pool:
        primary = read_layer(LAYERS[0], KEYS, pool)
        runoff = read_layer(LAYERS[1], KEYS[:2], pool)
    for rows in (primary, runoff):
        print(len(rows),len({r[0] for r in rows.values()}),[sum(v) for v in zip(*(r[2:] for r in rows.values()))])
    print("Matched",len(primary.keys() & runoff.keys()))
    for rows, name, candidates in [(primary,"marzo",KEYS),(runoff,"mayo",KEYS[:2])]:
        with (HERE/f"votehub_{name}.csv").open("w",newline="",encoding="utf-8") as f:
            w=csv.writer(f)
            w.writerow(("geo_key","county","precinct",*candidates))
            w.writerows((key,*row) for key,row in sorted(rows.items()))

    from collections import defaultdict

    groups = defaultdict(list)
    unmatched = defaultdict(lambda: [0]*10)
    for key in sorted(primary.keys() | runoff.keys()):
        a, b = primary.get(key), runoff.get(key)
        if a and b:
            assert a[0] == b[0], key
            groups[a[0].upper()].append([*a[2:5], a[5], 0, 0, 0, 0, *b[2:]])
        else:
            row = a or b
            values = [*a[2:], 0, 0, 0, 0, 0, 0] if a else [0]*8 + list(b[2:])
            for i, value in enumerate(values):
                unmatched[row[0].upper()][i] += value

    for county, values in unmatched.items():
        groups[county].append(values)
    assert len(groups) == 254
    assert sum(sum(row[:8]) for rows in groups.values() for row in rows) == sum(sum(r[2:]) for r in primary.values())
    assert sum(sum(row[8:]) for rows in groups.values() for row in rows) == sum(sum(r[2:]) for r in runoff.values())
    template = (HERE / "visor.html.in").read_text(encoding="utf-8")
    template = template.replace("const votes = __DATA__;", "const votes = " + json.dumps(dict(sorted(groups.items()))) + ";")
    template = template.replace("[votes[county.value]] : Object.values(votes)", "votes[county.value] : Object.values(votes).flat()")
    template = template.replace("'Canady'", "'Otros'")
    template = template.replace("dentro de cada condado", "por precinto coincidente; las unidades sin correspondencia se agrupan dentro de cada condado")
    template = template.replace("https://live.txelectionresults.com/2026-republican-primary/races/5", "https://votehub.com/2026_tx_sen_rep")
    template = template.replace("https://live.txelectionresults.com/2026-republican-primary-runoff/races/33715", "https://votehub.com/2026_tx_sen_rep_runoff")
    template = template.replace('<a href="condados.csv">votos por condado y modalidad (CSV)</a>', '<a href="votehub_marzo.csv">CSV marzo</a> · <a href="votehub_mayo.csv">CSV mayo</a> · <a href="index.html">Versión por condado</a>')
    template = template.replace('<p><a href="precintos.html">Ver Sankey calculado por precinto con VoteHub</a></p>\n', '')
    template = template.replace('<p id="totals"></p>', f'<p>VoteHub por precinto · {len(primary.keys() & runoff.keys()):,} unidades coincidentes entre marzo y mayo (precintos y agregados de condado)</p><p id="totals"></p>')
    (HERE / "precintos.html").write_text(template, encoding="utf-8")
    print("Unmatched votes", [sum(values[i] for values in unmatched.values()) for i in range(10)])
