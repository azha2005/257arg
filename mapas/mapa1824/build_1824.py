"""Buenos Aires, diputados al Congreso Nacional del 28 de marzo de 1824: lista preponderante en cada mesa (El Argos N° 21 y 22) y
escrutinio general del 10 de mayo (El Argos N° 34). El diario no da cifras por mesa: el mapa es cualitativo. Pedido del usuario
(26-nov-2026); rehecho el mismo día con la frontera de 1822 y el aspecto del póster de 1827 (pedido del usuario).

Cada mesa de campaña es un territorio: los partidos de 1869 con su nombre, más los que se crearon después dentro de la frontera
(al sur del Salado a Monsalvo, como en 1827; los demás a la mesa con la que comparten más borde). Todo recortado a la frontera
de 1822 del mapa escolar georreferenciado (comun/geo1869.frontera_bsas). Asignación en asignacion_1869_1824.csv.

    "C:/Users/JC/Desktop/Escritorio 26/mosaic_python-main/.venv/Scripts/python.exe" mapas/mapa1824/build_1824.py
"""
import csv
import json
import sys
from pathlib import Path

from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / 'comun'))
import geo1869 as geo
import poster_historico as ph

CSV = ROOT / 'transcripciones/1809_1870_relevamiento/02_1821_1828_ba/elecciones_ba_1824_1825_argos_nacional.csv'
FILAS = [r for r in geo.leer_csv(CSV) if r['fecha'] == '1824-03-28']
MESAS = [r for r in FILAS if 'preponderancia' in r['eleccion']]
ESC = [r for r in FILAS if 'escrutinio general' in r['eleccion']]
L1, L2 = 'L1', 'L2'
CAND = {L1: dict(n='Primera lista', sub='Agüero, Paso, Gómez y otros', base='#1c4f8f', logo=''),
        L2: dict(n='Segunda lista', sub='Antiministerial: Moreno, Dorrego…', base='#c0392b', logo='')}
ANULADAS = {'Pilar', 'Capilla del Señor', 'Fortín de Areco'}   # actas anuladas por la mesa escrutadora (El Argos N° 34)


def lista(t):
    return L2 if t.lower().startswith('segunda') or t == 'Lista antiministerial' else L1 if 'oposición' in t or t.startswith('Primera') else None


# ------------------------------------------------------------------ geometría
ba, ciu = geo.buenos_aires()
TERR, PROV = geo.frontera_bsas('1822')
par = geo.parroquias_1829()
D = {}            # mesa -> datos
ASIG = {}         # partido de 1869 -> (mesa, criterio)
for r in MESAS:
    nom = r['unidad_territorial']
    D[nom] = dict(tipo=r['tipo_unidad'], lista=lista(r['lista_o_candidato']), lit=r['lista_o_candidato'], obs=r['observaciones'])
    if r['tipo_unidad'] == 'parroquia':
        assert nom in par, nom
        continue
    shp, crit = geo.partido_1869(nom, ba)
    assert shp, nom
    ASIG[shp] = (nom, f'mesa de 1824 ({crit})')
assert all(a in D for a in ANULADAS)
# al sur del Salado, a Monsalvo (genealogía de 1827: Cacopardo y Da Orden 2008); Rivadavia, a Magdalena
for r in geo.leer_csv(ROOT / 'transcripciones/1827/genealogia_1869_1827.csv'):
    if r['partido_1827'] in D and r['partido_1869'] not in ASIG:
        ASIG[r['partido_1869']] = (r['partido_1827'], f"genealogía de 1827: {r['criterio']}")
dentro = {p: g.intersection(TERR).buffer(0) for p, g in ba.items()}
dentro = {p: g for p, g in dentro.items() if g.area > 1e-4}
SIN_MESA = {'Martin Garcia'}         # dentro de la frontera, sin mesa (como en 1827)
# sección del decreto de 1827 de cada partido de 1869: la vecindad busca primero una mesa de la misma sección (Matanza, Merlo y
# Moreno con Morón, Conchas y San Fernando; Belgrano con San Isidro; Barracas al Sud y La Paz con Quilmes, Magdalena y Ensenada)
SEC27 = {}
for r in geo.leer_csv(ROOT / 'transcripciones/1827/bancas_1827.csv'):
    for q in r['partidos_1869_en_el_mapa'].split(';'):
        q = q.strip()
        if q in ba:
            SEC27[q] = r['seccion']
for r in geo.leer_csv(ROOT / 'transcripciones/1827/genealogia_1869_1827.csv'):
    SEC27.setdefault(r['partido_1869'], r['seccion'])
for p, u in geo.vecindad({p: m for p, (m, _c) in ASIG.items() if p in dentro}, dentro, excluir=SIN_MESA, grupos=SEC27).items():
    ASIG[p] = (u, f'vecindad: la mesa de la sección {SEC27.get(p, "?")} de 1827 con la que comparte más borde (estimación)')
falta = set(dentro) - set(ASIG) - SIN_MESA
assert not falta, falta

caras = {}
for mesa, d in D.items():
    if d['tipo'] == 'parroquia':
        caras[('p', mesa)] = par[mesa].intersection(ciu).buffer(0)
    else:
        caras[('m', mesa)] = unary_union([dentro[p] for p, (m, _c) in ASIG.items() if m == mesa and p in dentro]).buffer(0.0004).buffer(-0.0004)
resto_ciudad = ciu.difference(unary_union([g for k, g in caras.items() if k[0] == 'p'])).buffer(0)
caras[('x', 'Martín García')] = unary_union([dentro[p] for p in SIN_MESA if p in dentro]).buffer(0)
caras[('x', 'fuera')] = PROV.difference(TERR).difference(ba['Patagones']).buffer(0)
caras, CONT = geo.tapar_rendijas(caras, limpiar=[('x', 'fuera')])
caras = geo.suavizar(caras, CONT)
CONT = unary_union(list(caras.values())).buffer(0)
TERR_S = unary_union([g for k, g in caras.items() if k != ('x', 'fuera')]).buffer(0.003).buffer(-0.003)
li = TERR_S.boundary.intersection(caras[('x', 'fuera')].buffer(0.002))   # solo el borde del territorio que da a «fuera»
LINEA = unary_union([g for g in getattr(li, 'geoms', [li]) if g.geom_type in ('LineString', 'MultiLineString') and g.length > 0.01])

# ------------------------------------------------------------------ unidades y colores
pat = ph.Patrones()
ANUL = {c: pat.rayado(f'h_anul_{c}', CAND[c]['base'], 'rgba(255,255,255,.8)', 6, 1.6) for c in CAND}
FUERA, MG = '#ececec', '#c9c9c9'
U, units = [], []
for (t, n), g in caras.items():
    if t == 'x':
        U.append(dict(n='Fuera de la frontera de 1822' if n == 'fuera' else n, k='sin mesa', p='Sin mesa', geom=g))
        units.append(dict(fill=FUERA, note='Parte de la provincia de 1869 que en 1824 quedaba fuera de la frontera (línea de 1822 del mapa escolar, aproximada). Sin elección.')
                     if n == 'fuera' else dict(fill=MG, note='Dentro de la frontera, sin mesa en El Argos.'))
        continue
    d = D[n]
    partidos = sorted(geo.bonito(p) for p, (m, _c) in ASIG.items() if m == n and p in dentro)
    U.append(dict(n=n, k='parroquia' if t == 'p' else 'mesa de campaña', p='Ciudad' if t == 'p' else 'Campaña', geom=g))
    sec = [] if t == 'p' else [dict(title='Partidos de 1869 en esta mesa', rows=[[p, ASIG[[k for k in ASIG if geo.bonito(k) == p][0]][1].split(':')[0]] for p in partidos])]
    if d['lista'] is None:
        units.append(dict(fill=ph.BEIGE, sections=sec, note=f"{d['obs']}. El Argos no supo el resultado de esta mesa."))
        continue
    nota = f"El Argos: «{d['lit']}». {d['obs']}."
    fill = CAND[d['lista']]['base']
    if n in ANULADAS:
        fill = ANUL[d['lista']]
        nota += ' La mesa escrutadora anuló esta acta (El Argos N° 34).'
    units.append(dict(w=d['lista'], fill=fill, qtxt='lista preponderante (sin cifras)', note=nota, sections=sec))

# ------------------------------------------------------------------ resultados
cuenta = {c: sum(1 for u in units if u.get('w') == c) for c in CAND}
esc = sorted([(r['lista_o_candidato'].replace('D. ', ''), int(r['votos_num'])) for r in ESC], key=lambda x: -x[1])
max1 = max(v for n, v in esc if '(Lista 1)' in n)
max2 = max(v for n, v in esc if '(Lista 2)' in n)
assert (max1, max2) == (2247, 2031)
top1 = [n for n, v in esc if v == max1][0].split(' (')[0].split()[-1]
top2 = [n for n, v in esc if v == max2][0].split(' (')[0].split()[-1]
electos = esc[:9]
assert all('(Lista 1)' in n for n, _v in electos)
NAT = ph.national([(L1, max1), (L2, max2)], metrics=[['Mesas de la primera', str(cuenta[L1])], ['Mesas de la segunda', str(cuenta[L2])],
                                                      ['Diputados electos', '9 de la primera']])
ESC_SEC = [dict(title='Escrutinio general, 10 de mayo (voto por nueve nombres)',
                rows=[[n.replace(' (Lista 1)', ' · 1.ª').replace(' (Lista 2)', ' · 2.ª') + (' · electo' if (n, v) in electos else ''), ph.fmt(v)] for n, v in esc])]
PROV = {p: dict(w=L1, q=NAT['cands'][0]['pct'], lines=[[L1, max1, None], [L2, max2, None]], metrics=NAT['metrics'], sections=ESC_SEC,
                note='Escrutinio general del 10 de mayo (El Argos N° 34): votos del candidato más votado de cada lista.')
        for p in ('Ciudad', 'Campaña', 'Sin mesa')}
# hemiciclo: las 37 mesas
COLH = {'L1': CAND[L1]['base'], 'A1': ANUL[L1], 'L2': CAND[L2]['base'], 'SD': ph.BEIGE}
ROTH = {'L1': 'Primera lista', 'A1': 'Primera, acta anulada', 'L2': 'Segunda lista', 'SD': 'Sin noticia'}
filas_h = [('A1' if n in ANULADAS else d['lista'] or 'SD', n) for n, d in D.items()]
filas_h = [('SD' if c is None else c, n) for c, n in filas_h]
HEMI = ph.hemiciclo(f'Las {len(D)} mesas del 28 de marzo', filas_h, ['L1', 'A1', 'L2', 'SD'], COLH, ROTH)

NOTA = ('Diputados de Buenos Aires al Congreso Nacional, 28 de marzo de 1824. El Argos N° 21 y 22 dicen qué lista «preponderó» en cada '
        'mesa, sin cifras: el mapa es cualitativo. El escrutinio general (N° 34, 10 de mayo) da los votos de los 18 candidatos: los nueve '
        'electos son de la primera lista. La mesa anuló las actas de Pilar, Capilla del Señor y Fortín de Areco (rayadas). Beige: mesas de '
        'las que el diario no supo el resultado. La torta y las barras usan el candidato más votado de cada lista (2.247 y 2.031). Frontera: '
        'línea de 1822 del mapa escolar de avance de la frontera, georreferenciado (la vigente en 1824; aproximada), con la jurisdicción de '
        '1788 del HGIS de las Indias en el noreste. Cada mesa de campaña lleva sus partidos de 1869 con el mismo nombre de época '
        '(comun/alias_partidos_bsas.csv); los creados después, al sur del Salado a Monsalvo (Cacopardo y Da Orden 2008, como en 1827) y los '
        'demás a la mesa con la que comparten más borde (estimación; asignacion_1869_1824.csv). Parroquias de 1829 estimadas (mapas/mapa1829).')
MODES = [dict(id='gan', tile='CONG.', subtitle='28 mar. · por mesa · El Argos', note=NOTA, units=units, national=NAT, prov=PROV, hemi=HEMI,
              legend=dict(keys=[[ANUL[L1], 'Acta anulada por la mesa escrutadora'], [ph.BEIGE, 'Sin noticia del resultado'],
                                [FUERA, 'Fuera de la frontera de 1822 (provincia de 1869)'], [MG, 'Dentro de la frontera, sin mesa (Martín García)']],
                          noramp=True),
              pie1='Más votado de cada lista', pie2='escrutinio general, 10 de mayo',
              piefoot=[[CAND[L1]['base'], f'{top1} (1.ª lista)', ph.fmt(max1)], [CAND[L2]['base'], f'{top2} (2.ª lista)', ph.fmt(max2)]])]

# rótulos: mesas grandes en el mapa; las chicas del contorno de la ciudad en «alrededores»; las parroquias en su recuadro
CERCA = geo.shapely.box(-58.72, -34.75, -58.3, -34.38)
ETQ = []
for u in U:
    c = u['geom'].representative_point()
    if u['k'] == 'mesa de campaña' and u['geom'].area > 0.06:
        ETQ.append((u['n'], c.x, c.y, 19, 'sl'))
    elif u['k'] == 'mesa de campaña' and CERCA.contains(c):
        ETQ.append((u['n'], c.x, c.y, 16, 'slc', 0))
    elif u['k'] == 'parroquia':
        ETQ.append((u['n'], c.x, c.y, 15, 'slc slp', 1))
CIU_B = unary_union([u['geom'] for u in U if u['k'] == 'parroquia']).bounds
REC = [dict(label='Alrededores de la ciudad', bbox=(-58.70, -34.75, -58.30, -34.40), f=[1395, 128, 500, 430], so=2.2, pad=0.0,
            show=['d', 'out', 'slc']),
       dict(label='Ciudad: parroquias de 1829', bbox=CIU_B, f=[600, 1190, 470, 440], so=2.2, pad=0.04, mk=False,
            show=['d', 'out', 'slp'])]
res = ph.construir(HERE, 'atlas_1824', titulo_pagina='Buenos Aires, Congreso Nacional de 1824', title='Diputados al Congreso por Buenos Aires de',
                   year='1824', unidades=U, modos=MODES, cand=CAND, encuadre=TERR_S, contorno=CONT, etiquetas=ETQ, recuadros=REC, patrones=pat,
                   lineas=[('front', LINEA, 'stroke:#3a3a3a;stroke-width:2.2px;stroke-dasharray:9 6;fill:none')],
                   buscar='Buscar mesa…', todas='Toda la provincia', simpl=0.25)
with open(HERE / 'asignacion_1869_1824.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['partido_1869', 'mesa_1824', 'criterio', 'parte_dentro_de_la_frontera_1822'])
    for p in sorted(ba):
        m, c = ASIG.get(p, ('', 'sin mesa' if p in SIN_MESA else 'fuera de la frontera de 1822'))
        w.writerow([p, m, c, round(dentro[p].area / ba[p].area, 2) if p in dentro else 0])
control = dict(fuente=str(CSV.relative_to(ROOT)), mesas=len(MESAS), por_lista=cuenta, sin_dato=[n for n, d in D.items() if d['lista'] is None],
               anuladas=sorted(ANULADAS), maximos=dict(L1=max1, L2=max2), electos=[n for n, _v in electos],
               ciudad_sin_parroquia_km2=round(resto_ciudad.area * 111 * 92, 2), poster=dict(res, estados=None))
(HERE / 'CONTROL_1824.json').write_text(json.dumps(control, ensure_ascii=False, indent=1), encoding='utf-8')
print(json.dumps(control, ensure_ascii=False)[:900])
