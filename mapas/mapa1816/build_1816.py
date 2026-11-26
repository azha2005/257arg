"""Provincias Unidas, 1815-1816: elección del Congreso de Tucumán y debate de la monarquía, sobre el HGIS de las Indias.

Geometría: jurisdicciones vigentes en 1808 dentro del Virreinato del Río de la Plata y fronteras sin control colonial
(geometria/hgis_indias/rio_de_la_plata_1808.geojson, Stangl, doi:10.7910/DVN/YPEU5E, CC BY-NC-SA), agrupadas en los pueblos
que eligieron diputados según transcripciones/1816_congreso/unidades_1816.csv. Diputados, firmas y ausencias de la Wikipedia
(«Congreso de Tucumán» y «Declaración de independencia de la Argentina»); posturas en el debate de la monarquía en
diputados_1816.csv (ver POSTURAS_MONARQUIA.md). Estilo del visor de 1827.

    "C:/Users/JC/Desktop/Escritorio 26/mosaic_python-main/.venv/Scripts/python.exe" mapas/mapa1816/build_1816.py
"""
import csv, html, json, math, re
from collections import Counter, defaultdict
from pathlib import Path

import geopandas as gpd
import shapely
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TR = ROOT / 'transcripciones/1816_congreso'
T15 = ROOT / 'transcripciones/1815'
esc = html.escape


def leer(p):
    with open(p, encoding='utf-8') as f:
        return list(csv.DictReader(f))


UNI = leer(TR / 'unidades_1816.csv')
DIP = leer(TR / 'diputados_1816.csv')
assert len(DIP) == 35 and sum(d['firmo'] == 'si' for d in DIP) == 29          # 33 de la Wikipedia + Carrasco y Zegada
CAT = {}
NOTA_U = defaultdict(list)
REPQ = defaultdict(set)
for r in UNI:
    CAT.setdefault(r['unidad'], r['categoria'])
    assert CAT[r['unidad']] == r['categoria'], r
    if r['nota']:
        NOTA_U[r['unidad']].append(r['nota'])
    if r['republiqueta']:
        REPQ[r['unidad']].add(r['republiqueta'])
DIPU = defaultdict(list)
for d in DIP:
    assert d['unidad'] in CAT, d
    DIPU[d['unidad']].append(d)
for u, c in CAT.items():
    assert (c in ('REP', 'AUS')) == bool(DIPU.get(u)), u

# ------------------------------------------------------------------ geometría (Albers sudamericana)
ALB = 'ESRI:102033'
hg = gpd.read_file(ROOT / 'geometria/hgis_indias/rio_de_la_plata_1808.geojson')
assert set(hg.id) == {r['hgis_id'] for r in UNI}, set(hg.id) ^ {r['hgis_id'] for r in UNI}
hg['unidad'] = hg.id.map({r['hgis_id']: r['unidad'] for r in UNI})
hg = hg.to_crs(ALB)
GEOM = {u: shapely.make_valid(unary_union(list(g.geometry))).buffer(0) for u, g in hg.groupby('unidad')}
# sin solapes ni rendijas del HGIS (cobertura.py; en caché, la primera vez tarda unos minutos)
import cobertura
GEOM = cobertura.cargar(GEOM, [ROOT / 'geometria/hgis_indias/rio_de_la_plata_1808.geojson', TR / 'unidades_1816.csv'],
                        HERE / 'cobertura_cache.pkl')
assert shapely.coverage_is_valid(list(GEOM.values())), 'cobertura inválida'
print('cobertura', cobertura.informe(GEOM))
CTX = gpd.read_file(ROOT / 'geometria/hgis_indias/contexto_1808.geojson').to_crs(ALB)
# Buenos Aires con la costa del SHP de 1869, la de las mesas de 1815 (pedido del usuario, 19-nov-2026): la del HGIS tiene un
# vértice cada 3,3 km y en los recuadros salía en rectas. Fuera los pedazos del HGIS que el SHP deja en el agua (los que no
# tocan otro pueblo); adentro la tierra de 1869 que no es de ningún pueblo y toca Buenos Aires (costa, islas del delta).
_p69 = gpd.read_file(ROOT / 'geometria/Base deptos 1869-2022/Departamentos_1869.shp', encoding='utf-8')
P69 = unary_union([shapely.make_valid(x).buffer(0) for x in _p69[_p69.PROV_COD.isin(['06', '02'])].to_crs(ALB).geometry]).buffer(0)


def _partes(g):
    return [p for p in getattr(g, 'geoms', [g]) if p.geom_type == 'Polygon' and not p.is_empty]


_otros = unary_union([g for u, g in GEOM.items() if u != 'Buenos Aires'])
_ba = GEOM['Buenos Aires']
_mar = [p for p in _partes(_ba.difference(P69)) if p.distance(_otros) > 1]
_tierra = [p for p in _partes(P69.difference(_ba).difference(_otros)) if p.distance(_ba) < 1 and p.area > 1e4]
COSTA_BA = dict(agua_km2=round(sum(p.area for p in _mar) / 1e6, 1), tierra_km2=round(sum(p.area for p in _tierra) / 1e6, 1))
GEOM['Buenos Aires'] = shapely.set_precision(unary_union([_ba.difference(unary_union(_mar)), *_tierra]).difference(_otros), 1.0)
# nodado común otra vez (paso 5 de cobertura.py): cada cara de la red de bordes va al pueblo que la contiene
_us = sorted(GEOM, key=lambda u: GEOM[u].area)
_tree = shapely.STRtree([GEOM[u] for u in _us])
_asig = {u: [] for u in _us}
for _f in shapely.get_parts(shapely.polygonize(shapely.get_parts(unary_union([GEOM[u].boundary for u in _us])))):
    _hit = [_us[i] for i in _tree.query(_f.representative_point(), predicate='within')]
    if _hit:
        _asig[_hit[0]].append(_f)
    elif _f.area < 1e6:
        _c = [(_f.boundary.intersection(GEOM[_us[i]].boundary).length, _us[i]) for i in _tree.query(_f, predicate='touches')]
        _c = [c for c in _c if c[0] > 0]
        if _c:
            _asig[max(_c)[1]].append(_f)
GEOM = {u: unary_union(_asig[u]) for u in GEOM}
assert shapely.coverage_is_valid(list(GEOM.values())), 'cobertura inválida tras la costa de Buenos Aires'
print('costa de Buenos Aires (SHP 1869):', COSTA_BA)
TODO = unary_union(list(GEOM.values()))
# la unión deja 25 huecos de área cero entre pueblos vecinos (redondeo; Oruro/Arque, Lipes/Porco...): el contorno los dibujaba
# como puntitos grises. Fuera los de menos de 1 km²; quedan el Poopó y el delta del Paraná.
TODO = unary_union([shapely.Polygon(p.exterior, [h for h in p.interiors if shapely.Polygon(h).area > 1e6])
                    for p in getattr(TODO, 'geoms', [TODO])])
ORDEN = sorted(GEOM, key=lambda u: -GEOM[u].area)
GS = dict(zip(ORDEN, shapely.coverage_simplify([GEOM[u] for u in ORDEN], 1500)))   # simplificada sin abrir rendijas

W, H = 760, 980
x0, y0, x1, y1 = TODO.bounds
x0, x1 = x0 - (x1 - x0) * .04, x1 + (x1 - x0) * .04
y0, y1 = y0 - (y1 - y0) * .02, y1 + (y1 - y0) * .02
S = min(W / (x1 - x0), H / (y1 - y0))
OX, OY = (W - (x1 - x0) * S) / 2, (H - (y1 - y0) * S) / 2


def P(x, y):
    return OX + (x - x0) * S, OY + (y1 - y) * S


def path(g, tol=1500):
    if g.is_empty:
        return ''
    g = g.simplify(tol, preserve_topology=True)
    out = []
    for poly in getattr(g, 'geoms', [g]):
        if poly.geom_type != 'Polygon':
            continue
        for ring in [poly.exterior, *poly.interiors]:
            pts = [P(*c) for c in ring.coords]
            if len(pts) >= 4:
                out.append('M' + 'L'.join(f'{a:.1f},{b:.1f}' for a, b in pts) + 'Z')
    return ''.join(out)


def mix(hexc, t):
    r, g_, b = (int(hexc[i:i + 2], 16) for i in (1, 3, 5))
    return '#%02x%02x%02x' % tuple(round(255 + (c - 255) * t) for c in (r, g_, b))


# ------------------------------------------------------------------ categorías y listas
COL = {'REP': '#1f6f8b', 'AUS': '#7fb3c4', 'LIGA': '#b4472f', 'PAR': '#9a8a3c', 'OCU': '#6e5f86', 'IND': 'var(--resto)', 'MAL': '#bdbdbd'}
ROT = {'REP': 'Representada en el Congreso el 9 de julio', 'AUS': 'Eligió diputado, ausente el 9 de julio',
       'LIGA': 'Liga de los Pueblos Libres (Artigas)', 'PAR': 'Paraguay (independiente de hecho)',
       'OCU': 'Alto Perú en poder realista, sin diputado', 'IND': 'Sin control colonial (pueblos indígenas)', 'MAL': 'Malvinas, abandonadas en 1811'}
LCOL = {'A': '#c0862a', 'B': '#2b5d9a', 'C': '#3f8f5a', 'D': '#b3ada3'}
LROT = {'A': 'Monarquía incaica', 'B': 'Monarquía constitucional, sin el Inca', 'C': 'Consultar a los pueblos o república',
        'D': 'Sin postura conocida'}
BASE = {'explicita': 'intervención propia', 'diputacion': 'por su diputación (informe de Sáenz)', 'cercania': 'por cercanía',
        'secundaria': 'fuente secundaria', 'contradictorio': 'fuentes contradictorias', 'sin_dato': 'sin dato', 'ausente': 'ausente del debate'}


TINTE = ('LIGA', 'PAR', 'OCU')


def fill_con(u):
    c = CAT[u]
    if c == 'REP':
        dd = DIPU[u]
        return mix(COL['REP'], .35 + .65 * sum(d['firmo'] == 'si' for d in dd) / len(dd))
    return COL[c]


def lista_u(u):
    dd = DIPU.get(u, [])
    cnt = Counter(d['lista'] for d in dd if d['lista'] != 'D')
    if not cnt:
        return ('D', 1.0) if dd else (None, None)
    l, n = cnt.most_common(1)[0]
    if len(cnt) > 1 and cnt.most_common(2)[1][1] == n:
        return 'E', n / len(dd)                         # empate entre listas
    return l, n / len(dd)


def fill_mon(u):
    l, q = lista_u(u)
    if l is None:                                   # sin diputados: la situación del pueblo, en un tono claro
        return mix(COL[CAT[u]], .3) if CAT[u] in TINTE else 'var(--resto)'
    if l == 'E':
        return '#8c8c8c'
    return mix(LCOL[l], .35 + .65 * q) if l != 'D' else LCOL['D']


# ------------------------------------------------------------------ voto popular de Buenos Aires por lista (cadena de 1815)
# Totales del atlas de 1815 (mapas/mapa1815/mesas_1815_mon.geojson, que exporta build_1815.py): cada voto de la mesa sigue
# a su elector y se reparte 1/7 en su boleta; en la ciudad, votos por candidato divididos por 12 (doce nombres por votante).
VPOP = Counter()
for _f in json.loads((ROOT / 'mapas/mapa1815/mesas_1815_mon.geojson').read_text(encoding='utf-8'))['features']:
    for _l in ('A', 'B', 'C', 'D', 'no', 'fuera'):
        VPOP[_l] += _f['properties'][_l] or 0
VPOP['junta'] = sum(VPOP[l] for l in ('A', 'B', 'C', 'D', 'no'))      # votos que llegan a la Junta Electoral
VPOP['total'] = VPOP['junta'] + VPOP['fuera']
assert VPOP['A'] == VPOP['C'] == VPOP['D'] == 0 and VPOP['B'] > 0, VPOP


def n0(x):
    return f'{round(x):,}'.replace(',', '.')


# ------------------------------------------------------------------ fichas
def fila_dip(d, mon):
    est = '' if d['firmo'] == 'si' else f" <span class='warn'>(no firmó: {esc(d['ausencia'])})</span>"
    if not mon:
        return f"<p class='nota'><b>{esc(d['diputado'])}</b>{est}</p>"
    return (f"<p class='nota'><span class='sw' style='background:{LCOL[d['lista']]}'></span> <b>{esc(d['diputado'])}</b>{est}: "
            f"{LROT[d['lista']].lower()} ({BASE[d['base']]}). {esc(d['detalle'])}</p>")


def ficha(u, mon=False):
    c = CAT[u]
    out = [f"<b>{esc(u)}</b> · {ROT[c].lower()}"]
    dd = DIPU.get(u, [])
    if dd:
        out.append(f"<p>{len(dd)} diputado{'s' if len(dd) > 1 else ''}, {sum(d['firmo'] == 'si' for d in dd)} firmaron el acta.</p>")
        out += [fila_dip(d, mon) for d in dd]
    if u == 'Buenos Aires':
        out.append("<p class='nota'>Voto popular de Buenos Aires por lista (estimado, ver el atlas de 1815): de "
                   f"{n0(VPOP['total'])} votos de las mesas con votos por candidato, {n0(VPOP['B'])} llegan a diputados de la lista B, "
                   f"{n0(VPOP['fuera'])} fueron a quienes no salieron electores y {n0(VPOP['no'])} a nombres que "
                   "no salieron diputados.</p>")
    if REPQ.get(u):
        out.append(f"<p class='nota'>Republiqueta (guerrilla patriota) de {esc(', '.join(sorted(REPQ[u])))} en 1815-1816.</p>")
    out += [f"<p class='nota'>{esc(n)}</p>" for n in dict.fromkeys(NOTA_U.get(u, []))]
    return ''.join(out)


FC = {u: ficha(u) for u in GEOM}
FM = {u: ficha(u, True) for u in GEOM}

# ------------------------------------------------------------------ Buenos Aires por mesa (1815), en el modo Monarquía
# Lo exporta mapas/mapa1815/build_1815.py: cada mesa con su voto popular por lista (voto -> elector -> boleta -> diputado).
MES = gpd.read_file(ROOT / 'mapas/mapa1815/mesas_1815_mon.geojson').to_crs(ALB)
for k, h in json.loads((ROOT / 'mapas/mapa1815/mesas_1815_mon_fichas.json').read_text(encoding='utf-8')).items():
    FM['Mesa · ' + k] = h + "<p class='nota'>Mesa de 1815 (ver el atlas de Buenos Aires 1815).</p>"
MES_COL = {'NO': '#dfe5e8', 'SD': '#e9dcc0', 'SE': '#cdc8bd'}          # los de mapa1815 (COL['NO'], ['SD'], ['SE'])
_ba = MES[(MES.mesa != 'Patagones') & (MES.mesa != '_resto')]
BA_BB = shapely.unary_union(list(_ba.geometry)).bounds
INS = (470, 592, 288, 340)                                              # recuadro: x, y, ancho, alto (sobre el Atlántico)
_cx0, _cy0, _cx1, _cy1 = BA_BB
_s = min((INS[2] - 16) / (_cx1 - _cx0), (INS[3] - 36) / (_cy1 - _cy0))
_ox = INS[0] + (INS[2] - (_cx1 - _cx0) * _s) / 2
_oy = INS[1] + 26 + (INS[3] - 26 - (_cy1 - _cy0) * _s) / 2


def P_INS(x, y):
    return _ox + (x - _cx0) * _s, _oy + (_cy1 - y) * _s


def path_p(g, proj, tol):
    g = g.simplify(tol, preserve_topology=True)
    out = []
    for poly in getattr(g, 'geoms', [g]):
        if poly.geom_type != 'Polygon':
            continue
        for ring in [poly.exterior, *poly.interiors]:
            pts = [proj(*c) for c in ring.coords]
            if len(pts) >= 4:
                out.append('M' + 'L'.join(f'{a:.1f},{b:.1f}' for a, b in pts) + 'Z')
    return ''.join(out)


def capa_mesas(proj, tol, pref):
    out = []
    for i, r in enumerate(MES.itertuples()):
        d = path_p(r.geometry, proj, tol)
        if r.mesa == '_resto':
            out.append(f'<path d="{d}" fill="var(--resto)" stroke="var(--borde)" stroke-width=".4"/>')
            continue
        out.append(f'<path id="{pref}{i}" d="{d}" class="u" data-s="{esc("Mesa · " + r.mesa)}" fill="{r.fill}" style="stroke-width:.5"/>')
    return ''.join(out)


def recuadro_ba():
    x, y, w, h = INS
    bx0, by0 = P(BA_BB[0], BA_BB[3])
    bx1, by1 = P(BA_BB[2], BA_BB[1])
    return (f'<rect class="mk2" x="{bx0 - 2:.1f}" y="{by0 - 2:.1f}" width="{bx1 - bx0 + 4:.1f}" height="{by1 - by0 + 4:.1f}"/>'
            f'<rect class="ins" x="{x}" y="{y}" width="{w}" height="{h}"/>'
            f'<clipPath id="clip-ba"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>'
            f'<g clip-path="url(#clip-ba)">{capa_mesas(P_INS, 200, "mi-")}</g>'
            f'<text class="tit" x="{x + 6}" y="{y + 16}">Buenos Aires por mesa (1815)</text>'
            f'<rect class="ins" x="{CB[0]}" y="{CB[1]}" width="{CB[2]}" height="{CB[3]}"/>'
            f'<clipPath id="clip-ciu"><rect x="{CB[0]}" y="{CB[1]}" width="{CB[2]}" height="{CB[3]}"/></clipPath>'
            f'<g clip-path="url(#clip-ciu)">{capa_mesas(P_CB, 20, "mc-")}</g>'
            f'<text class="tit" x="{CB[0] + 2}" y="{CB[1] - 4}" style="font-size:10px">Ciudad y alrededores</text>')


_ciu = MES[MES.mesa == 'Ciudad'].geometry.iloc[0].centroid
CB = (INS[0] + 6, INS[1] + INS[3] - 110, 112, 104)
_cw = 26000                                                           # media ventana en metros
_cs = CB[2] / (2 * _cw)


def P_CB(x, y):
    return CB[0] + (x - _ciu.x + 8000 + _cw) * _cs, CB[1] + CB[3] / 2 + (_ciu.y - y) * _cs


# ------------------------------------------------------------------ mapa
def mapa(modo):
    out = [f'<defs><pattern id="rq-{modo}" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
           '<rect width="1.6" height="6" fill="rgba(255,255,255,.55)"/></pattern></defs>']
    for r in CTX.itertuples():
        out.append(f'<path class="fuera" d="{path(r.geometry, 4000)}"/>')
    for i, u in enumerate(ORDEN):
        fill = fill_con(u) if modo == 'con' else ('var(--resto)' if u == 'Buenos Aires' else fill_mon(u))
        gid = f'g-{modo}-{i}'
        out.append(f'<defs><path id="{gid}" d="{path(GS[u], 0)}"/></defs><use href="#{gid}" class="u" data-s="{esc(u)}" fill="{fill}"/>')
        if modo == 'con' and REPQ.get(u):
            out.append(f'<use href="#{gid}" class="hatch" fill="url(#rq-{modo})"/>')
    if modo == 'mon':
        out.append(capa_mesas(P, 400, 'mm-'))
    out.append(f'<path class="cont" d="{path(TODO, 3000)}"/>')
    if modo == 'mon':
        out.append(recuadro_ba())
    for r in CTX.itertuples():
        c = r.geometry.representative_point()
        x, y = P(c.x, c.y)
        x = min(max(x, 40), W - 40)
        out.append(f'<text class="ctx" x="{x:.0f}" y="{y:.0f}">{esc(r.nombre)}</text>')
    for u in (('Córdoba',) if modo == 'mon' else ('Buenos Aires', 'Córdoba')) + ('Tucumán', 'Salta', 'Mendoza', 'Paraguay', 'Banda Oriental', 'Charcas', 'La Paz'):
        c = GEOM[u].representative_point()
        x, y = P(c.x, c.y)
        out.append(f'<text class="lab2" x="{x:.0f}" y="{y:.0f}">{esc(u)}</text>')
    return (f'<svg viewBox="0 0 {W} {H}" class="mapa" id="svg-{modo}" role="img"{"" if modo == "con" else " hidden"} '
            f'aria-label="Mapa de las Provincias Unidas en 1816">{"".join(out)}</svg>')


# ------------------------------------------------------------------ hemiciclo de 35
def asientos(n=35, filas=4, r0=80, r1=185):
    radios = [r0 + (r1 - r0) * i / (filas - 1) for i in range(filas)]
    cuenta = [round(n * r / sum(radios)) for r in radios]
    cuenta[-1] += n - sum(cuenta)
    pts = []
    for r, c in zip(radios, cuenta):
        for j in range(c):
            pts.append((math.pi * (1 - j / (c - 1)) if c > 1 else math.pi / 2, r))
    pts.sort(key=lambda t: (-t[0], t[1]))
    return [(210 + r * math.cos(a), 205 - r * math.sin(a)) for a, r in pts]


def hemi(modo):
    if modo == 'con':
        dd = sorted(DIP, key=lambda d: (d['firmo'] != 'si', d['unidad']))
        col = lambda d: COL['REP'] if d['firmo'] == 'si' else COL['AUS']
        txt = lambda d: f"{d['diputado']} · {d['unidad']} · {'firmó' if d['firmo'] == 'si' else 'ausente: ' + d['ausencia']}"
        n, s = 29, 'firmaron'
    else:
        dd = sorted(DIP, key=lambda d: 'ACBD'.index(d['lista']))
        col = lambda d: LCOL[d['lista']]
        txt = lambda d: f"{d['diputado']} · {d['unidad']} · {LROT[d['lista']]} ({BASE[d['base']]})"
        n, s = 35, 'diputados'
    c = ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="{col(d)}" data-t="{esc(txt(d))}"/>' for (x, y), d in zip(asientos(), dd))
    return (f'<svg viewBox="0 0 420 222" class="hemi" id="hemi-{modo}"{"" if modo == "con" else " hidden"}>{c}'
            f'<text x="210" y="196" text-anchor="middle" class="hn">{n}</text><text x="210" y="214" text-anchor="middle" class="hs">{s}</text></svg>')


def barra(col, t, v, w):
    return (f'<div class="bar"><span class="sw" style="background:{col}"></span><span class="t">{t}</span><span class="v">{v}</span>'
            f'<div class="track"><i style="width:{w:.1f}%;background:{col}"></i></div></div>')


def res_con():
    out = []
    for u in sorted(DIPU, key=lambda u: (-len(DIPU[u]), u)):
        dd = DIPU[u]
        f = sum(d['firmo'] == 'si' for d in dd)
        out.append(barra(fill_con(u), esc(u), f'<b>{f}</b> de {len(dd)}', 100 * len(dd) / 7))
    out.append('<p class="nota">Firmantes del acta del 9 de julio sobre diputados elegidos. Ausentes: Corro (misión ante Artigas), '
               'Fernández Campero (al frente de tropas), Moldes (detenido), Pueyrredón (Director Supremo), Carrasco (Ejército del Norte, '
               'incorporado el 17 de agosto) y Zegada (Tarija, sin razones conocidas).</p>')
    return '<div id="res-con">' + ''.join(out) + '</div>'


def res_mon():
    cnt = Counter(d['lista'] for d in DIP)
    out = [barra(LCOL[l], LROT[l], f'<b>{cnt[l]}</b> de 35', 100 * cnt[l] / 35) for l in 'ABCD']
    T = VPOP['total']
    out.append('<p class="nota"><b>Voto popular estimado por lista</b>, solo Buenos Aires (la única con votos primarios conservados): '
               'votos de cada mesa que siguen a su elector y se reparten en los siete nombres de su boleta en la Junta Electoral. En la '
               'ciudad cada votante escribía doce nombres: sus votos por candidato se dividen por 12.</p>')
    for l in 'ABCD':
        out.append(barra(LCOL[l], LROT[l], f'<b>{n0(VPOP[l])}</b>', 100 * VPOP[l] / T))
    out.append(barra('#8f8f8f', 'A nombres que no salieron diputados', f"<b>{n0(VPOP['no'])}</b>", 100 * VPOP['no'] / T))
    out.append(barra('#c2577a', 'A quienes no salieron electores', f"<b>{n0(VPOP['fuera'])}</b>", 100 * VPOP['fuera'] / T))
    out.append('<p class="nota"><b>Por mesa</b> (Buenos Aires, 1815): parte del voto popular de cada mesa que llega a diputados de la '
               'lista B; el resto fue a nombres que no salieron diputados o a quienes no fueron electores.</p>')
    for r in sorted(MES.itertuples(), key=lambda r: -r.total):
        if r.mesa == '_resto' or not r.total:
            continue
        q = 100 * r.B / r.total
        out.append(barra(r.fill, esc(r.mesa), f'<b>{round(r.B)}</b> de {round(r.total)} · {q:.1f}'.replace('.', ',') + ' %', q))
    out.append('<p class="nota">Los siete diputados porteños quedan en la lista B, así que todo lo que llega a diputados va a B. '
               'No hubo votación nominal sobre la forma de gobierno: las listas salen de las intervenciones en El Redactor y de '
               'trabajos históricos (ver Fuentes).</p>')
    return '<div id="res-mon" hidden>' + ''.join(out) + '</div>'


TXT = {
    'con': dict(nombre='el Congreso de Tucumán',
                sub='Los pueblos que eligieron diputados en 1815-1816 sobre las jurisdicciones de 1808. El Alto Perú, salvo Charcas, Chichas y '
                    'Mizque (que eligieron durante la tercera expedición), estaba en poder realista tras Sipe-Sipe; la Liga de Artigas no '
                    'mandó diputados y el Paraguay no contestó la invitación.',
                met='<span>Diputados <b>35</b></span><span>Firmantes <b>29</b></span><span>Pueblos representados <b>16</b></span>'),
    'mon': dict(nombre='el debate de la monarquía',
                sub='Julio y agosto de 1816: casi todos aceptaban una monarquía constitucional y la división fue el Inca con sede en el '
                    'Cuzco. Cada diputado va a la lista más cercana a su postura; el color de cada pueblo es la lista de la mayoría de '
                    'sus diputados y el tono, qué parte de ellos.',
                met='<span>Incaica <b>13</b></span><span>Sin el Inca <b>9</b></span><span>Consultar <b>2</b></span><span>Sin dato <b>11</b></span>'),
}
NOTAS = {
    'con': '<p class="nota">Tono: proporción de los diputados del pueblo que firmaron el acta. Rayado: zona con republiqueta (guerrilla '
           'patriota) en 1815-1816, sin implicar control. Córdoba se había declarado en la Liga en 1815 pero mandó diputados. '
           'La Puna va con Jujuy, Orán con Salta y Patagones con Buenos Aires.</p>',
    'mon': '<p class="nota">Base de cada asignación en la ficha: intervención propia en El Redactor, la de toda su diputación según el '
           'informe de Sáenz (Córdoba, Salta, Buenos Aires), cercanía o fuente secundaria. Gris oscuro: empate entre listas. Fuera de '
           'la lista: Zudáñez (Charcas, desde 1817), el único republicano declarado según Pérez Guilhou.</p>'
           '<p class="nota">Única votación nominal conocida del período: el traslado a Buenos Aires (25 de septiembre de 1816), 28 votos '
           'con la oposición de Pérez Bulnes, Salguero, Boedo y Pacheco de Melo.</p>',
}

CSS = re.search(r"CSS = '''(.*?)'''", (ROOT / 'mapas/mapa1827/build_1827.py').read_text(encoding='utf-8'), re.S).group(1)
CSS += '''
.mapa .fuera{fill:var(--fuera);stroke:var(--color-rule);stroke-width:.6}
.ctx{font:italic 12px var(--font-display);fill:var(--color-muted);text-anchor:middle;pointer-events:none}
.lab2{font:600 11px var(--font-display);fill:var(--color-ink);text-anchor:middle;pointer-events:none;paint-order:stroke;stroke:var(--color-paper);stroke-width:3px}
.hatch{pointer-events:none}
.mk2{fill:none;stroke:var(--color-ink-2);stroke-width:1;stroke-dasharray:3 2;pointer-events:none}
#kv[hidden],#kl[hidden]{display:none}
.nota .sw{display:inline-block;width:10px;height:10px;border-radius:2px;vertical-align:middle}
'''

FUENTES = ('<p><b>Geometría</b>: W. Stangl, «Territorial gazetteer for Spanish America, 1701-1808», Harvard Dataverse, '
           'doi:10.7910/DVN/YPEU5E (CC BY-NC-SA 4.0): jurisdicciones vigentes en 1808 dentro del Virreinato del Río de la Plata y '
           'fronteras sin control colonial (Chaco, Patagonia, Bopis, Guaycurús), agrupadas en los pueblos de 1816. Límites de 1808, '
           'no de 1816.</p>'
           '<p><b>Diputados y firmas</b>: Wikipedia en español, «Congreso de Tucumán» (rev. 176283968) y «Declaración de independencia '
           'de la Argentina» (rev. 175671186). Liga de los Pueblos Libres y Paraguay, del mismo artículo; republiquetas, del artículo '
           '«Republiqueta».</p>'
           '<p><b>Debate de la monarquía</b>: El Redactor del Congreso Nacional (Biblioteca de Mayo XIX); D. Pérez Guilhou, Las ideas '
           'monárquicas en el Congreso de Tucumán (1966); R. Fraga, Anales ANCMyP (2016); N. Souto, Anuario IHA 16 (2016); E. Ravignani, '
           '«La Constitución de 1819» (informe de Sáenz a la Junta Electoral); J. G. Durán, Teología 120 (2016); M. C. Aroca, '
           'diputados cuyanos (Dialnet). Detalle en transcripciones/1816_congreso/POSTURAS_MONARQUIA.md.</p>'
           '<p><b>Voto popular de Buenos Aires</b>: Sesiones de la Junta Electoral, DHA t. VIII (1917), ver el atlas de 1815.</p>')

JS = '''(()=>{
const FC=%s,FM=%s,T=%s;const $=id=>document.getElementById(id);const tip=$("tip");let modo="con";const F=()=>modo==="mon"?FM:FC;
function poner(m){modo=m;
 document.querySelectorAll("[data-m]").forEach(b=>{const on=b.dataset.m===m;b.classList.toggle("on",on);b.setAttribute("aria-pressed",on)});
 ["svg","hemi","res"].forEach(p=>["con","mon"].forEach(k=>{const e=$(p+"-"+k);if(e)e.toggleAttribute("hidden",k!==m)}));
 $("kv").toggleAttribute("hidden",m!=="con");$("kl").toggleAttribute("hidden",m!=="mon");
 const t=T[m];$("hModo").textContent=t.nombre;$("hSub").innerHTML=t.sub;$("met").innerHTML=t.met;$("notas").innerHTML=t.notas;
 $("ficha").innerHTML='<span class="nota">Pasá el cursor o tocá un pueblo del mapa.</span>';history.replaceState(null,"","#"+m);}
const ver=(e,t,rico)=>{tip.style.display="block";if(rico){if(tip.dataset.k!==t){tip.innerHTML='<div class="tipf">'+rico+"</div>";tip.dataset.k=t}}else{tip.textContent=t;tip.dataset.k=""}
 const w=tip.offsetWidth,h=tip.offsetHeight;let x=e.clientX+14,y=e.clientY+14;if(x+w>innerWidth-8)x=e.clientX-w-14;if(y+h>innerHeight-8)y=Math.max(8,innerHeight-h-8);
 tip.style.left=Math.max(8,x)+"px";tip.style.top=y+"px"};
document.querySelectorAll(".hemi circle").forEach(c=>{c.onmousemove=e=>ver(e,c.dataset.t);c.onmouseleave=()=>tip.style.display="none"});
document.querySelectorAll("[data-m]").forEach(b=>b.onclick=()=>poner(b.dataset.m));
document.querySelectorAll(".u").forEach(p=>{
 p.onclick=()=>{document.querySelectorAll(".u.sel").forEach(x=>x.classList.remove("sel"));
  document.querySelectorAll('.u[data-s="'+p.dataset.s+'"]').forEach(x=>x.classList.add("sel"));$("ficha").innerHTML=F()[p.dataset.s];
  if(matchMedia("(max-width:60rem)").matches)$("ficha").scrollIntoView({behavior:"smooth",block:"nearest"})};
 p.onmouseenter=()=>{$("ficha").innerHTML=F()[p.dataset.s]};
 p.onmousemove=e=>ver(e,modo+p.dataset.s,F()[p.dataset.s]);p.onmouseleave=()=>{tip.style.display="none";tip.dataset.k=""}});
const oscuro=()=>{const r=document.documentElement;return r.dataset.theme?r.dataset.theme==="dark":matchMedia("(prefers-color-scheme: dark)").matches};
const rotTema=()=>{$("tema").textContent=oscuro()?"Modo claro":"Modo oscuro"};
$("tema").onclick=()=>{const r=document.documentElement;r.dataset.theme=oscuro()?"light":"dark";try{localStorage.setItem("tema",r.dataset.theme)}catch(_){};rotTema()};rotTema();
poner(location.hash.slice(1)==="mon"?"mon":"con");
})();''' % (json.dumps(FC, ensure_ascii=False), json.dumps(FM, ensure_ascii=False),
            json.dumps({m: dict(TXT[m], notas=NOTAS[m]) for m in TXT}, ensure_ascii=False))

KV = ''.join(f'<div class="key"><span class="sw" style="background:{COL[k]}"></span>{ROT[k]}</div>' for k in COL)
KV += '<div class="key"><span class="sw" style="background:repeating-linear-gradient(45deg,#6e5f86 0 3px,#fff 3px 5px)"></span>Republiqueta en 1815-1816</div>'
KL = ''.join(f'<div class="key"><span class="sw" style="background:{LCOL[k]}"></span>{LROT[k]}</div>' for k in 'ABCD')
KL += (f'<div class="key"><span class="sw" style="background:linear-gradient(90deg,#cfd9e6,{LCOL["B"]})"></span>Mesa de Buenos Aires: parte de su voto popular que llega a la lista B</div>'
       f'<div class="key"><span class="sw" style="background:{MES_COL["NO"]}"></span>Mesa cuyos votos fueron a quienes no salieron electores</div>'
       f'<div class="key"><span class="sw" style="background:{MES_COL["SD"]}"></span>Mesa sin votos por candidato con nombre</div>'
       f'<div class="key"><span class="sw" style="background:{MES_COL["SE"]}"></span>Partido sin elección en 1815</div>')
KL += '<div class="key"><span class="sw" style="background:#8c8c8c"></span>Empate entre listas</div>'
KL += ''.join(f'<div class="key"><span class="sw" style="background:{mix(COL[k], .3)}"></span>{t}</div>' for k, t in
              (('LIGA', 'Liga de los Pueblos Libres, sin diputados'), ('PAR', 'Paraguay, independiente de hecho, sin diputados'),
               ('OCU', 'Alto Perú en poder realista, sin diputado')))
KL += '<div class="key"><span class="sw" style="background:var(--resto)"></span>Sin control colonial (pueblos indígenas)</div>'

page = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Congreso de Tucumán 1816</title>
<meta name="description" content="Los pueblos de las Provincias Unidas que eligieron diputados al Congreso de Tucumán (1815-1816), la Liga de los Pueblos Libres, el Paraguay y el Alto Perú ocupado, y la postura de cada diputado en el debate de la monarquía.">
<link href="https://fonts.googleapis.com/css2?family=Epilogue:wght@400;600;700&display=swap" rel="stylesheet">
<script>try{{const t=localStorage.getItem("tema");if(t)document.documentElement.dataset.theme=t;}}catch(e){{}}</script>
<style>{CSS}</style>
</head>
<body>
<header class="tope"><div class="fila">
 <a class="pill" href="https://azha2005.github.io/257arg/">Todos los atlas</a>
 <span class="marca">Provincias Unidas, 1816</span>
 <span class="seg"><button class="pill on" data-m="con" aria-pressed="true">Congreso</button><button class="pill" data-m="mon" aria-pressed="false">Monarquía</button></span>
 <a class="pill" href="../mapa1815/atlas_1815.html">Buenos Aires 1815</a>
 <button class="pill" id="tema" aria-label="Cambiar entre modo claro y oscuro">Modo oscuro</button>
</div></header>
<div class="cab">
 <h1>Provincias Unidas, <span class="y">1816</span>, <span id="hModo"></span></h1>
 <p class="sub" id="hSub"></p>
</div>
<main>
 <div id="mapa">{mapa('con')}{mapa('mon')}</div>
 <aside>
  <h2>El Congreso</h2>
  <div class="met" id="met"></div>
  {hemi('con')}{hemi('mon')}
  <h2>Resultados</h2>
  {res_con()}{res_mon()}
  <h2>Pueblo</h2>
  <div id="ficha"><span class="nota">Pasá el cursor o tocá un pueblo del mapa.</span></div>
  <h2>Referencias</h2>
  <div id="kv">{KV}</div><div id="kl" hidden>{KL}</div>
  <div class="key"><span class="sw" style="background:var(--fuera)"></span>Chile, Perú y América portuguesa (contexto)</div>
  <h2>Notas</h2>
  <div id="notas"></div>
 </aside>
</main>
<footer class="pie"><details><summary>Fuentes y notas</summary>{FUENTES}</details></footer>
<div id="tip"></div>
<script>{JS}</script>
</body>
</html>'''
(HERE / 'atlas_1816.html').write_text(page, encoding='utf-8')
control = {'unidades': len(GEOM), 'por_categoria': dict(Counter(CAT.values())), 'diputados': len(DIP),
           'firmantes': sum(d['firmo'] == 'si' for d in DIP), 'listas': dict(Counter(d['lista'] for d in DIP)),
           'bases': dict(Counter(d['base'] for d in DIP)),
           'voto_popular_ba': {k: round(v, 1) for k, v in VPOP.items()}, 'kb': round(len(page.encode('utf-8')) / 1024)}
(HERE / 'CONTROL_1816.json').write_text(json.dumps(control, ensure_ascii=False, indent=1), encoding='utf-8')
print(json.dumps(control, ensure_ascii=False))

import poster_1816
print(json.dumps(poster_1816.construir(globals()), ensure_ascii=False, default=str))
