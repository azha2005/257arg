import csv
import json
import subprocess
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import mapbox_vector_tile

HERE = Path(__file__).resolve().parent
BASE = "https://tiles.votehub.com"
DATASET = "election_20261103_48-002"
CHOICES = ("james_talarico", "ken_paxton", "ted_brown", "write-in")

def download(url):
    return subprocess.check_output(["curl.exe", "-fsSL", "--retry", "2", "--max-time", "30", url])

def read_general(layer, pool):
    source = json.loads(download(f"{BASE}/api/layer-source?dataset={DATASET}&layer={layer}"))
    def tile(xy):
        x, y = xy
        url = BASE + source["tiles"][0].format(z=6, x=x, y=y)
        raw = download(url)
        return mapbox_vector_tile.decode(raw).get(layer, {}).get("features", []) if raw else []
    rows = {}
    for features in pool.map(tile, [(x,y) for x in range(12,16) for y in range(24,28)]):
        for feature in features:
            p = feature["properties"]
            key = p["geo_key"]
            row = (p["geo_source"], p.get("label",""), *(int(p.get("c_tot_"+name,0)) for name in CHOICES))
            assert key not in rows or rows[key] == row, key
            rows[key] = row
    print(layer, source["version"], len(rows), Counter(r[0] for r in rows.values()))
    for source_name in sorted({r[0] for r in rows.values()}):
        subset = {k:r for k,r in rows.items() if r[0]==source_name}
        print(source_name, next(iter(subset.items())), [sum(x) for x in zip(*(r[2:] for r in subset.values()))])
    return rows

def write_rows(name, header, rows):
    with (HERE/name).open("w",newline="",encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows((key,*row) for key,row in sorted(rows.items()))

if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=6) as pool:
        for layer in ("precinct","county"):
            rows = read_general(layer,pool)
            write_rows(f"votehub_general_{layer}.csv", ("geo_key","geo_source","label",*CHOICES),rows)
