"""Eje San Martín-Bolívar (OpenStreetMap) para los departamentos de la ciudad de 1815.

El bando del Cabildo del 12 de agosto de 1815 (Registro Nacional I, n.º 807, citado en DHA VIII, p. LXII) define el primer
departamento con dos líneas «desde la esquina de la plaza en la calle de las Torres»: una al poniente (Rivadavia, ya en
transcripciones/1829/calles_1769_osm.geojson) y otra al norte. La esquina se toma como la del Cabildo (Rivadavia y
San Martín), y la línea al norte, San Martín; su prolongación al sur es Bolívar. Entrada: respuesta de Overpass con los
ways highway «San Martín» y «Bolívar» de la caja (-34.64,-58.40,-34.58,-58.36), «out geom». © colaboradores de
OpenStreetMap, ODbL.

    python mapas/mapa1815/calles_1815_osm.py <overpass.json>
"""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'mapa1829'))
from calles_osm import central  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SAL = ROOT / 'transcripciones/1815/eje_sanmartin_bolivar_osm.geojson'


def main(src):
    d = json.loads(Path(src).read_text(encoding='utf-8'))
    pts = []
    for e in d['elements']:
        if e['tags'].get('name') in ('San Martín', 'Bolívar'):
            pts += [(g['lon'], g['lat']) for g in e['geometry'] if -58.385 < g['lon'] < -58.36]
    linea = central(pts, 'NS')
    SAL.write_text(json.dumps({'type': 'FeatureCollection', 'name': 'eje_sanmartin_bolivar_osm',
                               'atribucion': '© colaboradores de OpenStreetMap, ODbL',
                               'features': [{'type': 'Feature', 'properties': {'calle': 'San Martín-Bolívar', 'eje': 'NS',
                                                                               'vertices_osm': len(pts)},
                                             'geometry': {'type': 'LineString',
                                                          'coordinates': [[round(x, 6), round(y, 6)] for x, y in linea]}}]},
                              ensure_ascii=False), encoding='utf-8')
    print('San Martín-Bolívar', len(pts), 'vértices', len(linea), 'puntos')


if __name__ == '__main__':
    main(sys.argv[1])
