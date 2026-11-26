"""Ciudad de Buenos Aires: representantes de 1829 por parroquia y senadores y diputados provinciales por cuatro distritos (186_).

Fuentes: recortes de prensa aportados por Fede (transcripciones/1829/ y transcripciones/186x_cuatro_distritos/).
Geometría: contorno y parroquias de 1864 (geometria/parroquias_capital_1864_1898/, trazo «base», sin modificarlas). Las ocho
parroquias de 1829: límites de 1769 (Briand) sobre los ejes actuales de las calles (transcripciones/1829/limites_1769.csv y
calles_1769_osm.geojson, de calles_osm.py) y, al norte de Paraguay y en el sudeste, la asignación de las parroquias de 1864
(genealogia_1864_1829.csv). Iglesias confirmadas con USIG y OpenStreetMap (iglesias_1829_confirmadas.csv); el build
exige que cada una caiga en su parroquia.

    "C:/Users/JC/Desktop/Escritorio 26/mosaic_python-main/.venv/Scripts/python.exe" mapas/mapa1829/build_1829.py
"""
import ast, csv, html, json, math
from pathlib import Path

import geopandas as gpd
import shapely
from shapely.geometry import Polygon
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
T29 = ROOT / 'transcripciones/1829'
T6X = ROOT / 'transcripciones/186x_cuatro_distritos'


def leer(p):
    with open(p, encoding='utf-8') as f:
        return list(csv.DictReader(f))


# ------------------------------------------------------------------ geometría
g = gpd.read_file(ROOT / 'geometria/parroquias_capital_1864_1898/parroquias_1864_base.shp').to_crs(4326)
P64 = {r.parroquia: shapely.make_valid(r.geometry).buffer(0) for r in g.itertuples()}
CIUDAD = unary_union(list(P64.values())).buffer(0)
NOMBRE64 = {'Catedral Al Norte': 'Catedral al Norte', 'Catedral Al Sur': 'Catedral al Sud', 'San Miguel': 'San Miguel',
            'San Telmo': 'San Telmo', 'Barracas Al Norte': 'Barracas al Norte', 'Piedad': 'Piedad', 'Balvanera': 'Balvanera',
            'Monserrat': 'Monserrat', 'Socorro': 'Socorro', 'Pilar': 'Pilar', 'San Nicolas': 'San Nicolás', 'Concepcion': 'Concepción'}

KX = math.cos(math.radians(-34.6))
P29N = ['Catedral', 'Colegio', 'San Nicolás', 'Concepción', 'Monserrat', 'San Telmo', 'Socorro', 'Piedad']

# 1) Base: cada parroquia de 1864 entera a una de 1829 (genealogia_1864_1829.csv). Vale tal cual al norte de Paraguay y en el
#    sudeste (al sur de México y al este de Piedras), donde las fuentes de 1769 no dan otra cosa.
GENEA = leer(T29 / 'genealogia_1864_1829.csv')
BASE = {r['parroquia_1864']: r['parroquia_1829'] for r in GENEA}
assert set(P64) == set(BASE)

# 2) Límites de 1769 sobre los ejes actuales de las calles (OpenStreetMap, calles_osm.py). Briand: San Nicolás entre Paraguay,
#    Maipú-Chacabuco, Hipólito Yrigoyen y Uruguay; Piedad de Hipólito Yrigoyen a Paraguay y de Uruguay a las chacras; Monserrat
#    Hipólito Yrigoyen, Piedras, México y San José «y la proyección de estas dos al Sur y al Oeste»; Concepción San José, México,
#    Riachuelo y río. Catedral y Colegio: Rivadavia (estimación; la división de 1830 fue en «al Norte» y «al Sud»).
CALLES = {f['properties']['calle']: f['geometry']['coordinates'] for f in
          json.loads((T29 / 'calles_1769_osm.geojson').read_text(encoding='utf-8'))['features']}


def _prolongar(pts, lejos):
    # agrega un tramo recto en cada punta, con la dirección de los últimos ~5 puntos
    a, b = pts[0], pts[min(5, len(pts) - 1)]
    c, d = pts[-1], pts[max(-6, -len(pts))]
    def ext(p, q):
        dx, dy = p[0] - q[0], p[1] - q[1]
        n = math.hypot(dx * KX, dy) or 1
        return (p[0] + dx / n * lejos, p[1] + dy / n * lejos)
    return [ext(a, b)] + pts + [ext(c, d)]


def al_norte(calle):
    pts = _prolongar(sorted(map(tuple, CALLES[calle])), 0.3)
    return Polygon(pts + [(pts[-1][0], -34.2), (pts[0][0], -34.2)]).buffer(0)


def al_oeste(calle):
    pts = _prolongar(sorted(map(tuple, CALLES[calle]), key=lambda p: p[1]), 0.3)
    return Polygon(pts + [(-58.9, pts[-1][1]), (-58.9, pts[0][1])]).buffer(0)


NPAR, NYRI, NRIV, SMEX = al_norte('Paraguay'), al_norte('Hipólito Yrigoyen'), al_norte('Rivadavia'), CIUDAD.difference(al_norte('México'))
OURU, OMAI, OPIE, OSJ = al_oeste('Uruguay'), al_oeste('Maipú-Chacabuco'), al_oeste('Piedras'), al_oeste('San José')
SUR = CIUDAD.difference(NPAR)
ENTRE = SUR.intersection(NYRI)                      # de Hipólito Yrigoyen a Paraguay
ABAJO = SUR.difference(NYRI)                        # al sur de Hipólito Yrigoyen
CONC_Z = ABAJO.intersection(SMEX).difference(OSJ)   # al sur de México y al este de San José
ZONA = {
    'Piedad': ENTRE.intersection(OURU),
    'San Nicolás': ENTRE.intersection(OMAI).difference(OURU),
    'Catedral': ENTRE.difference(OMAI).intersection(NRIV),
    'Colegio': unary_union([ENTRE.difference(OMAI).difference(NRIV), ABAJO.difference(OPIE).difference(SMEX)]),
    'Monserrat': ABAJO.intersection(OPIE).difference(CONC_Z),
    'Concepción': CONC_Z.intersection(OPIE),
}
REGLA = unary_union(list(ZONA.values()))
partes = {p: [z] for p, z in ZONA.items()}
for p in P29N:
    partes.setdefault(p, [])
for k64, p in BASE.items():
    resto = P64[k64].difference(REGLA)              # norte de Paraguay y sudeste
    if resto.is_empty:
        continue
    norte = resto.intersection(NPAR)
    sudeste = resto.difference(NPAR)
    # al norte de Paraguay, lo que la base daba a San Nicolás o Piedad (que terminaban en Paraguay) va al Socorro
    partes['Socorro' if p in ('San Nicolás', 'Piedad') else p].append(norte)
    partes['Concepción' if p == 'Colegio' else p].append(sudeste)


def limpiar(partes):
    geo = {p: unary_union(v).buffer(1e-7).buffer(-1e-7) for p, v in partes.items()}
    # astillas que dejan los cortes contra el contorno de 1864: a la vecina con más borde en común
    for p in list(geo):
        piezas = sorted(getattr(geo[p], 'geoms', [geo[p]]), key=lambda q: -q.area)
        geo[p] = piezas[0]
        for q in piezas[1:]:
            vec = max((v for v in geo if v != p), key=lambda v: geo[v].buffer(1e-6).intersection(q).area)
            geo[vec] = unary_union([geo[vec], q]).buffer(1e-7).buffer(-1e-7)
    return geo


P29 = limpiar(partes)
for p, q in P29.items():
    assert q.geom_type == 'Polygon', (p, q.geom_type)
assert abs(sum(q.area for q in P29.values()) - CIUDAD.area) / CIUDAD.area < 1e-3

# de qué parroquias de 1864 sale cada una (por superficie)
origen = {}
for p in P29N:
    tot = P29[p].area
    origen[p] = [f'{NOMBRE64[k]} {100 * P29[p].intersection(q).area / tot:.0f} %'.replace('.', ',')
                 for k, q in sorted(P64.items(), key=lambda kv: -P29[p].intersection(kv[1]).area)
                 if P29[p].intersection(q).area / tot > 0.02]

# límites de 1864 que quedan dentro de una parroquia de 1829: se dibujan punteados
lim64 = unary_union([q.boundary for q in P64.values()])
lim29 = unary_union([q.boundary for q in P29.values()]).buffer(2e-5)
INTERIOR = lim64.difference(lim29).difference(CIUDAD.boundary.buffer(2e-5))

# Iglesias de 1829, confirmadas con la normalización de direcciones del GCBA (USIG) y el edificio en OpenStreetMap
# (iglesias_1829_confirmadas.csv). San Nicolás: el templo de Corrientes y Carlos Pellegrini, demolido en 1931.
IGLESIA = {r['parroquia_1829']: ((float(r['lon_usig']), float(r['lat_usig'])), f"{r['iglesia']}, {r['direccion_usig']}")
           for r in leer(T29 / 'iglesias_1829_confirmadas.csv')}
for p, ((x, y), _) in IGLESIA.items():
    assert P29[p].contains(shapely.Point(x, y)), f'la iglesia de {p} cae fuera de su parroquia'

# Cuatro distritos de 186_: uniones de parroquias de 1864
DISTRITOS = {
    '1': ['Catedral Al Norte', 'Catedral Al Sur', 'San Miguel'],
    '2': ['San Telmo', 'Barracas Al Norte'],
    '3': ['Piedad', 'Balvanera', 'Monserrat'],
    '4': ['Socorro', 'Pilar', 'San Nicolas'],
}
SIN_MESA = 'Concepcion'
assert sorted(sum(DISTRITOS.values(), []) + [SIN_MESA]) == sorted(P64)

# ------------------------------------------------------------------ datos
VOT = {r['parroquia']: r for r in leer(T29 / 'parroquias_1829.csv')}
TOT = VOT.pop('Total')
for k in ('unitarios', 'federales', 'total'):
    assert sum(int(r[k]) for r in VOT.values()) == int(TOT[k])
CAND = leer(T29 / 'candidatos_1829.csv')
ELEC6X = leer(T6X / 'distritos_186x.csv')

COL_U, COL_F = '#2f6db5', '#c8102e'
RAMPA_U = [(50, '#c9dcf1'), (60, '#9cc0e6'), (70, '#6a9fd6'), (80, '#3f7fc4'), (90, '#1f5a9e')]
COL_D = {'1': '#2a9d8f', '2': '#c9852b', '3': '#8e5ea2', '4': '#5b7083'}


def tono(pct):
    c = RAMPA_U[0][1]
    for lim, col in RAMPA_U:
        if pct >= lim:
            c = col
    return c


def fmt(x):
    return f'{round(x):,}'.replace(',', '.')


def pc(x):
    return f'{x:.1f}'.replace('.', ',') + ' %'


# ------------------------------------------------------------------ dibujo
W, H = 640, 700
bb = CIUDAD.bounds


def proyector(bbox, w, h, pad=0.03):
    x0, y0, x1, y1 = bbox
    sx, sy = (x1 - x0) * KX, (y1 - y0)
    s = min(w / (sx * (1 + 2 * pad)), h / (sy * (1 + 2 * pad)))
    ox, oy = (w - sx * s) / 2, (h - sy * s) / 2
    return lambda lon, lat: (ox + (lon - x0) * KX * s, oy + (y1 - lat) * s)


P = proyector(bb, W, H)


def path(geom):
    out = []
    for poly in getattr(geom, 'geoms', [geom]):
        if poly.geom_type != 'Polygon':
            continue
        for ring in [poly.exterior, *poly.interiors]:
            out.append('M' + 'L'.join('%.1f,%.1f' % P(*c) for c in ring.coords) + 'Z')
    return ''.join(out)


def linea(geom):
    ls = [l for l in getattr(geom, 'geoms', [geom]) if l.geom_type == 'LineString' and len(l.coords) > 1]
    return ''.join('M' + 'L'.join('%.1f,%.1f' % P(*c) for c in l.coords) for l in ls)


def rotulo(geom, txt, sub='', size=13, punto=None):
    c = punto or geom.representative_point()
    x, y = P(c.x, c.y) if not isinstance(c, tuple) else P(*c)
    s = f'<text class="lab" x="{x:.0f}" y="{y:.0f}" font-size="{size}">{html.escape(txt)}</text>'
    if sub:
        s += f'<text class="lab n" x="{x:.0f}" y="{y + size:.0f}" font-size="{size - 2}">{html.escape(sub)}</text>'
    return s


# posición de los rótulos en el casco, donde las parroquias son chicas
POS = {'Catedral': (-58.3700, -34.6020), 'Colegio': (-58.3655, -34.6125), 'San Telmo': (-58.3610, -34.6215),
       'San Nicolás': (-58.3825, -34.6008), 'Concepción': (-58.3830, -34.6200), 'Monserrat': (-58.4040, -34.6330),
       'Piedad': (-58.4060, -34.6020), 'Socorro': (-58.4000, -34.5780)}


def ficha29(p):
    r = VOT[p]
    u, f, t = int(r['unitarios']), int(r['federales']), int(r['total'])
    filas = (f'<tr><td><span class="sw" style="background:{COL_U}"></span> Lista de los llamados unitarios</td><td><b>{fmt(u)}</b></td><td>{pc(100 * u / t)}</td></tr>'
             f'<tr><td><span class="sw" style="background:{COL_F}"></span> Lista de los llamados federales</td><td><b>{fmt(f)}</b></td><td>{pc(100 * f / t)}</td></tr>'
             f'<tr class="h"><td>Votos por lista</td><td>{fmt(t)}</td><td></td></tr>')
    ig, fu = IGLESIA[p]
    nota = (f'<p class="nota">Límites de 1769 sobre las calles actuales y, donde no los hay, parroquias de 1864. Superficie tomada de '
            f'las parroquias de 1864: {html.escape("; ".join(origen[p]))}. Iglesia: {html.escape(fu)}.</p>')
    extra = '<p class="nota">En el diario, «Colegio»: la iglesia de San Ignacio.</p>' if p == 'Colegio' else ''
    return f'<b>{html.escape(p)}</b><table class="sn">{filas}</table>{extra}{nota}'


def ficha6x(k64):
    nom = NOMBRE64[k64]
    if k64 == SIN_MESA:
        return (f'<b>{nom}</b> · 2.º distrito<p>No formó mesa.</p>'
                '<p class="nota">El 2.º distrito eligió con San Telmo y Barracas al Norte.</p>')
    d = next(k for k, v in DISTRITOS.items() if k64 in v)
    filas = ''.join(f'<tr><td>{html.escape(e["candidato"])} <span class="nota">{e["cargo"]}</span></td><td><b>{fmt(int(e["votos"]))}</b></td></tr>'
                    for e in ELEC6X if e['distrito'] == d)
    parr = ', '.join(NOMBRE64[x] for x in DISTRITOS[d])
    return (f'<b>{nom}</b> · {d}.º distrito ({parr})<table class="sn">{filas}</table>'
            '<p class="nota">Votos de la lista triunfante del distrito entero; el diario no publicó las vencidas ni el detalle por parroquia.</p>')


DEFS = ('<defs><pattern id="sinm" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
        '<rect width="7" height="7" style="fill:var(--resto)"/><rect width="2.5" height="7" style="fill:var(--color-muted)"/></pattern></defs>')


def svg29():
    out = []
    for p in P29N:
        r = VOT[p]
        pct = 100 * int(r['unitarios']) / int(r['total'])
        out.append(f'<path class="u" data-s="{p}" fill="{tono(pct)}" d="{path(P29[p])}"/>')
    out.append(f'<path class="int" d="{linea(INTERIOR)}"/>')
    for p, ((x, y), _) in IGLESIA.items():
        cx, cy = P(x, y)
        out.append(f'<circle class="igl" cx="{cx:.1f}" cy="{cy:.1f}" r="3.2"/>')
    for p in P29N:
        r = VOT[p]
        pct = 100 * int(r['unitarios']) / int(r['total'])
        out.append(rotulo(P29[p], p, pc(pct), 13, POS.get(p)))
    return (f'<svg viewBox="0 0 {W} {H}" class="mapa" id="svg-29" role="img" '
            f'aria-label="Mapa de las ocho parroquias de la ciudad de Buenos Aires en 1829 por porcentaje de la lista unitaria">{"".join(out)}</svg>')


def svg6x():
    out = [DEFS]
    for d, ps in DISTRITOS.items():
        for k in ps:
            out.append(f'<path class="u" data-s="{k}" fill="{COL_D[d]}" d="{path(P64[k])}"/>')
    out.append(f'<path class="u" data-s="{SIN_MESA}" fill="url(#sinm)" d="{path(P64[SIN_MESA])}"/>')
    lim_d = unary_union([unary_union([P64[k] for k in ps]).boundary for ps in DISTRITOS.values()]).buffer(2e-5)
    int6 = unary_union([q.boundary for q in P64.values()]).difference(lim_d).difference(CIUDAD.boundary.buffer(2e-5))
    out.append(f'<path class="int" d="{linea(int6)}"/>')
    out.append(f'<path class="dist" d="{linea(unary_union([unary_union([P64[k] for k in ps]).boundary for ps in DISTRITOS.values()]))}"/>')
    pos = {'1': (-58.3630, -34.6030), '2': (-58.3900, -34.6450), '3': (-58.4080, -34.6150), '4': (-58.4000, -34.5800)}
    for d, ps in DISTRITOS.items():
        mx = max(int(e['votos']) for e in ELEC6X if e['distrito'] == d)
        out.append(rotulo(None, f'{d}.º distrito', f'hasta {mx} votos', 14, pos[d]))
    out.append(rotulo(None, 'Concepción', 'sin mesa', 11, (-58.3820, -34.6195)))
    return (f'<svg viewBox="0 0 {W} {H}" class="mapa" id="svg-6x" role="img" hidden '
            f'aria-label="Mapa de los cuatro distritos electorales de la ciudad de Buenos Aires hacia 1866">{"".join(out)}</svg>')


# ------------------------------------------------------------------ panel
def asientos(n, filas, r0=70, r1=170):
    radios = [r0 + (r1 - r0) * i / (filas - 1) for i in range(filas)]
    cuenta = [round(n * r / sum(radios)) for r in radios]
    cuenta[-1] += n - sum(cuenta)
    pts = []
    for r, c in zip(radios, cuenta):
        for j in range(c):
            pts.append((math.pi * (1 - j / (c - 1)) if c > 1 else math.pi / 2, r))
    pts.sort(key=lambda t: (-t[0], t[1]))
    return [(210 + r * math.cos(a), 190 - r * math.sin(a)) for a, r in pts]


def hemi29():
    electos = [c for c in CAND if c['lista'] == 'unitarios']
    electos.sort(key=lambda c: c['en_las_dos_listas'] != 'si')
    out = []
    for (x, y), c in zip(asientos(24, 3), electos):
        dos = c['en_las_dos_listas'] == 'si'
        t = html.escape(f'{c["candidato"]} · {fmt(int(c["votos"]))} votos' + (' · también en la lista federal' if dos else ''))
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="{COL_U}" class="{"dos" if dos else ""}" data-t="{t}"/>')
    return (f'<svg viewBox="0 0 420 205" class="hemi">{"".join(out)}'
            '<text x="210" y="178" text-anchor="middle" class="hn">24</text>'
            '<text x="210" y="198" text-anchor="middle" class="hs">por la ciudad</text></svg>')


def barras(filas, total):
    return ''.join(f'<div class="bar"><span class="sw" style="background:{c}"></span><span class="t">{html.escape(t)}</span>'
                   f'<span class="v"><b>{fmt(v)}</b> · {pc(100 * v / total)}</span>'
                   f'<div class="track"><i style="width:{100 * v / total:.1f}%;background:{c}"></i></div></div>' for t, v, c in filas)


def tabla_cand(lista):
    filas = ''.join(f'<tr><td>{html.escape(c["candidato"])}{" *" if c["en_las_dos_listas"] == "si" else ""}'
                    f'{" <span class=nota>(cifra dudosa)</span>" if c["lectura"] == "dudosa" and c["orden"] == "4" else ""}</td>'
                    f'<td>{fmt(int(c["votos"]))}</td></tr>' for c in CAND if c['lista'] == lista)
    return f'<table class="vp">{filas}</table>'


def tabla6x():
    out = []
    for d, ps in DISTRITOS.items():
        out.append(f'<tr class="h"><td colspan="2"><span class="sw" style="background:{COL_D[d]}"></span> '
                   f'<b>{d}.º distrito</b> · {", ".join(NOMBRE64[x] for x in ps)}{" (Concepción, sin mesa)" if d == "2" else ""}</td></tr>')
        for cargo in ('senador', 'diputado'):
            for e in ELEC6X:
                if e['distrito'] == d and e['cargo'] == cargo:
                    out.append(f'<tr><td>{html.escape(e["candidato"])} <span class="nota">{cargo}</span></td><td>{e["votos"]}</td></tr>')
    return f'<table class="vp">{"".join(out)}</table>'


u, f = int(TOT['unitarios']), int(TOT['federales'])
LEY29 = ''.join(f'<div class="key"><span class="sw" style="background:{c}"></span>{lim} % o más</div>' for lim, c in reversed(RAMPA_U))
PANEL29 = f'''<div id="pan-29">
 <h2>La ciudad</h2>
 <div class="met"><span>Votos por lista <b>{fmt(u + f)}</b></span><span>Parroquias <b>8</b></span><span>Bancas <b>24</b></span></div>
 {barras([('Lista de los llamados unitarios', u, COL_U), ('Lista de los llamados federales', f, COL_F)], u + f)}
 {hemi29()}
 <p class="nota">Los 24 más votados son los de la lista unitaria; el diario no dice si asumieron. Con borde rojo, los cuatro que iban también en la federal (Zavaleta, Lezica, Pinto e Insiarte), con 3.302 votos.</p>
 <h2>Parroquia</h2>
 <div id="ficha-29" class="ficha"><span class="nota">Pasá el cursor o tocá una parroquia.</span></div>
 <h2>Referencias</h2>
 <p class="nota">Votos de la lista unitaria sobre los de las dos listas.</p>
 {LEY29}
 <div class="key"><svg width="22" height="10" aria-hidden="true"><path class="int" d="M1,5L21,5"/></svg>Límites de las parroquias de 1864, como referencia</div>
 <div class="key"><svg width="22" height="10" aria-hidden="true"><circle class="igl" cx="11" cy="5" r="3.2"/></svg>Iglesia parroquial</div>
 <h2>Candidatos</h2>
 <details><summary>Lista unitaria (24)</summary>{tabla_cand('unitarios')}</details>
 <details><summary>Lista federal (20 más los cuatro compartidos)</summary>{tabla_cand('federales')}
  <p class="nota">Díaz Vélez, Gelly, Cernadas y Lozano sacan cerca de la mitad de los votos federales. El diario titula «Listas de federales», en plural.</p></details>
</div>'''

PANEL6X = f'''<div id="pan-6x" hidden>
 <h2>La ciudad</h2>
 <div class="met"><span>Distritos <b>4</b></span><span>Senadores <b>8</b></span><span>Diputados <b>15</b></span></div>
 <p class="nota">Solo las listas triunfantes: «No publicamos las listas vencidas con los votos correspondientes, porque no hemos podido conseguirlas». Sin votos por parroquia ni de los vencidos, el mapa muestra los distritos, no un resultado.</p>
 <h2>Parroquia</h2>
 <div id="ficha-6x" class="ficha"><span class="nota">Pasá el cursor o tocá una parroquia.</span></div>
 <h2>Electos</h2>
 {tabla6x()}
 <h2>Referencias</h2>
 <div class="key"><span class="sw" style="background:url(#)"></span></div>
</div>'''
PANEL6X = PANEL6X.replace('<div class="key"><span class="sw" style="background:url(#)"></span></div>',
                          '<div class="key"><span class="sw r6"></span>La Concepción no formó mesa</div>'
                          '<div class="key"><svg width="22" height="10" aria-hidden="true"><path class="dist" d="M1,5L21,5"/></svg>Límite de distrito</div>'
                          '<div class="key"><svg width="22" height="10" aria-hidden="true"><path class="int" d="M1,5L21,5"/></svg>Límite de parroquia</div>')

FICHAS = {'29': {p: ficha29(p) for p in P29N}, '6x': {k: ficha6x(k) for k in P64}}

TXT = {
    '29': dict(h='Representantes por la ciudad, <span class="y">1829</span>',
               sub='Escrutinio por parroquia publicado el 28 de julio de 1829. La lista de los llamados unitarios gana en las ocho; '
                   'la federal se acerca en Piedad y Monserrat. Parroquias de 1829 estimadas con los límites de 1769 sobre las calles actuales y, donde no los hay, las parroquias de 1864.'),
    '6x': dict(h='Senadores y diputados por cuatro distritos, <span class="y">186_</span>',
               sub='Listas triunfantes en los cuatro distritos electorales de la ciudad, sobre las doce parroquias de 1864. '
                   'Recorte sin fecha; Pedro Goyena (nacido en 1843) y Carlos Keen lo ubican en la segunda mitad de la década de 1860.'),
}

FUENTES = (
    '<p><b>1829</b>: «Resultado del escrutinio de representantes por la Ciudad» y votos por candidato, diario del 28 de julio de 1829 '
    '(Hemeroteca Digital de la Biblioteca Nacional Mariano Moreno, colección 001347775). Recortes aportados por Fede; leídos a ojo. '
    'Las ocho filas suman exactamente los totales impresos (2.775 y 527). Los cuatro primeros de la lista unitaria también iban en la '
    'federal (nota del diario) y suman 3.302. Hubo «algunos votos divergentes», sin cifra.</p>'
    '<p><b>Cuatro distritos</b>: «las listas que han resultado triunfantes en los cuatro distritos electorales», recorte sin fecha '
    'rotulado 1854 por quien lo aportó. No puede ser de 1854: Pedro Goyena nació en 1843 y Carlos Keen hacia 1840; en la columna '
    'vecina se transparenta «…re de 186_». Las doce parroquias de los distritos son las de 1864.</p>'
    '<p><b>Parroquias de 1864</b>: calco municipal adaptado al límite de 1869, trazo recortado a la base de Rodríguez y De Grande '
    '(CEUR-CONICET, CC BY 2.5 Argentina); ver <i>geometria/parroquias_capital_1864_1898</i>.</p>'
    '<p><b>Parroquias de 1829 (estimación)</b>: en 1829 había ocho parroquias. Las seis de 1769 (Catedral, San Nicolás, Socorro, '
    'abierta en 1783, Monserrat, Concepción y Piedad) y San Telmo (1806) conservan su parroquia de 1864; el «Colegio» es San Ignacio, '
    'que desde 1830 fue la parroquia Catedral al Sud. Las creadas después van a la que las contenía: San Miguel (1830, «en el barrio de '
    'San Nicolás», que en 1769 iba de Hipólito Yrigoyen a Paraguay entre Maipú-Chacabuco y Uruguay) a San Nicolás; Pilar (parroquia desde 1829, sin día; no figura en el escrutinio de julio; al norte de la Zanja de Matorras, '
    'calle Paraguay, que cerraba San Nicolás) al Socorro. Balvanera (1831-1834) y Barracas al Norte se cortan con la prolongación de '
    'los límites de 1769: Piedad «entre las calles Hipólito Irigoyen a Paraguay, y de Uruguay hasta la zona de chacras»; Monserrat '
    '«Hipólito Yrigoyen, Piedras, México y San José, y la proyección de estas dos al Sur y al Oeste»; Concepción entre San José, México, '
    'el Riachuelo y el río. Límites de 1769 y fechas según Pablo Briand, «Historia de los curatos de Buenos Aires» '
    '(apellidositalianos.com.ar, con Salvia, Torres Revello y Bruno). Las líneas de corte siguen el giro del damero desde los límites '
    'de 1864 (Piedad-Monserrat, aprox. Hipólito Yrigoyen; borde oeste de Concepción, aprox. San José). No se sabe qué parte de '
    'Barracas pasó a San Telmo en 1806: queda con Concepción.</p>'
    '<p><b>Iglesias</b>: HGIS de las Indias, <i>Places gazetteer of Spanish America, 1701-1808</i> (Stangl, Harvard Dataverse, '
    'doi:10.7910/DVN/FUSJD3), barrios parroquiales de Buenos Aires (1769-1808); San Ignacio, coordenada propia. El HGIS trae las '
    'iglesias como puntos, no los límites parroquiales. Control (CONTROL_1829.json): Colegio, San Nicolás, Concepción y San Telmo '
    'caen en su parroquia; Piedad, Socorro y Monserrat quedan a 36, 121 y 207 m del lado de la vecina (los límites del casco de '
    '1864 son aproximados, a una o dos cuadras), y la Catedral a 675 m, dentro de Catedral al Sud: al dividirse en 1830, la '
    'cabecera de Catedral al Norte pasó a la Merced, así que el límite de 1864 no sigue al de la Catedral de 1829. No se corrige la capa.</p>')

CSS27 = None
for node in ast.parse((ROOT / 'mapas/mapa1827/build_1827.py').read_text(encoding='utf-8')).body:
    if isinstance(node, ast.Assign) and getattr(node.targets[0], 'id', '') == 'CSS':
        CSS27 = node.value.value
assert CSS27
CSS = CSS27 + '''
main{grid-template-columns:minmax(0,1fr) 380px}
.mapa{max-height:86vh;max-width:720px;margin:0 auto}
.int{fill:none;stroke:var(--borde);stroke-width:.8;stroke-dasharray:3 2;opacity:.85;pointer-events:none}
.dist{fill:none;stroke:var(--color-ink);stroke-width:1.6;pointer-events:none}
.igl{fill:#fff;stroke:#1d1b18;stroke-width:1.2;pointer-events:none}
.key .int{stroke:var(--color-muted);opacity:1}
.hemi circle{stroke-width:2}.hemi circle.dos{stroke:#c8102e;stroke-width:3}
.ficha{border:1px solid var(--color-rule);border-radius:var(--radius);padding:var(--space-sm) var(--space-md);background:var(--color-paper-2)}
.ficha table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums;margin:var(--space-2xs) 0}
.ficha td{padding:3px 0;vertical-align:top}.ficha td+td{text-align:right;padding-left:var(--space-xs);white-space:nowrap}
.ficha .sw{display:inline-block;vertical-align:-2px}
.key .sw.r6{background:repeating-linear-gradient(45deg,var(--resto) 0 4px,#fff 4px 6px)}
aside details summary{cursor:pointer;margin:var(--space-2xs) 0}
table.vp .sw{display:inline-block;vertical-align:-2px}
@media (max-width:60rem){main{grid-template-columns:minmax(0,1fr)}}
'''

JS = '''(()=>{
const F=%s;const $=id=>document.getElementById(id);const tip=$("tip");let modo="29";
const TX=%s;
function poner(m){modo=m;document.querySelectorAll("[data-m]").forEach(b=>{const on=b.dataset.m===m;b.classList.toggle("on",on);b.setAttribute("aria-pressed",on)});
 ["29","6x"].forEach(k=>{$("svg-"+k).toggleAttribute("hidden",k!==m);$("pan-"+k).toggleAttribute("hidden",k!==m)});
 $("h1").innerHTML=TX[m].h;$("sub").textContent=TX[m].sub;history.replaceState(null,"",m==="6x"?"#distritos":"#1829")}
const ver=(e,html)=>{tip.style.display="block";tip.innerHTML='<div class="tipf">'+html+"</div>";
 const w=tip.offsetWidth,h=tip.offsetHeight;let x=e.clientX+14,y=e.clientY+14;if(x+w>innerWidth-8)x=e.clientX-w-14;if(y+h>innerHeight-8)y=Math.max(8,innerHeight-h-8);
 tip.style.left=Math.max(8,x)+"px";tip.style.top=y+"px"};
document.querySelectorAll("[data-m]").forEach(b=>b.onclick=()=>poner(b.dataset.m));
document.querySelectorAll(".u").forEach(p=>{const m=p.closest("svg").id.slice(4),h=F[m][p.dataset.s];
 p.onmouseenter=()=>{$("ficha-"+m).innerHTML=h};p.onmousemove=e=>ver(e,h);p.onmouseleave=()=>{tip.style.display="none"};
 p.onclick=()=>{document.querySelectorAll(".u.sel").forEach(x=>x.classList.remove("sel"));p.classList.add("sel");$("ficha-"+m).innerHTML=h;
  if(matchMedia("(max-width:60rem)").matches)$("ficha-"+m).scrollIntoView({behavior:"smooth",block:"nearest"})}});
document.querySelectorAll(".hemi circle").forEach(c=>{c.onmousemove=e=>{tip.style.display="block";tip.textContent=c.dataset.t;
 tip.style.left=Math.min(e.clientX+14,innerWidth-tip.offsetWidth-8)+"px";tip.style.top=(e.clientY+14)+"px"};c.onmouseleave=()=>tip.style.display="none"});
const oscuro=()=>{const r=document.documentElement;return r.dataset.theme?r.dataset.theme==="dark":matchMedia("(prefers-color-scheme: dark)").matches};
const rotTema=()=>{$("tema").textContent=oscuro()?"Modo claro":"Modo oscuro"};
$("tema").onclick=()=>{const r=document.documentElement;r.dataset.theme=oscuro()?"light":"dark";try{localStorage.setItem("tema",r.dataset.theme)}catch(_){};rotTema()};rotTema();
poner(location.hash==="#distritos"?"6x":"29");
})();''' % (json.dumps(FICHAS, ensure_ascii=False), json.dumps(TXT, ensure_ascii=False))

page = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ciudad de Buenos Aires 1829</title>
<meta name="description" content="La elección de representantes de la ciudad de Buenos Aires de 1829 por parroquia, y los cuatro distritos electorales de la década de 1860.">
<link href="https://fonts.googleapis.com/css2?family=Epilogue:wght@400;600;700&display=swap" rel="stylesheet">
<script>try{{const t=/[?&]tema=(claro|oscuro)/.exec(location.search);const v=t?(t[1]==='claro'?'light':'dark'):localStorage.getItem("tema");if(v)document.documentElement.dataset.theme=v;}}catch(e){{}}</script>
<style>{CSS}</style>
</head>
<body>
<header class="tope"><div class="fila">
 <a class="pill" href="https://azha2005.github.io/257arg/">Todos los atlas</a>
 <span class="marca">Ciudad de Buenos Aires</span>
 <span class="seg"><button class="pill on" data-m="29" aria-pressed="true">1829, por parroquia</button><button class="pill" data-m="6x" aria-pressed="false">186_, cuatro distritos</button></span>
 <button class="pill" id="tema" aria-label="Cambiar entre modo claro y oscuro">Modo oscuro</button>
</div></header>
<div class="cab">
 <h1 id="h1"></h1>
 <p class="sub" id="sub"></p>
</div>
<main>
 <div id="mapa">{svg29()}{svg6x()}</div>
 <aside>{PANEL29}{PANEL6X}</aside>
</main>
<footer class="pie"><details><summary>Fuentes y notas</summary>{FUENTES}</details></footer>
<div id="tip"></div>
<script>{JS}</script>
</body>
</html>'''

(HERE / 'atlas_1829.html').write_text(page, encoding='utf-8')

# control: superficie (km², UTM 21S) de cada parroquia de 1829 y de dónde sale
utm = gpd.GeoSeries(list(P29.values()), index=list(P29), crs=4326).to_crs(32721)
control = {
    '1829': {p: dict(unitarios=int(VOT[p]['unitarios']), federales=int(VOT[p]['federales']),
                     pct_unitarios=round(100 * int(VOT[p]['unitarios']) / int(VOT[p]['total']), 2),
                     km2=round(utm[p].area / 1e6, 2), parroquias_1864=origen[p]) for p in P29N},
    'total_1829': dict(unitarios=u, federales=f),
    'distritos_186x': {d: dict(parroquias=[NOMBRE64[x] for x in ps], electos=sum(e['distrito'] == d for e in ELEC6X)) for d, ps in DISTRITOS.items()},
    'sin_mesa': NOMBRE64[SIN_MESA],
}
# ¿cae cada iglesia en su parroquia? Los límites del casco de la capa de 1864 son aproximados (ver su LEEME): no se corrigen
# acá; se anota en qué parroquia cae y a cuántos metros queda de la suya.
_ig = gpd.GeoSeries([shapely.Point(*v[0]) for v in IGLESIA.values()], index=list(IGLESIA), crs=4326).to_crs(32721)
control['iglesias'] = {p: dict(fuente=IGLESIA[p][1], cae_en=next((q for q in P29N if utm[q].contains(_ig[p])), None),
                               metros_a_su_parroquia=round(utm[p].distance(_ig[p]))) for p in P29N}
_mal = {p: v for p, v in control['iglesias'].items() if v['cae_en'] != p}
print('iglesias fuera de su parroquia:', json.dumps(_mal, ensure_ascii=False))
(HERE / 'CONTROL_1829.json').write_text(json.dumps(control, ensure_ascii=False, indent=1), encoding='utf-8')
gpd.GeoDataFrame({'parroquia': list(P29), 'reserva': 'estimación desde las parroquias de 1864'},
                 geometry=list(P29.values()), crs=4326).to_file(HERE / 'parroquias_1829_estimadas.geojson', driver='GeoJSON')
print(json.dumps(control['1829'], ensure_ascii=False))
