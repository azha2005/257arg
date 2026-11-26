"""Recorte del HGIS de las Indias para el Virreinato del Río de la Plata en 1808.

Fuente: Stangl, W., «Data: Territorial gazetteer for Spanish America, 1701-1808», Harvard Dataverse,
doi:10.7910/DVN/YPEU5E, archivo territorios-2023-10-27.rar (CC BY-NC-SA 4.0). La descarga completa (1,8 GB) queda
en descarga/, fuera de git; acá se versiona solo el recorte.

Salida:
  rio_de_la_plata_1808.geojson  61 jurisdicciones vigentes en 1808 dentro del Virreinato (nivel «Jurisdiccion»), más
                                las fronteras sin control colonial que no se pisan con ellas (Chaco, Bopis, Patagonia y
                                Tierra Magallánica). Puno no entra: en 1808 el HGIS ya lo pone en el Virreinato del Perú.
  contexto_1808.geojson         Chile, Perú y la América portuguesa, solo para el fondo del mapa.

    "C:/Users/JC/Desktop/Escritorio 26/mosaic_python-main/.venv/Scripts/python.exe" geometria/hgis_indias/recortar_1808.py
"""
import itertools
import json
import warnings
from pathlib import Path

import geopandas as gpd
import numpy as np
import shapely
from shapely.ops import unary_union

warnings.filterwarnings('ignore')
HERE = Path(__file__).resolve().parent
D = HERE / 'descarga/shp'
ANIO = 1808


def vigentes(nivel):
    g = gpd.read_file(D / f'{nivel}_merge.shp', encoding='latin1')
    return g[(g.START <= ANIO) & (g.END_ >= ANIO)].copy()


P = vigentes('Principal')
V = P[P.Entidad_ID == 'SURP0000'].geometry.iloc[0]
J = vigentes('Jurisdiccion')
J = J[J.geometry.intersection(V).area / J.geometry.area > 0.5]
assert len(J) == 61, len(J)
F = vigentes('Fronteras')
# Fronteras de Paraguay, Yerbales y Vaquerías y Yuracarés caen dentro de jurisdicciones (otra representación del mismo
# territorio): no se usan. Patagonia y Tierra Magallánica quedan fuera del polígono del Virreinato en el HGIS.
FR = ['FRCCLPBO', 'FRRPCHGU', 'FRRPCHBO', 'FRCCCHGU', 'FRRPCHLL', 'FRCEPAXX', 'FRCEXXXX']
F = F[F.Entidad_ID.isin(FR)]
assert len(F) == len(FR)
U = gpd.GeoDataFrame(gpd.pd.concat([J, F]), crs=J.crs)
U['geometry'] = [shapely.make_valid(x).buffer(0) for x in U.geometry]

# Patagonia del HGIS llega al Pacífico: se recorta a lo que no es Chile (la cordillera queda como límite)
CH = P[P.Entidad_ID == 'SUCH0000'].geometry.iloc[0]
U.loc[U.Entidad_ID == 'FRCEPAXX', 'geometry'] = U.loc[U.Entidad_ID == 'FRCEPAXX', 'geometry'].difference(CH.buffer(0))

# Controles: sin solapes de más de 0,0001 grado cuadrado entre unidades
gs = list(U.itertuples())
sol = [(a.Label, b.Label, a.geometry.intersection(b.geometry).area) for a, b in itertools.combinations(gs, 2)
       if a.geometry.intersects(b.geometry) and a.geometry.intersection(b.geometry).area > 1e-4]
assert not sol, sol

# Simplificación con topología compartida (~1 km), así los vecinos no se separan
geom = shapely.coverage_simplify(np.array(list(U.geometry), dtype=object), 0.01)
U['geometry'] = list(geom)
cols = ['Entidad_ID', 'Label', 'Nombre', 'Tipo', 'Nivel', 'Cabecera', 'START', 'END_', 'Wikilink']
out = U[cols + ['geometry']].rename(columns={'Entidad_ID': 'id', 'END_': 'END'})
out.to_file(HERE / 'rio_de_la_plata_1808.geojson', driver='GeoJSON', COORDINATE_PRECISION=4)

# Contexto: Chile, Perú y Portugal, recortados a la caja del mapa
caja = shapely.box(-82, -57, -40, -5)
E = vigentes('Extranjero')
ctx = [('Chile', CH), ('Perú', P[P.Entidad_ID == 'SUPE0000'].geometry.iloc[0]),
       ('América portuguesa', E[E.Entidad_ID == 'EXPO0000'].geometry.iloc[0])]
ctx = gpd.GeoDataFrame({'nombre': [n for n, _ in ctx]},
                       geometry=[shapely.make_valid(g).buffer(0).intersection(caja).simplify(0.03) for _, g in ctx], crs=J.crs)
ctx.to_file(HERE / 'contexto_1808.geojson', driver='GeoJSON', COORDINATE_PRECISION=3)
print(json.dumps({'unidades': len(out), 'jurisdicciones': len(J), 'fronteras': len(F),
                  'kb': round((HERE / 'rio_de_la_plata_1808.geojson').stat().st_size / 1024)}))
