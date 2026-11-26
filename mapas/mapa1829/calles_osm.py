"""Ejes de las calles que fijan los límites parroquiales de 1769 (Briand), sacados de OpenStreetMap.

Entrada: respuesta JSON de Overpass (ways highway con esos nombres, «out geom»). Salida:
transcripciones/1829/calles_1769_osm.geojson, una línea central por calle (mediana de los vértices por franjas), recortada al
tramo porteño (los homónimos del conurbano quedan afuera). © colaboradores de OpenStreetMap, ODbL.

    python mapas/mapa1829/calles_osm.py <overpass.json>
"""
import json, statistics, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SAL = ROOT / 'transcripciones/1829/calles_1769_osm.geojson'

# nombre OSM -> (nombre del límite, orientación, filtro del tramo porteño que interesa)
CALLES = {
    'Hipólito Yrigoyen': ('Hipólito Yrigoyen', 'EO', lambda x, y: y > -34.625),
    'México': ('México', 'EO', lambda x, y: y > -34.63),
    'Paraguay': ('Paraguay', 'EO', lambda x, y: y > -34.61),
    'Avenida Rivadavia': ('Rivadavia', 'EO', lambda x, y: x > -58.40),
    'Maipú': ('Maipú-Chacabuco', 'NS', lambda x, y: y > -34.61),
    'Chacabuco': ('Maipú-Chacabuco', 'NS', lambda x, y: -34.64 < y < -34.6),
    'Uruguay': ('Uruguay', 'NS', lambda x, y: y > -34.612),
    'Piedras': ('Piedras', 'NS', lambda x, y: True),
    'San José': ('San José', 'NS', lambda x, y: True),
}
PASO = 0.0015


def central(pts, eje):
    # EO: latitud mediana por franja de longitud; NS: longitud mediana por franja de latitud
    k, v = (0, 1) if eje == 'EO' else (1, 0)
    fr = {}
    for p in pts:
        fr.setdefault(round(p[k] / PASO), []).append(p[v])
    out = []
    for b in sorted(fr):
        c = b * PASO
        out.append((c, statistics.median(fr[b])) if eje == 'EO' else (statistics.median(fr[b]), c))
    return out


def main(src):
    d = json.loads(Path(src).read_text(encoding='utf-8'))
    pts = {}
    for e in d['elements']:
        n = e['tags'].get('name')
        if n not in CALLES:
            continue
        lim, eje, ok = CALLES[n]
        pts.setdefault((lim, eje), []).extend((g['lon'], g['lat']) for g in e['geometry'] if ok(g['lon'], g['lat']))
    feats = []
    for (lim, eje), ps in pts.items():
        linea = central(ps, eje)
        feats.append({'type': 'Feature', 'properties': {'calle': lim, 'eje': eje, 'vertices_osm': len(ps)},
                      'geometry': {'type': 'LineString', 'coordinates': [[round(x, 6), round(y, 6)] for x, y in linea]}})
        print(lim, eje, len(ps), 'vértices', len(linea), 'puntos')
    SAL.write_text(json.dumps({'type': 'FeatureCollection', 'name': 'calles_1769_osm',
                               'atribucion': '© colaboradores de OpenStreetMap, ODbL', 'features': feats},
                              ensure_ascii=False), encoding='utf-8')


if __name__ == '__main__':
    main(sys.argv[1])
