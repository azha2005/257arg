"""Buenos Aires 1815: elección de electores y de los siete diputados al Congreso de Tucumán (voto popular por mesa).

Fuentes: Sesiones de la Junta Electoral de Buenos Aires (1815-1820), Documentos para la Historia Argentina t. VIII
(FFyL-UBA, 1917; Internet Archive sesionesdelajunt00buen): actas primarias de campaña (pp. 1-19), escrutinio de la ciudad
(p. 20) y boletas de la Junta Electoral del 22 de agosto (pp. 23-29). Galimberti (Anuario IEHS 36(1), 2021, cuadro 7;
2009, cuadro 1; Trabajos y Comunicaciones 54, 2021, nota 9) y Garavaglia (Boletín Ravignani 27, 2005). Transcripciones en
transcripciones/1815/. Geometría: partidos del censo de 1869 agrupados por mesa; frontera = jurisdicción de Buenos Aires
de 1808 del HGIS de las Indias (geometria/hgis_indias/).

    "C:/Users/JC/Desktop/Escritorio 26/mosaic_python-main/.venv/Scripts/python.exe" mapas/mapa1815/build_1815.py
"""
import csv, html, json, math, re, unicodedata
from collections import Counter
from pathlib import Path

import geopandas as gpd
import shapely
import shapely.ops
import shapely.prepared
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TR = ROOT / 'transcripciones/1815'
SHP = ROOT / 'geometria/Base deptos 1869-2022/Departamentos_1869.shp'
HG = ROOT / 'geometria/hgis_indias/rio_de_la_plata_1808.geojson'
esc = html.escape


def norm(s):
    s = unicodedata.normalize('NFD', str(s).lower())
    return re.sub(r'[^a-z0-9]', '', ''.join(c for c in s if not unicodedata.combining(c)))


def leer(nombre):
    with open(TR / nombre, encoding='utf-8') as f:
        return list(csv.DictReader(f))


MESAS = leer('mesas_1815.csv')
VOTOS = leer('votos_mesa_1815.csv')
CIUDAD = leer('escrutinio_ciudad_1815.csv')
ELECT = leer('electores_1815.csv')
BOL = leer('boletas_1815.csv')
REG = leer('regulacion_1815.csv')
OTRAS = leer('otras_votaciones_1815.csv')
assert sum(int(m['votantes']) for m in MESAS if m['votantes']) == 2718          # Galimberti 2021, cuadro 7
for m in VOTOS:
    pass
POR_MESA = {}
for v in VOTOS:
    POR_MESA.setdefault(v['mesa'], []).append(v)
for m, vv in POR_MESA.items():   # las cifras por candidato cierran con el total de la mesa (salvo la sección IX, ver abajo)
    tot = next(int(x['votantes']) for x in MESAS if x['mesa'] == m)
    s = sum(int(x['votos']) for x in vv)
    assert s == tot or m.startswith('San Vicente'), (m, s, tot)
ELECTOS = [r['votado'] for r in REG if r['electo'] == 'si']
assert len(ELECTOS) == 7 and len(ELECT) == 23
BOLETA = {}
for r in BOL:
    BOLETA.setdefault(r['elector'], []).append(r['votado'])
SECC_ROM = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX']
ELEC_SECC = {}
for e in ELECT:
    ELEC_SECC.setdefault(e['seccion'], []).append(e['elector'])

# ------------------------------------------------------------------ Riachuelo
# El SHP de 1869 lleva el borde sur de la ciudad y de Flores en una recta o casi, hasta 1 km al sur del río. Se cambia por el
# Riachuelo de las láminas municipales (geometria/parroquias_capital_1864_1898, trazo «lamina»): el de 1864 en el frente de
# la ciudad y el de 1896, que coincide con él ahí, río arriba hasta el puente de La Noria, vértice sur de Flores en el SHP
# de 1869: toda la frontera sur de Flores. Lo que queda al sur del río pasa a Magdalena y Quilmes (Barracas al Sud); lo que queda al norte, a la ciudad si
# cae en la lámina de 1864 y si no a Flores. Solo en la franja del río (ZRIA); el resto de los límites no se toca.
LAM = ROOT / 'geometria/parroquias_capital_1864_1898'
# El último kilómetro, de la Vuelta de Rocha a la boca, queda como en el SHP de 1869: ahí ya sigue la orilla (con la Vuelta de
# Rocha) y la lámina corre el río unos 300 m dentro de Barracas al Sud. El corte (x = -58.3622) cae donde los dos trazos se
# cruzan (-58.3630 y -58.3614), así no queda escalón.
NORIA, BOCA = (-58.4620, -34.7051), (-58.3530, -34.6368)
ZRIA = shapely.box(-58.468, -34.73, -58.3622, -34.625)


def _contorno_lamina(anio):
    g = gpd.read_file(LAM / f'parroquias_{anio}.shp').to_crs(4326)
    u = unary_union([shapely.make_valid(x).buffer(0) for x in g.geometry]).buffer(0)
    return max(getattr(u, 'geoms', [u]), key=lambda p: p.area)


def _riachuelo():
    c64, c96 = _contorno_lamina(1864), _contorno_lamina(1896)
    ex = list(c96.exterior.coords)[:-1]
    i, j = (min(range(len(ex)), key=lambda k: math.hypot(ex[k][0] - p[0], ex[k][1] - p[1])) for p in (NORIA, BOCA))
    a = ex[i:j + 1] if i < j else ex[i:] + ex[:j + 1]
    b = (ex[j:] + ex[:i + 1] if i < j else ex[j:i + 1])[::-1]
    tramo = a if max(y for _, y in a) < max(y for _, y in b) else b          # el camino del sur, no el que da la vuelta
    assert max(y for _, y in tramo) < -34.63 and math.hypot(tramo[0][0] - NORIA[0], tramo[0][1] - NORIA[1]) < 1e-3
    # el frente de la ciudad es el de 1864: comprobar que la lámina de 1896 lo repite
    rio = shapely.LineString(tramo)
    frente = rio.intersection(c64.exterior.buffer(3e-4))
    assert frente.length > 0.03, frente.length
    # polígono «al norte del río»: Noria → Boca por el río, cerrado por el norte; al oeste de La Noria sigue el borde SO de Flores
    norte = shapely.Polygon([(-58.70, -34.525)] + tramo + [(-58.30, -34.60), (-58.30, -34.30), (-58.70, -34.30)]).buffer(0)
    return rio, norte, c64


def _astillas(G, ks, minimo=1e-6):
    """Pedazos sueltos de menos de `minimo` grados² de las unidades `ks`: al vecino de `ks` con más borde común."""
    for k in ks:
        partes = list(getattr(G[k], 'geoms', [G[k]]))
        chicas = [p for p in partes if p.area < minimo]
        if not chicas or len(chicas) == len(partes):
            continue
        G[k] = unary_union([p for p in partes if p.area >= minimo])
        for p in chicas:
            otros = [(p.buffer(1e-6).intersection(G[o].boundary).length, o) for o in ks if o != k]
            L, o = max(otros)
            if L > 0:
                G[o] = unary_union([G[o], p]).buffer(0)
    return G


def con_riachuelo(ciu, flo, myq):
    rio, norte, c64 = _riachuelo()
    sur, nz = ZRIA.difference(norte), ZRIA.intersection(norte)
    gana = myq.intersection(nz)
    oeste = shapely.box(-58.70, -34.80, -58.4165, -34.30)       # al oeste del límite occidental de la lámina de 1864
    gana_c = gana.intersection(c64).union(gana.difference(c64).difference(oeste))
    G = {'c': ciu.difference(sur).union(gana_c).buffer(0),
         'f': flo.difference(sur).union(gana.difference(gana_c)).buffer(0),
         'm': myq.difference(nz).union(ciu.intersection(sur)).union(flo.intersection(sur)).buffer(0)}
    G = _astillas(G, 'cfm')
    # rendijas de área casi cero entre el SHP de 1869 y la lámina, dentro de cada unidad: se rellenan
    G = {k: unary_union([shapely.Polygon(p.exterior, [h for h in p.interiors if shapely.Polygon(h).area > 1e-6])
                         for p in getattr(g, 'geoms', [g])]) for k, g in G.items()}
    return G['c'], G['f'], G['m']


# ------------------------------------------------------------------ geometría
def _geometria():
    g = gpd.read_file(SHP, encoding='utf-8')
    g = g[g.PROV_COD.isin(['06', '02'])]
    geo = {norm(r.DEPTO): shapely.make_valid(r.geometry).buffer(0) for r in g.itertuples()}
    ciudad_k = [k for k in geo if k.startswith('seccion')]
    usados = set(ciudad_k)
    GEOM = {'Ciudad': unary_union([geo[k] for k in ciudad_k]).buffer(0.0004).buffer(-0.0004)}
    for m in MESAS:
        if m['mesa'] == 'Patagones':
            continue
        ks = [norm(x) for x in m['partidos_1869'].split(';')]
        for k in ks:
            assert k in geo and k not in usados, (m['mesa'], k)
        usados |= set(ks)
        GEOM[m['mesa']] = unary_union([geo[k] for k in ks]).buffer(0.0004).buffer(-0.0004)
    _cfm = ('Ciudad', 'San José de Flores', 'Magdalena y Quilmes')
    _antes = unary_union([GEOM[k] for k in _cfm])
    GEOM.update(zip(_cfm, con_riachuelo(*(GEOM[k] for k in _cfm))))
    assert abs(unary_union([GEOM[k] for k in _cfm]).area - _antes.area) < 1e-6
    PROV = unary_union(list(geo.values())).buffer(0)
    hg = gpd.read_file(HG)
    TERR = hg[hg.id == 'JURPBABA'].geometry.iloc[0].buffer(0).intersection(PROV)
    _resto_fr = PROV.difference(TERR)
    _chicos = [q for q in getattr(_resto_fr, 'geoms', [_resto_fr]) if q.area < 0.5 and q.distance(TERR) < 0.01]
    TERR = unary_union([TERR, *_chicos]).buffer(0)
    for k in list(GEOM):
        GEOM[k] = GEOM[k].intersection(TERR).buffer(0)
    _pat = hg[hg.id == 'JURPPGPG'].geometry.iloc[0]
    GEOM['Patagones'] = unary_union([q for q in getattr(_pat, 'geoms', [_pat]) if q.centroid.y > -41.5]).buffer(0)
    RESTO = TERR.difference(unary_union([v for k, v in GEOM.items() if k != 'Patagones'])).buffer(0)
    FUERA = PROV.difference(TERR).difference(GEOM['Patagones']).buffer(0)
    NOMBRES = ['Ciudad'] + [m['mesa'] for m in MESAS]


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
        """Igual que en mapa1827: arcos entre nodos suavizados una sola vez, así los vecinos no se separan."""
        from shapely.ops import linemerge, polygonize
        from shapely.geometry import LineString
        red = unary_union([c.boundary for c in caras.values() if not c.is_empty])
        borde = shapely.prepared.prep(prov.boundary.buffer(2e-5))
        caja_c = shapely.box(-58.75, -34.9, -58.15, -34.35)
        arcos = []
        for a in getattr(linemerge(red), 'geoms', [linemerge(red)]):
            fino = caja_c.contains(a)
            if borde.contains(a) or a.bounds[3] < -39:
                a = a.simplify(0.0006 if fino else 0.0025)
            elif fino:
                a = LineString(_chaikin(a.simplify(0.0006).coords, 2)).simplify(0.0002)
            else:
                a = LineString(_chaikin(a.simplify(0.012).coords, 3)).simplify(0.0015)
            arcos.append(a)
        nuevas = {k: [] for k in caras}
        chicas = []
        for q in polygonize(unary_union(arcos)):
            if q.area < 1e-7:            # rendijas entre partidos del SHP (área casi cero): después, al vecino con más borde
                chicas.append(q)
                continue
            # por un punto interior: la intersección de áreas falla con el polígono grande de «fuera» (34 huecos) y le daba
            # San Fernando entero a «fuera» (el partido quedaba hueco)
            rp = q.representative_point()
            dentro = [k for k in caras if caras[k].contains(rp)]
            if len(dentro) == 1:
                nuevas[dentro[0]].append(q)
                continue
            k = max(dentro or caras, key=lambda k: caras[k].intersection(q).area)
            if caras[k].intersection(q).area == 0:
                k = max(caras, key=lambda k: caras[k].intersection(q.buffer(1e-3)).area)
            nuevas[k].append(q)
        hechas = {k: unary_union(v) for k, v in nuevas.items() if v}
        for q in chicas:
            L, k = max([(q.boundary.intersection(g).length, k) for k, g in hechas.items() if g.intersects(q)] or [(0, None)])
            if L == 0:
                k = max(caras, key=lambda k: caras[k].intersection(q).area)
            nuevas[k].append(q)
        return {k: unary_union(v).buffer(0) if v else caras[k] for k, v in nuevas.items()}


    _caras = {k: GEOM[k] for k in NOMBRES if k != 'Patagones'}
    _caras['_resto'], _caras['_fuera'], _caras['_pat'] = RESTO, FUERA, GEOM['Patagones'].intersection(PROV)
    _caras = suavizar(_caras, PROV)
    for k in NOMBRES:
        if k != 'Patagones':
            GEOM[k] = _caras[k]
    RESTO, FUERA = _caras['_resto'], _caras['_fuera']
    TERR = unary_union([GEOM[k] for k in NOMBRES if k != 'Patagones'] + [RESTO]).buffer(0)
    _li = FUERA.boundary.intersection(TERR.boundary)
    _li = [x for x in getattr(_li, 'geoms', [_li]) if x.geom_type in ('LineString', 'MultiLineString')]
    LINEA = shapely.ops.linemerge(unary_union(_li))
    PROV = unary_union(list(_caras.values())).buffer(0)
    return dict(GEOM=GEOM, PROV=PROV, TERR=TERR, RESTO=RESTO, FUERA=FUERA, LINEA=LINEA)


# La geometría (unión, recorte y suavizado) tarda unos minutos: se guarda en geom_cache.pkl, que se rehace solo si cambian
# el shapefile, el HGIS, la tabla de mesas o el código de este bloque.
import hashlib, inspect, pickle
_CACHE = HERE / 'geom_cache.pkl'
_h = hashlib.sha256((''.join(inspect.getsource(f) for f in (_geometria, _contorno_lamina, _riachuelo, _astillas, con_riachuelo))
                     + repr((NORIA, BOCA, ZRIA.bounds))).encode('utf-8'))
for _p in (SHP, HG, TR / 'mesas_1815.csv', LAM / 'parroquias_1864.shp', LAM / 'parroquias_1896.shp'):
    _h.update(_p.read_bytes())
_clave = _h.hexdigest()
_c = None
if _CACHE.exists():
    try:
        _c = pickle.loads(_CACHE.read_bytes())
    except Exception:
        _c = None
if not _c or _c.get('clave') != _clave:
    _c = dict(_geometria(), clave=_clave)
    _CACHE.write_bytes(pickle.dumps(_c))
GEOM, PROV, TERR, RESTO, FUERA, LINEA = (_c[k] for k in ('GEOM', 'PROV', 'TERR', 'RESTO', 'FUERA', 'LINEA'))
NOMBRES = ['Ciudad'] + [m['mesa'] for m in MESAS]
MESA = {m['mesa']: m for m in MESAS}
SEC_DE = {m['mesa']: m['seccion'] for m in MESAS}
SEC_DE['Ciudad'] = 'Ciudad'
# contorno de cada sección de 1815 (solo las mesas que votaban en ella; las «sin elección» quedan afuera)
SECGEOM = {s: unary_union([GEOM[m['mesa']] for m in MESAS if m['seccion'] == s and m['estado'] != 'S/E']) for s in SECC_ROM}

LAT0 = -34.6
KX = math.cos(math.radians(LAT0))


def proyector(bbox, w, h, pad=0.04):
    x0, y0, x1, y1 = bbox
    sx, sy = (x1 - x0) * KX, (y1 - y0)
    s = min(w / (sx * (1 + 2 * pad)), h / (sy * (1 + 2 * pad)))
    ox, oy = (w - sx * s) / 2, (h - sy * s) / 2
    return lambda lon, lat: (ox + (lon - x0) * KX * s, oy + (y1 - lat) * s)


def path(geom, p, tol=0.0):
    if geom.is_empty:
        return ''
    if tol:
        geom = geom.simplify(tol, preserve_topology=True)
    out = []
    for poly in getattr(geom, 'geoms', [geom]):
        if poly.geom_type != 'Polygon':
            continue
        for ring in [poly.exterior, *poly.interiors]:
            pts = [p(*c) for c in ring.coords]
            if len(pts) >= 4:
                out.append('M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + 'Z')
    return ''.join(out)


def linea(geom, p, tol=0.0):
    if tol:
        geom = geom.simplify(tol)
    ls = []
    for l in getattr(geom, 'geoms', [geom]):
        ls += list(getattr(l, 'geoms', [l]))
    return ''.join('M' + 'L'.join('%.1f,%.1f' % p(*c) for c in l.coords) for l in ls if l.geom_type == 'LineString' and len(l.coords) > 1)


def mix(hexc, t):
    r, g_, b = (int(hexc[i:i + 2], 16) for i in (1, 3, 5))
    return '#%02x%02x%02x' % tuple(round(255 + (c - 255) * t) for c in (r, g_, b))


def fmt(x):
    return f'{round(x):,}'.replace(',', '.')


def pct(x):
    return f'{x:.1f}'.replace('.', ',') + ' %'


# ------------------------------------------------------------------ categorías
COL = {'ELE': '#1f6f8b', 'DES': '#c0632b', 'ANON': '#7a5aa6', 'CIU': '#1f6f8b', 'TOT': '#a9bccd', 'SD': '#e9dcc0', 'SE': '#cdc8bd',
       'PART': '#2a7f62', 'SI': '#7b1e3a', 'NO': '#dfe5e8', 'EC': '#6f7f9e', 'EV': '#1f6f8b', 'EN': '#bfc6cc'}
ROT = {'ELE': 'Ganó la mesa y salió elector', 'DES': 'Ganó la mesa, pero la sección eligió a otro',
       'ANON': 'Votos por candidato sin nombre publicado', 'TOT': 'Solo el total de votantes',
       'SD': 'Hubo elección, sin cifras conservadas', 'SE': 'Sin elección (partido incorporado después)'}
ELEC_LBL = {'congreso': 'electores para el Congreso, julio de 1815', 'dic1815': 'electores del Cabildo, diciembre de 1815',
            'complementaria': 'votación complementaria (renuncia de un electo)', 'sin_determinar': 'no se sabe si es la de julio o la de diciembre'}


def ganador(mesa):
    vv = sorted(POR_MESA.get(mesa, []), key=lambda x: -int(x['votos']))
    return vv[0] if vv else None


def estado_vot(k):
    if k == 'Ciudad':
        return 'CIU', 177 / 177
    m = MESA[k]
    if m['estado'] == 'S/E':
        return 'SE', None
    if m['estado'] == 'S/D':
        return 'SD', None
    w = ganador(k)
    if not w:
        return 'TOT', None
    tot = sum(int(x['votos']) for x in POR_MESA[k])
    q = int(w['votos']) / tot
    if w['candidato'] in 'ABCDEFGHIJ':
        return 'ANON', q
    return ('ELE' if w['elector'] == 'si' else 'DES'), q


def fill_vot(k):
    c, q = estado_vot(k)
    if q is None or c == 'CIU':
        return COL[c]
    return mix(COL[c], 0.35 + 0.65 * min(1, max(0, (q - .4) / .6)))


BINS_P = [50, 100, 150, 200, 250, 300]


def fill_part(k):
    v = 177 if k == 'Ciudad' else (int(MESA[k]['votantes']) if MESA[k]['votantes'] else None)
    if v is None:
        return COL['SE'] if MESA[k]['estado'] == 'S/E' else COL['SD']
    return fill_part_v(v)


def fill_part_v(v):
    i = sum(v >= b for b in BINS_P)
    return mix(COL['PART'], 0.22 + 0.78 * i / len(BINS_P))


def hatch_part(k):
    if k == 'Ciudad':
        return 'url(#min-part)'
    m = MESA[k]
    return 'url(#otra-part)' if m['estado'] == 'dato' and m['eleccion'] != 'congreso' else 'none'


# Junta Electoral: por sección, cuántos de sus electores votaron a quien se elige en el selector
OPC = [('aciertos', 'Cuántos de los siete electos nombró')] + [(n, n) for n in ELECTOS] + \
      [(r['votado'], r['votado']) for r in REG if r['electo'] != 'si' and int(r['votos']) >= 8]
VREG = {r['votado']: int(r['votos']) for r in REG}


def val_jun(sec, op):
    ee = ELEC_SECC.get(sec, [])
    if not ee:
        return None
    if op == 'aciertos':
        return sum(sum(v in ELECTOS for v in BOLETA[e]) for e in ee) / (7 * len(ee))
    return sum(op in BOLETA[e] for e in ee) / len(ee)


def fill_jun(k, op):
    if k != 'Ciudad' and MESA[k]['estado'] == 'S/E':
        return COL['SE']
    v = val_jun(SEC_DE[k], op)
    if v is None:
        return COL['SD']
    return mix(COL['SI'], 0.12 + 0.88 * v) if v > 0 else COL['NO']


# ------------------------------------------------------------------ fichas
def tabla_votos(vv, tot=None):
    vv = sorted(vv, key=lambda x: -int(x['votos']))
    T = tot or sum(int(x['votos']) for x in vv)
    filas = []
    for x in vv:
        marca = ' <span class="nota">(electo elector)</span>' if x.get('elector') == 'si' else (
            ' <span class="warn">(no fue elector)</span>' if x.get('elector') == 'no' else '')
        filas.append(f"<tr><td>{esc(x['candidato'])}{marca}</td><td>{x['votos']}</td><td>{pct(100 * int(x['votos']) / T)}</td></tr>")
    return '<table>' + ''.join(filas) + '</table>'


def boleta_html(e):
    return ', '.join(f'<b>{esc(v)}</b>' if v in ELECTOS else esc(v) for v in BOLETA[e])


def ficha(k):
    if k == 'Ciudad':
        filas = ''.join(f"<tr><td>{esc(r['candidato'])}{' <span class=nota>(sorteo)</span>' if 'sorte' in r['nota'] else ''}</td><td>{r['votos']}</td>"
                        f"<td>{'elector' if r['electo'] == 'si' else '—'}</td></tr>" for r in CIUDAD)
        return ('<b>Ciudad</b> · 12 electores<p class="nota">Escrutinio del 16 de agosto de 1815 en el Cabildo, con las cuatro secciones '
                'o departamentos de la ciudad juntas. Cada votante escribió doce nombres; no se publicó el número de votantes (177 es '
                'el máximo de un candidato, el piso).</p>'
                f'<table>{filas}</table><p class="nota">El Cabildo, con 82 votos, nombró elector a su alcalde Francisco Belgrano. '
                'Empate a 59: el Cabildo sorteó y salió Sáenz.</p>')
    m = MESA[k]
    sec = m['seccion']
    cab = f"<b>{esc(k)}</b> · sección {sec}"
    if m['estado'] == 'S/E':
        return cab + f"<p class='nota'>{esc(m['nota'])}</p>"
    partes = [cab]
    if m['votantes']:
        partes.append(f"<p>Votantes: <b>{fmt(int(m['votantes']))}</b> <span class='nota'>· {esc(ELEC_LBL[m['eleccion']])}</span></p>")
    else:
        partes.append('<p class="nota">Hubo elección, pero no se conservan las cifras.</p>')
    if k in POR_MESA:
        partes.append(tabla_votos(POR_MESA[k], int(m['votantes']) if not k.startswith('San Vicente') else None))
        if k.startswith('San Vicente'):
            partes.append('<p class="nota">El acta del 2 de agosto da solo estos tres nombres (462 votos). Galimberti cuenta 563 votantes '
                          'en la sección sin decir de qué elección; en diciembre Legorburu sacó 224 en San Vicente.</p>')
        if POR_MESA[k][0]['candidato'] in 'ABCDEFGHIJ':
            partes.append('<p class="nota">Galimberti (2009) publica los votos por candidato sin los nombres.</p>')
    ee = ELEC_SECC.get(sec, [])
    if ee:
        partes.append('<p class="nota"><b>Electores de la sección</b> y sus siete nombres en la Junta Electoral del 22 de agosto (en negrita, los que salieron diputados):</p>')
        partes.append(''.join(f"<p class='nota'><b>{esc(e)}</b>: {boleta_html(e)}</p>" for e in ee))
    partes.append(f"<p class='nota'>{esc(m['nota'])}</p>")
    return ''.join(partes)


def ficha_jun(k):
    sec = SEC_DE[k]
    ee = ELEC_SECC.get(sec, [])
    if not ee or (k != 'Ciudad' and MESA[k]['estado'] == 'S/E'):
        return ficha(k)
    nombre = 'Ciudad' if sec == 'Ciudad' else f'Sección {sec}'
    mesas = ', '.join(m['mesa'] for m in MESAS if m['seccion'] == sec and m['estado'] != 'S/E')
    filas = ''.join(f"<p class='nota'><b>{esc(e)}</b> ({sum(v in ELECTOS for v in BOLETA[e])} de 7 electos): {boleta_html(e)}</p>" for e in ee)
    return (f"<b>{nombre}</b> · {len(ee)} elector{'es' if len(ee) > 1 else ''}"
            + (f"<p class='nota'>{esc(mesas)}</p>" if sec != 'Ciudad' else '') + filas)


FICHAS = {k: ficha(k) for k in NOMBRES}
FICHAS_J = {k: ficha_jun(k) for k in NOMBRES}

# ------------------------------------------------------------------ mapas
W, H = 760, 640
bb_main = unary_union([GEOM[k] for k in NOMBRES if k != 'Patagones'] + [TERR]).bounds
bb_main = (bb_main[0] - 0.12, bb_main[1] - 0.1, bb_main[2] + 0.2, bb_main[3] + 0.08)
P_MAIN = proyector(bb_main, W, H)
bb_city = (-58.62, -34.78, -58.20, -34.42)
P_CITY = proyector(bb_city, 250, 230, pad=0.0)
P_PAT = proyector(GEOM['Patagones'].bounds, 140, 175, pad=0.06)


def capa(p, modo, tol, clip_id, caja):
    x0, y0, x1, y1 = caja
    mx, my = (x1 - x0) * .8, (y1 - y0) * .3
    ver = shapely.box(x0 - mx, y0 - my, x1 + mx, y1 + my)
    fuera, resto, prov = (g_.intersection(ver) for g_ in (FUERA, RESTO, PROV))
    out = [f'<path class="fuera" d="{path(fuera, p, tol * 2)}"/>', f'<path class="resto" d="{path(resto, p, tol)}"/>']
    for i, k in enumerate(NOMBRES):
        gs = GEOM[k].intersection(ver)
        if gs.is_empty:
            continue
        fill = {'vot': fill_vot, 'part': fill_part, 'mon': fill_mon}.get(modo, lambda k: fill_jun(k, 'aciertos'))(k)
        gid = f'g-{clip_id}-{i}'
        out.append(f'<defs><path id="{gid}" d="{path(gs, p, tol)}"/></defs><use href="#{gid}" class="u" data-s="{esc(k)}" fill="{fill}"/>')
        if modo == 'part' and hatch_part(k) != 'none':
            out.append(f'<use href="#{gid}" class="hatch" fill="{hatch_part(k)}"/>')
        if modo == 'vot' and estado_vot(k)[0] == 'SE':
            out.append(f'<use href="#{gid}" class="hatch" fill="url(#se-{modo})"/>')
    for s in SECC_ROM:
        out.append(f'<path class="sec" d="{path(SECGEOM[s].intersection(ver), p, tol)}"/>')
    out.append(f'<path class="cont" d="{path(prov, p, tol)}"/><path class="front" d="{linea(LINEA, p, tol)}"/>')
    return f'<g clip-path="url(#{clip_id})">' + ''.join(out) + '</g>'


def etiquetas(p, size):
    out = []
    for s in SECC_ROM:
        if s in ('VI', 'VII'):
            continue
        c = SECGEOM[s].representative_point()
        x, y = p(c.x, c.y)
        out.append(f'<text class="lab" x="{x:.0f}" y="{y:.0f}" font-size="{size}">{s}</text>')
    return ''.join(out)


def mapa(modo):
    defs = f'''<defs>
<pattern id="otra-{modo}" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="2.2" height="7" fill="rgba(255,255,255,.6)"/></pattern>
<pattern id="min-{modo}" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)"><rect width="1.4" height="6" fill="rgba(255,255,255,.55)"/></pattern>
<pattern id="se-{modo}" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)"><rect width="1.2" height="6" fill="rgba(255,255,255,.7)"/></pattern>
<clipPath id="cm-{modo}"><rect width="{W}" height="{H}"/></clipPath><clipPath id="cc-{modo}"><rect width="250" height="230"/></clipPath>
<clipPath id="cp-{modo}"><rect width="140" height="175"/></clipPath></defs>'''
    main = capa(P_MAIN, modo, 0.0015, f'cm-{modo}', bb_main)
    x1, y1 = P_MAIN(bb_city[0], bb_city[3])
    x2, y2 = P_MAIN(bb_city[2], bb_city[1])
    marco = f'<rect class="mk" x="{x1:.0f}" y="{y1:.0f}" width="{x2 - x1:.0f}" height="{y2 - y1:.0f}"/>'
    city = (f'<g transform="translate({W - 262},8)"><rect class="ins" width="250" height="230"/>{capa(P_CITY, modo, 0.0003, f"cc-{modo}", bb_city)}'
            f'<text class="tit" x="6" y="15">Ciudad y alrededores (secciones VI y VII)</text></g>')
    pat = (f'<g transform="translate(12,{H - 187})"><rect class="ins" width="140" height="175"/>'
           f'{capa(P_PAT, modo, 0.002, f"cp-{modo}", GEOM["Patagones"].bounds)}<text class="tit" x="6" y="15">Patagones</text></g>')
    return (f'<svg viewBox="0 0 {W} {H}" class="mapa" id="svg-{modo}" role="img" aria-label="Mapa de las mesas electorales de Buenos Aires en 1815"'
            f'{"" if modo == "vot" else " hidden"}>{defs}{main}{marco}{etiquetas(P_MAIN, 15)}{city}{pat}</svg>')


# ------------------------------------------------------------------ ciudad por departamento (abril y agosto de 1815)
# Bando del 12 de agosto (Registro Nacional I, n.º 807; DHA VIII, p. LXII): el primer departamento es lo que abraza una línea
# desde la esquina de la plaza por la calle de las Torres (Rivadavia) al poniente y otra al norte; los otros tres, al este,
# sur y sudeste del primero. Esquina tomada: la del Cabildo (Rivadavia y San Martín); la línea al norte, San Martín, y su
# prolongación al sur (Bolívar) separa el sur del sudeste (estimación: el bando citado no da esa línea). Contorno: la ciudad
# de 1864 (parroquias_1864_base), como en mapa1829; en 1815 la parte edificada era menor.
DEPTOS = leer('ciudad_departamentos_1815.csv')
_p64 = gpd.read_file(ROOT / 'geometria/parroquias_capital_1864_1898/parroquias_1864_base.shp').to_crs(4326)
CIUDAD64 = unary_union([shapely.make_valid(x).buffer(0) for x in _p64.geometry]).buffer(0)
# con el Riachuelo de la lámina de 1864 por el sur, como la mesa «Ciudad» (con_riachuelo, arriba)
_g69 = gpd.read_file(SHP, encoding='utf-8')
_g69 = {norm(r.DEPTO): shapely.make_valid(r.geometry).buffer(0) for r in _g69.itertuples() if r.PROV_COD == '06'}
CIUDAD64 = con_riachuelo(CIUDAD64, _g69['sanjosedeflores'], _g69['barracasalsud'])[0]
_riv = next(f['geometry']['coordinates'] for f in json.loads((ROOT / 'transcripciones/1829/calles_1769_osm.geojson').read_text(
    encoding='utf-8'))['features'] if f['properties']['calle'] == 'Rivadavia')
_smb = json.loads((TR / 'eje_sanmartin_bolivar_osm.geojson').read_text(encoding='utf-8'))['features'][0]['geometry']['coordinates']


def _prolongar(pts, lejos=0.3):
    def ext(p, q):
        dx, dy = p[0] - q[0], p[1] - q[1]
        n = math.hypot(dx * KX, dy) or 1
        return (p[0] + dx / n * lejos, p[1] + dy / n * lejos)
    return [ext(pts[0], pts[min(5, len(pts) - 1)])] + pts + [ext(pts[-1], pts[max(-6, -len(pts))])]


_r = _prolongar(sorted(map(tuple, _riv)))
NRIV = shapely.Polygon(_r + [(_r[-1][0], -34.2), (_r[0][0], -34.2)]).buffer(0)
_e = _prolongar(sorted(map(tuple, _smb), key=lambda p: p[1]))
OEJE = shapely.Polygon(_e + [(-58.9, _e[-1][1]), (-58.9, _e[0][1])]).buffer(0)
DGEOM = {'Dep. 1': CIUDAD64.intersection(NRIV).intersection(OEJE), 'Dep. 2': CIUDAD64.intersection(NRIV).difference(OEJE),
         'Dep. 3': CIUDAD64.difference(NRIV).intersection(OEJE), 'Dep. 4': CIUDAD64.difference(NRIV).difference(OEJE)}
DGEOM = {k: shapely.make_valid(v).buffer(0) for k, v in DGEOM.items()}
assert abs(sum(v.area for v in DGEOM.values()) - CIUDAD64.area) / CIUDAD64.area < 1e-6
DEP = {f"Dep. {d['departamento']}": d for d in DEPTOS}
VABR = {k: int(d['votantes_abril']) for k, d in DEP.items()}
assert sum(VABR.values()) == 654          # Rodríguez imprime «un total general de 604»: no cierra, no se corrige
LISTAS = leer('listas_ciudad_1815_1821.csv')


def ficha_dep(k):
    d = DEP[k]
    return (f"<b>Departamento {d['departamento']}</b> · {d['zona']} <span class='nota'>(límites aproximados)</span>"
            f"<p>19 de abril de 1815: <b>{d['votantes_abril']}</b> votantes, presidió {esc(d['presidente_abril'])}, "
            f"{esc(d['sede_abril'])}.</p>"
            f"<p class='nota'>Votaron, entre otros: {esc(d['votantes_nombrados_abril'].replace('; ', ', '))}.</p>"
            f"<p>14 y 15 de agosto (electores para el Congreso): presidió {esc(d['presidente_agosto'])}, {esc(d['sede_agosto'])}. "
            "No se conservan los votos por departamento.</p>"
            + (f"<p class='nota'>{esc(d['nota'])}</p>" if d['nota'] else ''))


for _k in DGEOM:
    FICHAS[_k] = ficha_dep(_k)
    FICHAS_J[_k] = ficha_dep(_k)

WC, HC = 760, 640
P_CIU = proyector(CIUDAD64.bounds, WC, HC, pad=0.03)


def mapa_ciudad():
    out = []
    for i, (k, gs) in enumerate(DGEOM.items()):
        gid = f'g-ciu-{i}'
        out.append(f'<defs><path id="{gid}" d="{path(gs, P_CIU, 0.00005)}"/></defs>'
                   f'<use href="#{gid}" class="u" data-s="{esc(k)}" fill="{fill_part_v(VABR[k])}"/>')
    out.append(f'<path class="cont" d="{path(CIUDAD64, P_CIU, 0.00005)}"/>')
    for k, gs in DGEOM.items():
        c = gs.representative_point() if k in ('Dep. 2', 'Dep. 4') else gs.centroid
        x, y = P_CIU(c.x, c.y)
        d = DEP[k]
        out.append(f'<text class="lab" x="{x:.0f}" y="{y:.0f}" font-size="22">{d["departamento"]}</text>'
                   f'<text class="tit" x="{x:.0f}" y="{y + 18:.0f}" text-anchor="middle" font-size="12">{d["votantes_abril"]} votantes</text>')
    return (f'<svg viewBox="0 0 {WC} {HC}" class="mapa" id="svg-ciu" role="img" hidden aria-label="Mapa de los cuatro departamentos '
            f'electorales de la ciudad de Buenos Aires en 1815 por votantes del 19 de abril">{"".join(out)}</svg>')


def barras_ciu():
    out = ['<p class="nota">19 de abril de 1815, electores para el gobierno provisional (tres por departamento, en sobre cerrado):</p>']
    for k in sorted(DGEOM, key=lambda k: -VABR[k]):
        d = DEP[k]
        out.append(barra(fill_part_v(VABR[k]), f"Departamento {d['departamento']} <span class='nota'>· {d['zona']}, "
                         f"{esc(d['presidente_abril'])}</span>", f"<b>{VABR[k]}</b>", 100 * VABR[k] / 265))
    out.append('<p class="nota">Suman 654; Rodríguez escribe «un total general de 604». Electos: Ramón Anchoris, Diego E. Zavaleta, '
               'Mariano Serrano, Nicolás Laguna, Pedro Medrano, Esteban Gascón, Marcos Salcedo, Manuel Obligado, Manuel J. y Juan José '
               'Anchorena, Juan M. de Pueyrredón y el Cabildo (Manuel Luis de Oliden). No se publicaron sus votos.</p>')
    out.append('<p class="nota"><b>Listas de la ciudad entera</b>, sin desglose por departamento (escrutinio en el Cabildo):</p>')
    grupos = {}
    for r in LISTAS:
        grupos.setdefault((r['fecha'], r['eleccion']), []).append(r)
    for (f, el), rr in grupos.items():
        mx = max(int(r['votos']) for r in rr)
        filas = ''.join(f"<tr><td>{esc(r['candidato'])}</td><td>{fmt(int(r['votos']))}</td></tr>" for r in rr)
        extra = '' if len(rr) > 1 else ' (las 15 cifras, en el modo Voto por mesa, ficha de la ciudad)'
        out.append(f"<details><summary>{f[8:10].lstrip('0')}/{f[5:7]}/{f[:4]}, {esc(el)} · máx. {fmt(mx)}{extra}</summary>"
                   f"<table>{filas}</table><p class='nota'>{esc(rr[0]['fuente'])}, p. {esc(rr[0]['pagina'])}. {esc(rr[0]['nota'])}</p></details>")
    return '<div id="res-ciu" hidden>' + ''.join(out) + '</div>'


# ------------------------------------------------------------------ Junta Electoral (hemiciclo de 23)
def asientos(n=23, filas=3, r0=95, r1=185):
    radios = [r0 + (r1 - r0) * i / (filas - 1) for i in range(filas)]
    cuenta = [round(n * r / sum(radios)) for r in radios]
    cuenta[-1] += n - sum(cuenta)
    pts = []
    for r, c in zip(radios, cuenta):
        for j in range(c):
            pts.append((math.pi * (1 - j / (c - 1)) if c > 1 else math.pi / 2, r))
    pts.sort(key=lambda t: (-t[0], t[1]))
    return [(210 + r * math.cos(a), 205 - r * math.sin(a)) for a, r in pts]


PV = {'Juan José Dupuy': 152, 'Manuel Antonio Vicenter': 217, 'Manuel José de Warnes': 74, 'Marcelino Legorburu': 207}
VCIU = {r['candidato']: int(r['votos']) for r in CIUDAD}
VCIU['Francisco Belgrano'] = VCIU['Excelentísimo Cabildo']


def orden_electores():
    return [e['elector'] for e in ELECT if e['seccion'] == 'Ciudad'] + [e['elector'] for e in ELECT if e['seccion'] != 'Ciudad']


def hemi(op):
    out = []
    for (x, y), e in zip(asientos(), orden_electores()):
        sec = next(r['seccion'] for r in ELECT if r['elector'] == e)
        if op is None:
            k = 'EC' if sec == 'Ciudad' else ('EV' if e in PV else 'EN')
            v = VCIU.get(e) if sec == 'Ciudad' else PV.get(e)
            t = f'{e} · {"Ciudad" if sec == "Ciudad" else "sección " + sec} · ' + (f'{v} votos' if v else 'votos no publicados')
            fill = COL[k]
        elif op == 'mon':
            n = sum(v in ELECTOS for v in BOLETA[e])
            fill = mix(LCOL['B'], 0.12 + 0.88 * n / 7) if n else COL['NO']
            t = f'{e}: {n} de 7 nombres a diputados de la lista B (monarquía sin el Inca)'
        elif op == 'aciertos':
            n = sum(v in ELECTOS for v in BOLETA[e])
            fill = mix(COL['SI'], 0.12 + 0.88 * n / 7)
            t = f'{e}: {n} de los 7 electos'
        else:
            si = op in BOLETA[e]
            fill = COL['SI'] if si else COL['NO']
            t = f'{e}: {"votó" if si else "no votó"} a {op}'
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="{fill}" data-t="{esc(t)}"/>')
    return out


def hemiciclo(modo, op=None):
    return (f'<svg viewBox="0 0 420 222" class="hemi" id="hemi-{modo}"{"" if modo == "vot" else " hidden"}>{"".join(hemi(op))}'
            f'<text x="210" y="196" text-anchor="middle" class="hn">23</text>'
            f'<text x="210" y="214" text-anchor="middle" class="hs">electores</text></svg>')


def barra(col, t, v, w):
    return (f'<div class="bar"><span class="sw" style="background:{col}"></span><span class="t">{t}</span><span class="v">{v}</span>'
            f'<div class="track"><i style="width:{w:.1f}%;background:{col}"></i></div></div>')


def barras_vot():
    out = ['<p class="nota">Votantes que se conservan (Galimberti, cuadro 7, con la cifra más alta de cada mesa en 1815):</p>',
           barra(COL['PART'], 'Campaña, 18 de 23 mesas', '<b>2.718</b>', 93.9), barra(COL['EC'], 'Ciudad (piso: el más votado)', '<b>177</b>', 6.1),
           '<p class="nota">De ellos, la elección para el Congreso (julio de 1815) con votos por candidato y nombres:</p>']
    cong = [m for m in MESAS if m['eleccion'] == 'congreso']
    T = sum(int(m['votantes']) for m in cong)
    for m in sorted(cong, key=lambda m: -int(m['votantes'])):
        w = ganador(m['mesa'])
        c, q = estado_vot(m['mesa'])
        out.append(barra(fill_vot(m['mesa']), f"{esc(m['mesa'])}: {esc(w['candidato'])}", f"<b>{pct(100 * q)}</b> · {m['votantes']}", 100 * q))
    out.append(f'<p class="nota">Cinco mesas, {fmt(T)} votantes. En la sección IX el acta nombra a Legorburu (207), Mariano Fernández (138) y José '
               'Hilarión Castro (117).</p>')
    return '<div id="res-vot">' + ''.join(out) + '</div>'


def barras_part():
    out = []
    mx = 563
    for m in sorted([m for m in MESAS if m['votantes']], key=lambda m: -int(m['votantes'])):
        out.append(barra(fill_part(m['mesa']), f"{esc(m['mesa'])} <span class='nota'>· {SEC_DE[m['mesa']]}</span>",
                         f"<b>{fmt(int(m['votantes']))}</b>", 100 * int(m['votantes']) / mx))
    return '<div id="res-part" hidden>' + ''.join(out) + '</div>'


def barras_jun(op):
    out = []
    for r in REG:
        n = int(r['votos'])
        if n < 4 and r['votado'] != op:
            continue
        col = COL['SI'] if r['electo'] == 'si' else '#8f8f8f'
        nom = esc(r['votado']) + (' <span class="nota">(diputado)</span>' if r['electo'] == 'si' else '')
        if r['votado'] == op:
            nom = f'<u>{nom}</u>'
        out.append(barra(col, nom, f'<b>{n}</b> de 23', 100 * n / 23))
    resto = sum(int(r['votos']) for r in REG if int(r['votos']) < 4)
    out.append(f'<p class="nota">Otros {sum(int(r["votos"]) < 4 for r in REG)} nombres con menos de 4 votos ({resto} en total). Cada elector nombró a siete; '
               'en la regulación del escribano los siete más votados fueron los diputados (Medrano y Paso 16; Sáenz, Rodríguez y Darregueyra 11; '
               'Anchorena y Gascón 10).</p>')
    return f'<div id="res-jun" hidden>' + ''.join(out) + '</div>'


# datos del selector de la Junta: color de cada unidad, hemiciclo y barras por opción
DJ = {}
for op, _ in OPC:
    DJ[op] = dict(s={k: fill_jun(k, op) for k in NOMBRES}, h=hemiciclo('jun', op), r=barras_jun(op))

OPCIONES = ''.join(f'<option value="{esc(op)}">{esc(t)}{"" if op == "aciertos" or op not in VREG else f" ({VREG[op]} votos)"}</option>' for op, t in OPC)


# ------------------------------------------------------------------ voto popular por lista del debate de la monarquía (1816)
# Cada voto popular sigue al elector que ganó la mesa y se reparte 1/7 en los siete nombres de su boleta; los que salieron
# diputados llevan la lista de transcripciones/1816_congreso/diputados_1816.csv. Los siete porteños son de la lista B.
with open(ROOT / 'transcripciones/1816_congreso/diputados_1816.csv', encoding='utf-8') as _f:
    _DIP16 = {r['diputado']: r['lista'] for r in csv.DictReader(_f)}
_ALIAS16 = {'José Darregueyra': 'José Darregueira', 'Cayetano Rodríguez': 'Cayetano José Rodríguez'}
LCOL = {'A': '#c0862a', 'B': '#2b5d9a', 'C': '#3f8f5a', 'D': '#b3ada3'}
LROT = {'A': 'Monarquía incaica', 'B': 'Monarquía constitucional, sin el Inca', 'C': 'Consultar a los pueblos o república',
        'D': 'Sin postura conocida'}


def lista_de(n):
    return _DIP16[_ALIAS16.get(n, n)] if n in ELECTOS else None


def reparto_elector(e, v):
    out = Counter()
    for n in BOLETA[e]:
        out[lista_de(n) or 'no'] += v / 7
    return out


def mon_unidad(k):
    """Votos populares por lista; 'no' = a quien no salió diputado, 'fuera' = a quien no fue elector."""
    out = Counter()
    if k == 'Ciudad':
        for r in CIUDAD:
            e = 'Francisco Belgrano' if r['candidato'] == 'Excelentísimo Cabildo' else r['candidato']
            v = int(r['votos']) / 12                   # cada votante de la ciudad escribía doce nombres
            out.update(reparto_elector(e, v) if e in BOLETA else {'fuera': v})
        return out
    for x in POR_MESA.get(k, []):
        if x['candidato'] in 'ABCDEFGHIJ':
            return Counter()
        v = int(x['votos'])
        out.update(reparto_elector(x['candidato'], v) if x['elector'] == 'si' and x['candidato'] in BOLETA else {'fuera': v})
    return out


MON = {k: mon_unidad(k) for k in NOMBRES}
_tot_ele = sum(v for k in NOMBRES for l, v in MON[k].items() if l != 'fuera')
_camp = 152 + 217 + 74 + 207 + 1                     # electores de campaña con votos publicados (y Dupuy en el Salto)
assert abs(_tot_ele - _camp - sum(VCIU[e] for e in VCIU if e in BOLETA) / 12) < .01, _tot_ele
MON_T = {l: sum(MON[k][l] for k in NOMBRES) for l in ('A', 'B', 'C', 'D', 'no', 'fuera')}
print('monarquía, votos por lista:', {l: round(sum(MON[k][l] for k in NOMBRES), 1) for l in ('B', 'no', 'fuera')})


def fill_mon(k):
    if k != 'Ciudad' and MESA[k]['estado'] == 'S/E':
        return COL['SE']
    m = MON[k]
    T = sum(m.values())
    if not T:
        return COL['SD']
    q = m['B'] / T
    return mix(LCOL['B'], 0.12 + 0.88 * q) if q > 0 else COL['NO']


def ficha_mon(k):
    m = MON[k]
    T = sum(m.values())
    if not T:
        return FICHAS[k] + '<p class="nota">Sin votos por candidato con nombre: no se puede seguir el voto hasta la Junta.</p>'
    filas = ''.join(f"<tr><td>{t}</td><td>{fmt(round(m[l]))}</td><td>{pct(100 * m[l] / T)}</td></tr>" for l, t in
                    [('A', LROT['A']), ('B', LROT['B']), ('C', LROT['C']), ('D', LROT['D']),
                     ('no', 'A nombres que no salieron diputados'), ('fuera', 'A quienes no fueron electores')] if m[l])
    return (f"<b>{esc(k)}</b> · voto popular por lista (estimado)<table>{filas}</table>"
            "<p class='nota'>Cada voto sigue a su elector y se reparte en los siete nombres de su boleta en la Junta.</p>")


FICHAS_M = {k: ficha_mon(k) for k in NOMBRES}

# Exportación para el atlas del Congreso (mapa1816): mesas con su voto popular por lista, en lon/lat.
_filas = []
for k in NOMBRES:
    m = MON[k]
    _filas.append(dict(mesa=k, fill=fill_mon(k), total=round(sum(m.values()), 1), **{l: round(m[l], 1) for l in ('A', 'B', 'C', 'D', 'no', 'fuera')},
                       geometry=GEOM[k]))
_filas.append(dict(mesa='_resto', fill=None, total=0, A=0, B=0, C=0, D=0, no=0, fuera=0, geometry=RESTO))
gpd.GeoDataFrame(_filas, geometry='geometry', crs=4326).to_file(HERE / 'mesas_1815_mon.geojson', driver='GeoJSON')
(HERE / 'mesas_1815_mon_fichas.json').write_text(json.dumps(FICHAS_M, ensure_ascii=False), encoding='utf-8')


def barras_mon():
    tot = Counter()
    for k in NOMBRES:
        tot.update(MON[k])
    T = sum(tot.values())
    out = ['<p class="nota"><b>Voto popular estimado por lista</b>, en las unidades con votos por candidato y nombre (ciudad y '
           'cinco mesas de campaña):</p>']
    for l in 'ABCD':
        out.append(barra(LCOL[l], LROT[l], f'<b>{fmt(round(tot[l]))}</b>', 100 * tot[l] / T))
    out.append(barra('#8f8f8f', 'A nombres que no salieron diputados', f"<b>{fmt(round(tot['no']))}</b>", 100 * tot['no'] / T))
    out.append(barra('#c2577a', 'A quienes no fueron electores', f"<b>{fmt(round(tot['fuera']))}</b>", 100 * tot['fuera'] / T))
    out.append('<p class="nota">Los siete diputados de Buenos Aires quedan en la lista B (ver el atlas del Congreso de Tucumán), así '
               'que todo lo que llega a diputados va a B. En la ciudad cada votante escribía doce nombres: sus votos por candidato se '
               'dividen por 12 (como en 1827, votos de los electos sobre las bancas). Los siete electores de campaña sin cifra '
               'publicada no entran.</p>')
    return '<div id="res-mon" hidden>' + ''.join(out) + '</div>'

TXT = {
    'vot': dict(nombre='voto popular por mesa',
                sub='Actas primarias de julio y agosto de 1815: cada partido de campaña votaba en un arca a su elector, y la cabeza de sección '
                    'proclamaba a los electores. En Arrecifes la sección eligió a Dupuy (152) y Vicenter (217) por la «calidad de los sufragantes», '
                    'por encima de Sepúlveda (276 en el Salto) y Echevarría (193 en Pergamino).',
                met='<span>Votantes <b>2.895</b></span><span>Campaña <b>2.718</b></span><span>Ciudad <b>177</b> (piso)</span><span>Mesas sin cifra <b>5</b></span>'),
    'part': dict(nombre='votantes por mesa',
                 sub='Votantes por mesa en 1815 según Galimberti (cuadro 7), que toma la elección más concurrida de cada mesa en el año. Solo cinco '
                     'mesas son con seguridad la del Congreso (julio); San Pedro, Baradero y la Villa de Luján son de diciembre (electores del Cabildo). '
                     'Rayado blanco: no es la elección del Congreso o no se sabe.',
                 met='<span>Votantes <b>2.895</b></span><span>Del Congreso, seguros <b>1.025</b></span><span>Mesas con cifra <b>13</b></span>'),
    'jun': dict(nombre='Junta Electoral, 22 de agosto',
                sub='Los 23 electores (12 de la ciudad y 11 de la campaña) nombraron cada uno a siete personas en una sola votación. '
                    'El mapa muestra, por sección, cuántos de sus electores votaron al elegido en el selector.',
                met='<span>Electores <b>23</b></span><span>Diputados <b>7</b></span><span>Nombres votados <b>33</b></span>'),
    'mon': dict(nombre='voto popular por lista',
                sub='Como si las posturas del debate de la monarquía de 1816 hubieran sido listas: cada voto popular sigue al elector que '
                    'ganó la mesa y se reparte en los siete nombres de su boleta en la Junta; los que salieron diputados llevan su postura. '
                    'Los siete porteños quedaron en la lista B (monarquía constitucional sin el Inca). En la ciudad, votos por '
                    'candidato divididos por 12.',
                met=(f'<span>Votos que llegan a la Junta <b>{fmt(round(_tot_ele))}</b></span><span>A diputados (B) <b>{fmt(round(MON_T["B"]))}</b></span>'
                     f'<span>A otros nombres <b>{fmt(round(MON_T["no"]))}</b></span>')),
    'ciu': dict(nombre='la ciudad por departamento',
                sub='La ciudad votaba en cuatro departamentos, cada uno presidido por un regidor. Del 19 de abril de 1815 (electores para el '
                    'gobierno provisional, tras la caída de Alvear) se conservan los votantes de cada uno; de la elección para el Congreso (14 y 15 '
                    'de agosto) solo el escrutinio de la ciudad entera. No había mesas por parroquia.',
                met='<span>Votantes, 19 de abril <b>654</b></span><span>Departamentos <b>4</b></span><span>Electores <b>12</b></span>'),
}
NOTAS = {
    'mon': '<p class="nota">Tono: parte del voto popular de la unidad que llega a diputados de la lista B. Gris claro: los votos fueron '
           'a quienes no salieron electores. Beige: sin votos por candidato con nombre. Las posturas de cada diputado y sus fuentes están '
           'en el atlas del Congreso de Tucumán.</p>',
    'vot': '<p class="nota">Tono: porcentaje del ganador sobre los votos de la mesa. Azul: el ganador salió elector; naranja: la sección eligió a otro; '
           'violeta: Galimberti da los votos por candidato sin nombre (San Nicolás, Magdalena y Quilmes); celeste grisado: solo el total; beige: hubo '
           'elección pero no se conservan cifras (Pilar, Exaltación, Lobos, Las Conchas, San Isidro); gris rayado: sin elección (partidos incorporados '
           'después).</p><p class="nota">Las cifras de San Nicolás (311) son de una votación complementaria; Garavaglia imprime 331 votantes con '
           'los mismos tres primeros (134, 56, 49): las diez cifras de Galimberti suman 311.</p>',
    'part': '<p class="nota">Escala: menos de 50, 50, 100, 150, 200, 250 y 300 o más votantes. La ciudad lleva 177, el máximo de un candidato '
            '(cada votante escribía doce nombres): es un piso.</p>',
    'ciu': '<p class="nota">Escala de votantes como en el modo Votantes. Límites aproximados: el bando del 12 de agosto define el primer '
           'departamento con Rivadavia al poniente y una línea al norte desde la esquina de la plaza (tomada: San Martín, esquina del Cabildo); '
           'los otros tres quedan «al este, sud y sudeste del primero». La división entre sur y sudeste por Bolívar es una estimación. Contorno '
           'de la ciudad de 1864; la parte edificada en 1815 era menor.</p><p class="nota">Que los departamentos de abril sean los de agosto '
           'sale del propio t. VIII («de acuerdo con los antecedentes de las elecciones directoriales de abril») y de que tres presidentes se '
           'repiten; Oliden (abril) y Ugarte (agosto) presiden el del este.</p>',
    'jun': '<p class="nota">Tono: proporción de los electores de la sección que votaron al elegido (con «Cuántos de los siete», el promedio de '
           'electos en sus boletas). Las secciones de una sola persona van en tono pleno o en gris.</p><p class="nota">Gascón (10 votos) recibió '
           'los de Herrera (Pilar), Arévalo (San Isidro), Warnes (Flores), los dos de Magdalena y Quilmes y Dupuy, además de cuatro de la ciudad.</p>',
}

CSS = re.search(r"CSS = '''(.*?)'''", (ROOT / 'mapas/mapa1827/build_1827.py').read_text(encoding='utf-8'), re.S).group(1)
CSS += '''
.mapa .sec{fill:none;stroke:var(--color-ink-2);stroke-width:1.5;pointer-events:none}
.hemi circle{stroke-width:2}
.tit{paint-order:stroke;stroke:var(--color-paper);stroke-width:3px}
#kv[hidden]{display:none}
#selwrap[hidden]{display:none}
'''

FUENTES = ('<p><b>Actas y Junta Electoral</b>: <i>Sesiones de la Junta Electoral de Buenos Aires (1815-1820)</i>, Documentos para la Historia '
           'Argentina, t. VIII, Facultad de Filosofía y Letras, 1917 (Internet Archive, <i>sesionesdelajunt00buen</i>). Actas primarias de campaña de '
           'julio y agosto de 1815, pp. 1-19; escrutinio de la ciudad del 16 de agosto, p. 20; Junta Electoral del 17 y 22 de agosto, pp. 21-29, '
           'con las boletas de los 23 electores (la cuenta cierra con la regulación del escribano). Leído a ojo sobre el escaneo.</p>'
           '<p><b>Votantes por mesa</b>: Galimberti, «La participación electoral en Buenos Aires: una aproximación cuantitativa, 1815-1862», '
           '<i>Anuario IEHS</i> 36(1), 2021, cuadros 1, 2 y 7; «La práctica electoral en la campaña. La Villa de Luján…», 2009, cuadro 1; '
           '<i>Trabajos y Comunicaciones</i> 54, 2021, nota 9 (secciones y electores). Garavaglia, «Elecciones y luchas políticas en los pueblos de la '
           'campaña de Buenos Aires: San Antonio de Areco (1813-1844)», <i>Boletín del Instituto Ravignani</i> 27, 2005, pp. 54-55.</p>'
           '<p><b>Qué elección es cada cifra</b>: Galimberti toma, para cada mesa, la elección más concurrida del año. Las de Arrecifes, Pergamino, '
           'Salto, Areco y Flores coinciden voto a voto con las actas de julio (Congreso). San Pedro (Pardo 85 y Crespo 21) es la de diciembre '
           '(electores del Cabildo, t. VIII, p. 54), como la Villa de Luján (repetida el 7 de diciembre). San Nicolás es una votación complementaria por '
           'la renuncia de un electo. Del resto no se sabe.</p>'
           '<p><b>Ciudad por departamento</b>: G. F. Rodríguez, <i>Historia de Alvear</i>, t. II, 1913, pp. 469-472 (Internet Archive), '
           'sobre los registros originales de votantes del 19 de abril de 1815 (papeles de A. P. Carranza); bando del 12 de agosto de 1815 '
           '(Registro Nacional I, n.º 807) citado en DHA VIII, pp. LXII-LXIII. Eje de San Martín y Bolívar y de Rivadavia de OpenStreetMap '
           '(© colaboradores de OpenStreetMap, ODbL); contorno de la ciudad de 1864 (geometria/parroquias_capital_1864_1898).</p>'
           '<p><b>Listas de la ciudad, 1815-1821</b>: <i>Gaceta de Buenos Aires</i> (9-dic-1815, 17-feb-1816, 7-dic-1816, 6-dic-1817, '
           '20-dic-1820 y agosto de 1821), edición facsimilar de la Junta de Historia y Numismática y números sueltos de Internet Archive, '
           'leídos a ojo sobre el escaneo. Solo totales de la ciudad.</p>'
           '<p><b>Geometría</b>: partidos del censo de 1869 (Rodríguez y De Grande, CEUR-CONICET, CC BY 2.5 Argentina) agrupados por mesa de 1815; '
           'los creados después van con el partido del que salieron (Ramallo con San Nicolás, Zárate con Exaltación, Belgrano con San Isidro, Merlo, '
           'Moreno y San Martín con Morón y Matanza, Barracas al Sud, La Paz y Rivadavia con Magdalena y Quilmes) y algunos por vecindad, estimados '
           '(San Andrés de Giles con Luján, Chacabuco con Salto, Las Heras con Navarro). Frontera: jurisdicción de Buenos Aires vigente en 1808 '
           'del HGIS de las Indias (Stangl, Harvard Dataverse, doi:10.7910/DVN/YPEU5E, CC BY-NC-SA), la línea del Salado y los fortines de 1779; '
           'Patagones, la Comandancia del HGIS. No hay mapa de partidos de época: límites aproximados.</p>')

JS = '''(()=>{
const FV=%s,FJ=%s,FM=%s,DJ=%s,T=%s;const $=id=>document.getElementById(id);const tip=$("tip");
let modo="vot",op="aciertos";const F=()=>modo==="jun"?FJ:modo==="mon"?FM:FV;
function poner(m){modo=m;
 document.querySelectorAll("[data-m]").forEach(b=>{const on=b.dataset.m===m;b.classList.toggle("on",on);b.setAttribute("aria-pressed",on)});
 ["svg","hemi","res"].forEach(p=>["vot","part","jun","mon","ciu"].forEach(k=>{const e=$(p+"-"+k);if(e)e.toggleAttribute("hidden",k!==m)}));
 if(m==="part"||m==="ciu")$("hemi-vot").removeAttribute("hidden");
 const t=T[m];$("hModo").textContent=t.nombre;$("hSub").innerHTML=t.sub;$("met").innerHTML=t.met;$("notas").innerHTML=t.notas;
 $("selwrap").toggleAttribute("hidden",m!=="jun");$("kv").toggleAttribute("hidden",m==="jun"||m==="mon");$("kc").toggleAttribute("hidden",m==="mon");$("km").toggleAttribute("hidden",m!=="mon");$("ficha").innerHTML='<span class="nota">Pasá el cursor o tocá una mesa del mapa.</span>';
 history.replaceState(null,"","#"+m+(m==="jun"&&op!=="aciertos"?"-"+encodeURIComponent(op):""));}
const ver=(e,t,rico)=>{tip.style.display="block";if(rico){if(tip.dataset.k!==t){tip.innerHTML='<div class="tipf">'+rico+"</div>";tip.dataset.k=t}}else{tip.textContent=t;tip.dataset.k=""}
 const w=tip.offsetWidth,h=tip.offsetHeight;let x=e.clientX+14,y=e.clientY+14;if(x+w>innerWidth-8)x=e.clientX-w-14;if(y+h>innerHeight-8)y=Math.max(8,innerHeight-h-8);
 tip.style.left=Math.max(8,x)+"px";tip.style.top=y+"px"};
const hemiTip=()=>document.querySelectorAll(".hemi circle").forEach(c=>{c.onmousemove=e=>ver(e,c.dataset.t);c.onmouseleave=()=>tip.style.display="none"});
function ponerOp(o){if(!DJ[o])o="aciertos";op=o;$("opj").value=o;const d=DJ[o];
 document.querySelectorAll("#svg-jun .u").forEach(u=>u.setAttribute("fill",d.s[u.dataset.s]));
 $("hemi-jun").outerHTML=d.h;$("res-jun").outerHTML=d.r;hemiTip();if(modo==="jun")poner("jun");}
$("opj").onchange=e=>ponerOp(e.target.value);
document.querySelectorAll("[data-m]").forEach(b=>b.onclick=()=>poner(b.dataset.m));
document.querySelectorAll(".u").forEach(p=>{
 p.onclick=()=>{document.querySelectorAll(".u.sel").forEach(x=>x.classList.remove("sel"));
  document.querySelectorAll('.u[data-s="'+p.dataset.s+'"]').forEach(x=>x.classList.add("sel"));$("ficha").innerHTML=F()[p.dataset.s];
  if(matchMedia("(max-width:60rem)").matches)$("ficha").scrollIntoView({behavior:"smooth",block:"nearest"})};
 p.onmouseenter=()=>{$("ficha").innerHTML=F()[p.dataset.s]};
 p.onmousemove=e=>ver(e,modo+p.dataset.s,F()[p.dataset.s]);p.onmouseleave=()=>{tip.style.display="none";tip.dataset.k=""}});
hemiTip();
const oscuro=()=>{const r=document.documentElement;return r.dataset.theme?r.dataset.theme==="dark":matchMedia("(prefers-color-scheme: dark)").matches};
const rotTema=()=>{$("tema").textContent=oscuro()?"Modo claro":"Modo oscuro"};
$("tema").onclick=()=>{const r=document.documentElement;r.dataset.theme=oscuro()?"light":"dark";try{localStorage.setItem("tema",r.dataset.theme)}catch(_){};rotTema()};rotTema();
const h=location.hash.slice(1);if(h.startsWith("jun-"))ponerOp(decodeURIComponent(h.slice(4)));
poner(["vot","part","jun","mon","ciu"].includes(h.split("-")[0])?h.split("-")[0]:"vot");
})();''' % (json.dumps(FICHAS, ensure_ascii=False), json.dumps(FICHAS_J, ensure_ascii=False), json.dumps(FICHAS_M, ensure_ascii=False), json.dumps(DJ, ensure_ascii=False),
            json.dumps({m: dict(TXT[m], notas=NOTAS[m]) for m in TXT}, ensure_ascii=False))

CLAVES = ''.join(f'<div class="key"><span class="sw" style="background:{COL[k]}"></span>{ROT[k]}</div>' for k in ('ELE', 'DES', 'ANON', 'TOT', 'SD', 'SE'))
CLAVES_M = (f'<div class="key"><span class="sw" style="background:{LCOL["B"]}"></span>Parte del voto popular que llega a diputados de la lista B (tono)</div>'
            f'<div class="key"><span class="sw" style="background:{COL["NO"]}"></span>Los votos fueron a quienes no salieron electores</div>'
            f'<div class="key"><span class="sw" style="background:{COL["SD"]}"></span>Sin votos por candidato con nombre</div>'
            f'<div class="key"><span class="sw" style="background:{COL["SE"]}"></span>Sin elección (partido incorporado después)</div>')
page = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Buenos Aires 1815</title>
<meta name="description" content="Elección de los electores y de los siete diputados de Buenos Aires al Congreso de Tucumán (1815), con los votos de las actas primarias por mesa y las boletas de la Junta Electoral.">
<link href="https://fonts.googleapis.com/css2?family=Epilogue:wght@400;600;700&display=swap" rel="stylesheet">
<script>try{{const t=localStorage.getItem("tema");if(t)document.documentElement.dataset.theme=t;}}catch(e){{}}</script>
<style>{CSS}</style>
</head>
<body>
<header class="tope"><div class="fila">
 <a class="pill" href="https://azha2005.github.io/257arg/">Todos los atlas</a>
 <span class="marca">Buenos Aires, 1815</span>
 <span class="seg"><button class="pill on" data-m="vot" aria-pressed="true">Voto por mesa</button><button class="pill" data-m="part" aria-pressed="false">Votantes</button><button class="pill" data-m="jun" aria-pressed="false">Junta Electoral</button><button class="pill" data-m="mon" aria-pressed="false">Monarquía</button><button class="pill" data-m="ciu" aria-pressed="false">Ciudad</button></span>
 <a class="pill" href="../mapa1816/atlas_1816.html">Congreso de Tucumán</a>
 <button class="pill" id="tema" aria-label="Cambiar entre modo claro y oscuro">Modo oscuro</button>
</div></header>
<div class="cab">
 <h1>Diputados de Buenos Aires al Congreso, <span class="y">1815</span>, <span id="hModo"></span></h1>
 <p class="sub" id="hSub"></p>
 <div class="selista" id="selwrap" hidden><label for="opj">Votos por</label><select id="opj">{OPCIONES}</select></div>
</div>
<main>
 <div id="mapa">{mapa('vot')}{mapa('part')}{mapa('jun')}{mapa('mon')}{mapa_ciudad()}</div>
 <aside>
  <h2>La Junta Electoral</h2>
  <div class="met" id="met"></div>
  {hemiciclo('vot')}{hemiciclo('jun', 'aciertos')}{hemiciclo('mon', 'mon')}
  <div id="kv"><div class="key"><span class="sw" style="background:{COL['EC']}"></span>Electores de la ciudad (12)</div>
  <div class="key"><span class="sw" style="background:{COL['EV']}"></span>De campaña, con sus votos publicados (4)</div>
  <div class="key"><span class="sw" style="background:{COL['EN']}"></span>De campaña, sin votos publicados (7)</div></div>
  <h2>Resultados</h2>
  {barras_vot()}{barras_part()}{DJ['aciertos']['r']}{barras_mon()}{barras_ciu()}
  <h2>Mesa</h2>
  <div id="ficha"><span class="nota">Pasá el cursor o tocá una mesa del mapa.</span></div>
  <h2>Referencias</h2>
  <div id="kc">{CLAVES}</div><div id="km" hidden>{CLAVES_M}</div>
  <div class="key"><span class="sw" style="background:var(--resto)"></span>Dentro de la frontera, sin partido asignado</div>
  <div class="key"><span class="sw" style="background:var(--fuera)"></span>Fuera de la frontera (provincia de 1869)</div>
  <div class="key"><svg width="22" height="10" aria-hidden="true"><path class="front" d="M1,5L21,5"/></svg>Frontera de 1808 (HGIS de las Indias)</div>
  <div class="key"><svg width="22" height="10" aria-hidden="true"><path d="M1,5L21,5" stroke="currentColor" stroke-width="1.5"/></svg>Límite de sección electoral (I a IX)</div>
  <h2>Notas</h2>
  <div id="notas"></div>
 </aside>
</main>
<footer class="pie"><details><summary>Fuentes y notas</summary>{FUENTES}</details></footer>
<div id="tip"></div>
<script>{JS}</script>
</body>
</html>'''
(HERE / 'atlas_1815.html').write_text(page, encoding='utf-8')
control = {
    'votantes_campaña': 2718, 'mesas_con_cifra': sum(1 for m in MESAS if m['votantes']),
    'congreso_seguras': {m['mesa']: int(m['votantes']) for m in MESAS if m['eleccion'] == 'congreso'},
    'estado_vot': dict(Counter(estado_vot(k)[0] for k in NOMBRES)),
    'regulacion_top7': {r['votado']: int(r['votos']) for r in REG[:7]},
    'resto_km2_aprox': round(RESTO.area * 111 * 111 * KX), 'kb': round(len(page.encode('utf-8')) / 1024),
}
(HERE / 'CONTROL_1815.json').write_text(json.dumps(control, ensure_ascii=False, indent=1), encoding='utf-8')
print(json.dumps(control, ensure_ascii=False))
