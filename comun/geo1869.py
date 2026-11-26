"""Geometría compartida de los atlas del relevamiento 1809-1870: departamentos del censo de 1869 (Rodríguez y De Grande,
CEUR-CONICET), parroquias de la ciudad de Buenos Aires de 1864 (geometria/parroquias_capital_1864_1898/) y las ocho de 1829
(mapas/mapa1829/). Se corre con el Python del venv de Mosaic (geopandas)."""
import csv
import re
import unicodedata
from pathlib import Path

import geopandas as gpd
import shapely
from shapely.ops import unary_union

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'geometria/Base deptos 1869-2022'
PARR = ROOT / 'geometria/parroquias_capital_1864_1898'


def norm(s):
    s = unicodedata.normalize('NFD', str(s).lower())
    return re.sub(r'[^a-z0-9]', '', ''.join(c for c in s if not unicodedata.combining(c)))


def _limpia(g):
    return shapely.make_valid(g).buffer(0)


def deptos(prov_cod, anio=1869):
    """{nombre del SHP: geometría} de una provincia (código INDEC de dos cifras)."""
    g = gpd.read_file(BASE / f'Departamentos_{anio}.shp', encoding='utf-8')
    g = g[g.PROV_COD == prov_cod]
    return {r.DEPTO: _limpia(r.geometry) for r in g.itertuples()}


def provincias(anio=1869, excluir=()):
    """{código: contorno} de todas las provincias y territorios del SHP (para el contexto gris)."""
    g = gpd.read_file(BASE / f'Departamentos_{anio}.shp', encoding='utf-8')
    return {c: unary_union([_limpia(x) for x in s.geometry]).buffer(0) for c, s in g.groupby('PROV_COD') if c not in excluir}


def buenos_aires():
    """Partidos de 1869 ({nombre: geom}) y la ciudad de 1869 (unión de sus 20 secciones censales)."""
    ba = deptos('06')
    ciudad = unary_union(list(deptos('02').values())).buffer(0)
    return ba, ciudad


def parroquias(version='1864', trazo='base'):
    """Parroquias de la ciudad ({nombre: geom}); trazo 'base' (ajustado al límite del SHP de 1869) o 'lamina'."""
    f = PARR / (f'parroquias_{version}_base.shp' if trazo == 'base' else f'parroquias_{version}.shp')
    g = gpd.read_file(f)
    return {r.parroquia: _limpia(r.geometry) for r in g.itertuples() if r.tipo == 'parroquia'}


def parroquias_1829():
    g = gpd.read_file(ROOT / 'mapas/mapa1829/parroquias_1829_estimadas.geojson')
    if g.crs and g.crs.to_epsg() != 4326:
        g = g.to_crs(4326)
    return {r.parroquia: _limpia(r.geometry) for r in g.itertuples()}


def leer_csv(ruta):
    with open(ruta, encoding='utf-8') as f:
        return list(csv.DictReader(f))


# Nombres con tilde para los rótulos (el SHP de 1869 los trae sin tildes)
TILDES = {'Parana': 'Paraná', 'Colon': 'Colón', 'Federacion': 'Federación', 'Gualeguaychu': 'Gualeguaychú', 'Nogoya': 'Nogoyá',
          'Ischilin': 'Ischilín', 'Rio Cuarto': 'Río Cuarto', 'Chascomus': 'Chascomús', 'Moron': 'Morón', 'Lujan': 'Luján',
          'San Jose de Flores': 'San José de Flores', 'San Andres de Giles': 'San Andrés de Giles', 'Exaltacion de la Cruz': 'Exaltación de la Cruz',
          'Canuelas': 'Cañuelas', 'Bahia Blanca': 'Bahía Blanca', 'Junin': 'Junín', 'Loberia': 'Lobería', 'Tapalque': 'Tapalqué',
          'Tuyu': 'Tuyú', 'Ajo': 'Ajó', 'Juarez': 'Juárez', 'Martin Garcia': 'Martín García', 'San Martin': 'San Martín',
          'San Nicolas': 'San Nicolás', 'Concepcion': 'Concepción', 'Catedral Al Norte': 'Catedral al Norte',
          'Catedral Al Sur': 'Catedral al Sur', 'Barracas Al Norte': 'Barracas al Norte', 'Gnral. Belgrano': 'General Belgrano',
          'Gnral.San Martín': 'General San Martín', 'Independencia (Chamical)': 'Independencia', 'Villa Argentina (Chilecito)': 'Villa Argentina (Chilecito)'}


def bonito(n):
    return TILDES.get(n, n)


# ----------------------------------------------------------------------------- Buenos Aires: nombres de época -> partidos de 1869
def _alias_ba():
    return {norm(r['nombre_fuente']): (r['partido_1869'], r['criterio']) for r in leer_csv(ROOT / 'comun/alias_partidos_bsas.csv')}


def partido_1869(nombre, partidos):
    """Partido del SHP de 1869 que corresponde a un nombre de época, o None. Devuelve (nombre_shp, criterio)."""
    al = _alias_ba()
    k = norm(nombre)
    if k in al:
        return al[k]
    idx = {norm(p): p for p in partidos}
    if k in idx:
        return idx[k], 'mismo nombre'
    return None, None


def partidos_de(celda, partidos):
    """Celda que agrupa partidos («Lobos, Monte y Navarro»; «Sección IX (Lobos, Monte, ...)»): lista de (nombre, shp, criterio)."""
    s = celda
    if '(' in s:
        s = s[s.index('(') + 1:s.rindex(')')]
    partes = [p.strip() for p in re.split(r',|\by\b', s) if p.strip()]
    return [(p, *partido_1869(p, partidos)) for p in partes]


def vecindad(asignacion, partidos, excluir=(), grupos=None):
    """Partidos sin unidad de época asignados a la unidad con la que comparten más borde (como build_1827.py con Giles, Bragado,
    etc.): {partido: unidad}. Se repite hasta que no queda ninguno que toque una unidad asignada. Es una estimación."""
    asig = dict(asignacion)
    nuevos = {}
    estricto = bool(grupos)                    # con grupos: primero solo los que tocan una unidad de su grupo
    while True:
        cambio = False
        for p in sorted(set(partidos) - set(asig) - set(excluir)):
            borde, mismo = {}, {}
            for q, u in asig.items():
                l = partidos[p].buffer(0.002).intersection(partidos[q].buffer(0.002)).area
                if l > 0:
                    borde[u] = borde.get(u, 0) + l
                    if grupos and grupos.get(p) and grupos.get(p) == grupos.get(q):
                        mismo[u] = mismo.get(u, 0) + l
            if mismo:                          # con `grupos` (p. ej. la sección de 1827), primero los vecinos del mismo grupo
                borde = mismo
            elif estricto:
                continue
            if borde:
                u = max(borde, key=borde.get)
                asig[p] = nuevos[p] = u
                cambio = True
        if not cambio:
            if estricto:
                estricto = False
                continue
            return nuevos


def ba_unidades(asignacion, ciudad=None, vecinos=None):
    """Unidades de la provincia de Buenos Aires de 1869 para un póster.

    asignacion: {partido_1869: nombre de la unidad de época}. Los partidos de una misma unidad se funden.
    ciudad: None (la ciudad de 1869 entera como unidad «Ciudad»), 'parroquias' (parroquias de 1864) o un dict {nombre: geom}.
    Los partidos sin asignar quedan como unidades sueltas «sin correspondencia».
    Devuelve (unidades [dict(n, k, p, geom, partidos)], contorno de la provincia)."""
    ba, ciu = buenos_aires()
    grupos = {}
    for p, u in asignacion.items():
        assert p in ba, p
        grupos.setdefault(u, []).append(p)
    U = []
    if ciudad is None:
        U.append(dict(n='Ciudad', k='ciudad', p='Ciudad', geom=ciu, partidos=[]))
    else:
        piezas = parroquias('1864') if ciudad == 'parroquias' else ciudad
        for n, g in piezas.items():
            U.append(dict(n=bonito(n), k='parroquia', p='Ciudad', geom=g, partidos=[], clave=n))
    for u, ps in grupos.items():
        g = unary_union([ba[p] for p in ps]).buffer(0.0004).buffer(-0.0004)
        U.append(dict(n=u, k='unidad de época', p='Campaña', geom=g, partidos=sorted(ps)))
    for p, u in sorted((vecinos or {}).items()):
        U.append(dict(n=bonito(p), k='asignado por vecindad', p='Campaña', geom=ba[p], partidos=[p], unidad=u))
    for p in sorted(set(ba) - set(asignacion) - set(vecinos or {})):
        U.append(dict(n=bonito(p), k='partido de 1869 sin correspondencia', p='Sin correspondencia', geom=ba[p], partidos=[p]))
    contorno = unary_union([ciu] + list(ba.values())).buffer(0)
    return U, contorno


# ----------------------------------------------------------------------------- frontera bonaerense (como build_1827.py)
FRONT = ROOT / 'geometria/frontera_bsas_1827'
# Puntos de control del mapa escolar de avance de la frontera (los de geometria/frontera_bsas_1827/georef.py)
_CP = {'Buenos Aires': ((367, 124), (-58.38, -34.60)), 'Dolores': ((410, 270), (-57.68, -36.31)), 'Tandil': ((305, 348), (-59.13, -37.32)),
       'Mar del Plata': ((405, 410), (-57.55, -38.00)), 'Bahia Blanca': ((95, 456), (-62.27, -38.72)), 'Olavarria': ((227, 306), (-60.32, -36.89)),
       'Tres Arroyos': ((229, 432), (-60.28, -38.38)), 'Necochea': ((324, 451), (-58.74, -38.55))}
# Colores de las bandas del mapa (frontera.py): y1 hasta 1779, y2 la costa de 1818, o1 de 1822 a 1825, o2 de 1825 a 1826, o3 y
# siguientes después de 1826. La franja de 1779 a 1822 tiene un tono que no está en la paleta (texto y ríos encima).
_PAL = {'y1': (253, 237, 150), 'y2': (247, 220, 123), 'o1': (244, 185, 69), 'o2': (240, 165, 38), 'o3': (237, 146, 6), 'o4': (218, 135, 7),
        'o5': (199, 122, 6), 'agua': (205, 230, 245), 'gris': (220, 220, 220), 'blanco': (255, 255, 255)}


def _banda(clases, cierre=3):
    return _banda_c(tuple(clases), cierre)


import functools  # noqa: E402


@functools.lru_cache(maxsize=None)
def _banda_c(clases, cierre):
    """Polígono lon/lat de las bandas `clases` del mapa escolar (píxeles cerrados y georreferenciados)."""
    import numpy as np
    from PIL import Image
    from scipy import ndimage as ndi
    from shapely import affinity
    from shapely.geometry import box
    im = np.asarray(Image.open(FRONT / 'avance_frontera_mapa_escolar.png').convert('RGB')).astype(float)
    names = list(_PAL)
    P = np.array([_PAL[k] for k in names])
    d = ((im[:, :, None, :] - P[None, None]) ** 2).sum(-1)
    cls, dm = d.argmin(-1), d.min(-1)
    m = np.isin(cls, [names.index(k) for k in clases]) & (dm < 900)
    m = ndi.binary_closing(m, iterations=cierre)
    m = ndi.binary_fill_holes(m)
    lab, n = ndi.label(m)                      # solo la banda grande: los bordes antialiasados de ríos y rótulos caen en
    if n > 1:                                  # el mismo tono y dejaban tiras sueltas
        sz = ndi.sum(m, lab, range(1, n + 1))
        m = lab == (1 + sz.argmax())
    polys = []
    for y in range(m.shape[0]):
        dd = np.diff(np.r_[0, m[y].astype(int), 0])
        polys += [box(a, y, b, y + 1) for a, b in zip(np.where(dd == 1)[0], np.where(dd == -1)[0])]
    pix = unary_union(polys)
    A = np.array([[x, y, 1] for (x, y), _ in _CP.values()])
    L = np.array([g for _, g in _CP.values()])
    cx = np.linalg.lstsq(A, L[:, 0], rcond=None)[0]
    cy = np.linalg.lstsq(A, L[:, 1], rcond=None)[0]
    return affinity.affine_transform(pix, [cx[0], cx[1], cy[0], cy[1], cx[2], cy[2]]).buffer(0)


LINEAS_FRONTERA = ('1779', '1818', '1822', '1825', '1826', '1833')


@functools.lru_cache(maxsize=None)
def frontera_bsas(linea='1826'):
    """Territorio bonaerense dentro de la frontera (lon/lat), del mapa escolar de avance de la frontera georreferenciado.

    1826 (como build_1827.py): la línea de 1826 unida a la jurisdicción de Buenos Aires de 1788 del HGIS de las Indias (cubre el
    noreste, que el mapa tapa con texto y ríos). 1822 y 1825: la de 1826 menos las bandas de 1822-1826 o 1825-1826. 1833: suma
    la banda de 1826-1833. 1779: la jurisdicción de 1788 del HGIS, que sigue la línea de fuertes de 1779-1781, más la banda del
    mapa hasta 1779. 1818: la de 1779 más la costa de 1818 (Chascomús, Dolores). Todo cortado a la provincia de 1869.
    Devuelve (territorio, provincia de 1869 con la ciudad)."""
    assert linea in LINEAS_FRONTERA, linea
    ba, ciu = buenos_aires()
    prov = unary_union([ciu] + list(ba.values())).buffer(0)
    fr = gpd.read_file(FRONT / 'frontera_1826_mapa_escolar.geojson').geometry.iloc[0]
    hg = gpd.read_file(FRONT / 'hgis_indias_jurisdicciones_1787_1788.geojson')
    hba = hg[hg.Nombre == 'Buenos Aires'].geometry.iloc[0]
    if linea in ('1779', '1818'):
        partes = [hba, _banda(['y1'])] + ([_banda(['y2'])] if linea == '1818' else [])
        terr = unary_union(partes).buffer(0.01).buffer(-0.01).intersection(prov)
    else:
        terr = unary_union([fr, hba] + ([_banda(['y1', 'y2', 'o1', 'o2', 'o3'])] if linea == '1833' else [])).buffer(0.01).buffer(-0.01).intersection(prov)
    if linea in ('1822', '1825'):
        banda = _banda(['o1', 'o2'] if linea == '1822' else ['o2'])
        terr = terr.difference(banda.buffer(0.015)).buffer(0)
        # piezas sueltas que quedan del lado de afuera (entre la banda y la línea de 1826)
        terr = unary_union([q for q in getattr(terr, 'geoms', [terr]) if q.area > 0.05 or q.distance(banda) > 0.05]).buffer(0)
    # sin islas sueltas del mapa escolar lejos del territorio principal
    piezas = list(getattr(terr, 'geoms', [terr]))
    grande = max(piezas, key=lambda q: q.area)
    terr = unary_union([q for q in piezas if q.area > 0.05 or q.distance(grande) < 0.05]).buffer(0)
    # cada línea contiene a la anterior (restar bandas a la de 1826 recortaba bordes de la jurisdicción de 1788)
    k = LINEAS_FRONTERA.index(linea)
    if k:
        terr = unary_union([terr, frontera_bsas(LINEAS_FRONTERA[k - 1])[0]]).buffer(0)
    resto = prov.difference(terr)
    chicos = [q for q in getattr(resto, 'geoms', [resto]) if q.area < 0.5 and q.distance(terr) < 0.005]
    return unary_union([terr, *chicos]).buffer(0), prov


def _chaikin(coords, n):
    import numpy as np
    a = np.asarray(coords, dtype=float)
    for _ in range(n):
        if len(a) < 3:
            break
        p0, p1 = a[:-1], a[1:]
        pts = np.empty((2 * len(p0), 2))
        pts[0::2] = .75 * p0 + .25 * p1
        pts[1::2] = .25 * p0 + .75 * p1
        a = np.vstack([a[:1], pts[1:-1], a[-1:]])
    return a


def suavizar(caras, prov):
    """Bordes suavizados con topología compartida (copia de build_1827.py): la red de límites se corta en arcos y cada arco se
    suaviza una vez, así los vecinos no se separan ni se pisan. Los interiores (escalones de mensura de 1869 y píxeles de la
    frontera del mapa escolar) se redondean con Chaikin; la costa y el límite provincial solo se aligeran. caras: {clave: geom}."""
    import shapely.prepared
    from shapely.geometry import LineString
    from shapely.ops import linemerge, polygonize
    red = unary_union([c.boundary for c in caras.values() if not c.is_empty])
    borde = shapely.prepared.prep(prov.boundary.buffer(2e-5))
    ciudad = shapely.box(-58.75, -34.9, -58.15, -34.35)
    arcos = []
    lm = linemerge(red)
    for a in getattr(lm, 'geoms', [lm]):
        fino = ciudad.contains(a)
        if borde.contains(a):
            a = a.simplify(0.0006 if fino else 0.0025)
        elif fino:
            a = LineString(_chaikin(a.simplify(0.0006).coords, 2)).simplify(0.0002)
        else:
            a = LineString(_chaikin(a.simplify(0.012).coords, 3)).simplify(0.0015)
        arcos.append(a)
    nuevas = {k: [] for k in caras}
    for q in polygonize(unary_union(arcos)):
        k = max(caras, key=lambda k: caras[k].intersection(q).area)
        if caras[k].intersection(q).area == 0:
            k = max(caras, key=lambda k: caras[k].intersection(q.buffer(1e-3)).area)
        nuevas[k].append(q)
    return {k: unary_union(v).buffer(0) if v else caras[k] for k, v in nuevas.items()}


def tapar_rendijas(caras, t=0.003, limpiar=(), minimo=0.01):
    """El SHP de 1869 deja miles de rendijas entre partidos vecinos: el contorno y la frontera las dibujaban como puntos. Cierra el
    contorno (cierre morfológico de `t` grados, sin huecos chicos), da cada rendija a la cara que más la toca y, en las caras de
    `limpiar` (p. ej. la de fuera de la frontera), pasa las piezas sueltas de menos de `minimo` al vecino. Devuelve (caras, contorno)."""
    from shapely.geometry import Polygon
    todo = unary_union(list(caras.values())).buffer(0)
    cont = todo.buffer(t).buffer(-t)
    cont = unary_union([Polygon(p.exterior, [h for h in p.interiors if Polygon(h).area > 0.05]) for p in getattr(cont, 'geoms', [cont])]).buffer(0)
    cont = unary_union([cont, todo]).buffer(0)
    caras = dict(caras)
    for k in limpiar:
        g = caras[k]
        partes = list(getattr(g, 'geoms', [g]))
        grande = [q for q in partes if q.area >= minimo]
        chicas = [q for q in partes if q.area < minimo]
        caras[k] = unary_union(grande).buffer(0)
        for q in chicas:
            otros = {j: c.intersection(q.buffer(0.002)).area for j, c in caras.items() if j != k}
            j = max(otros, key=otros.get)
            if otros[j] > 0:
                caras[j] = unary_union([caras[j], q]).buffer(0)
            else:
                caras[k] = unary_union([caras[k], q]).buffer(0)
    hueco = cont.difference(unary_union(list(caras.values()))).buffer(0)
    for q in getattr(hueco, 'geoms', [hueco]):
        if q.is_empty:
            continue
        toca = {j: c.intersection(q.buffer(0.002)).area for j, c in caras.items()}
        j = max(toca, key=toca.get)
        caras[j] = unary_union([caras[j], q]).buffer(0)
    return caras, cont


def linea_frontera(terr, fuera, prov, minimo=0.02):
    """Línea de frontera para dibujar punteada: el borde del territorio que da a «fuera», sin los tramos que van por la costa
    o el límite provincial (dejaban guiones sueltos en el Delta y al sur de Bahía Blanca) ni los pedacitos."""
    li = terr.boundary.intersection(fuera.buffer(0.002)).difference(prov.boundary.buffer(0.01))
    return unary_union([g for g in getattr(li, 'geoms', [li]) if g.geom_type in ('LineString', 'MultiLineString') and g.length > minimo])
