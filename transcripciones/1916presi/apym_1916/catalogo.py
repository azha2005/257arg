"""Índice de búsqueda de actas de 1916. HCDN, series D y P."""
import csv
import json
import re
from pathlib import Path
from urllib.request import urlopen

BASE = Path(__file__).resolve().parent
CACHE = BASE.parents[2] / '_local/mas1916/apym1916.json'
SITIO = 'https://apym.hcdn.gob.ar'
if not CACHE.exists():
    CACHE.parent.mkdir(exist_ok=True, parents=True)
    with urlopen(SITIO + '/datos/expedientes/a/1916.json', timeout=60) as resp:
        datos = resp.read()
    json.loads(datos)
    CACHE.write_bytes(datos)
registros = json.loads(CACHE.read_bytes())
with (BASE / 'indice_1916.csv').open('w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, lineterminator='\n')
    w.writerow(['expediente','fecha_entrada','sumario','url_pdf_catalogo'])
    for r in registros:
        serie = {1: 'D', 3: 'P'}.get(r[2])
        if not serie or r[1] or not re.search(
                r'diploma|juez federal|junta (?:electoral|escrutadora)|escrutinio|elecci[oó]n|elecciones|padr[oó]n',
                r[4], re.I):
            continue
        exp = f'{r[0]}-{serie}-1916'
        url = f'{SITIO}/uploads/expedientes/pdf/{exp.lower()}.pdf' if r[12] & 1 else ''
        w.writerow([exp,r[5],r[4],url])
print(len(registros), 'fichas consultadas')
