"""Buenos Aires 1866: dos pósters (pedido del usuario, 26-nov-2026).

- atlas_1866_marzo.html: senadores y diputados provinciales del 25 de marzo de 1866 en la ciudad, por parroquia. La Nación Argentina
  solo publica el exceso de votos de la lista ganadora en cada parroquia (Club disidente o Club Libertad), no los votos de cada una.
- atlas_1866_julio.html: Convención Constituyente del 22 de julio de 1866, Club Libertad contra disidentes, en las parroquias y los
  partidos que publicó La Nación Argentina (25 y 26 de julio).

    "C:/Users/JC/Desktop/Escritorio 26/mosaic_python-main/.venv/Scripts/python.exe" mapas/mapa1866/build_1866.py
"""
import json
import sys
from pathlib import Path

from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / 'comun'))
import geo1869 as geo
import poster_historico as ph

REL = ROOT / 'transcripciones/1809_1870_relevamiento/06_1862_1870'
MAR = geo.leer_csv(REL / 'diputados_1866_provinciales_lna.csv')
JUL = geo.leer_csv(REL / 'elecciones_1864_1866_lna.csv')
DIS, LIB = 'DIS', 'LIB'
CAND = {DIS: dict(n='Club disidente', sub='Lista triunfante en la ciudad', base='#b03a2e', logo=''),
        LIB: dict(n='Club Libertad', sub='Lista del Club Libertad', base='#1f5f9e', logo='')}
par = geo.parroquias('1864')
PNOM = {geo.norm(k): k for k in par}
CONTROL = {}

# ============================================================================ marzo: ciudad, exceso de votos
EX = {}
IMP = {}
for r in MAR:
    if r['eleccion'] != 'Provinciales Buenos Aires 1866 (Senadores y Diputados)':
        continue
    c = DIS if 'disidente' in r['lista_o_candidato'] else LIB if r['lista_o_candidato'] == 'Club Libertad' else None
    if r['tipo_unidad'] == 'parroquia':
        k = PNOM[geo.norm(r['unidad_territorial'].replace('Sud', 'Sur'))]
        EX[k] = (c, int(r['votos_num']))
    elif r['tipo_cifra'] == 'total_impreso':
        IMP[c] = int(r['votos_num'])
assert IMP == {DIS: 706, LIB: 592}
assert sum(v for c, v in EX.values() if c == DIS) == 704 and sum(v for c, v in EX.values() if c == LIB) == 592
CAMP = [(r['unidad_territorial'], r['lista_o_candidato'], int(r['votos_num']), r['observaciones']) for r in MAR
        if r['eleccion'] == 'Provinciales Buenos Aires 1866 (Campana)']

BINS_EX = [20, 50, 100, 150, 200, 300]
ORDEN = sorted(par, key=geo.bonito)
U = [dict(n=geo.bonito(k), k='parroquia', p='Ciudad de Buenos Aires', geom=par[k]) for k in ORDEN]
units = []
for k in ORDEN:
    if k not in EX:
        units.append(dict(fill=ph.BEIGE, note='La Nación Argentina no publica esta parroquia en el cuadro de excesos. Sin dato.'))
        continue
    c, v = EX[k]
    units.append(dict(w=c, q=v, qtxt=f'{v} votos de diferencia', metrics=[['Exceso del ganador', ph.fmt(v)]],
                      note='El diario publica solo el exceso de votos de la lista ganadora sobre la otra, no los votos de cada una.'))
NAT = ph.national([(DIS, 7), (LIB, 3)], metrics=[['Parroquias disidentes', '7'], ['Parroquias Libertad', '3'], ['Exceso neto', '114 disidente']])
PROV = {'Ciudad de Buenos Aires': dict(w=DIS, q=NAT['cands'][0]['pct'], qtxt='7 de 10 parroquias', lines=[[DIS, 706, None], [LIB, 592, None]],
                                       metrics=NAT['metrics'], note='Sumas impresas de los excesos: 706 (las filas suman 704) y 592; exceso neto 114 a favor del club disidente.')}
SIDE = dict(title='Campaña, 25 de marzo', sub='lo que publica el diario',
            rows=[['#8f8f8f', f'{u.split(" (")[0]} · {n}', ph.fmt(v), None] for u, n, v, _o in CAMP])
NOTA = ('Senadores y diputados provinciales de Buenos Aires, 25 de marzo de 1866, ciudad. La Nación Argentina (27 de marzo) publica por '
        'parroquia el exceso de votos de la lista ganadora: Club disidente en siete, Club Libertad en tres (San Nicolás, Concepción y '
        'Monserrat). No da los votos de cada lista: el tono es el tamaño del exceso. Sumas impresas 706 (las filas dan 704) y 592. '
        'Barracas al Norte y San Miguel no figuran: beige. Las cifras por candidato que el diario publica para la ciudad (12 a 70) '
        'son de un recuento parcial y no se usan. Geometría: parroquias de 1864 (reconstrucción aproximada del proyecto).')
MODES = [dict(id='gan', tile='MARZO', subtitle='La Nación Arg. · 27 mar.', note=NOTA, units=units, national=NAT, prov=PROV,
              legend=dict(keys=[[ph.BEIGE, 'Sin dato en el cuadro']]), pie1='Parroquias ganadas', pie2='Excesos impresos: 706 y 592', side=SIDE,
              piefoot=[[CAND[DIS]['base'], 'Disidentes, suma de excesos', '706'], [CAND[LIB]['base'], 'Libertad, suma de excesos', '592']])]
ETQ = [(geo.bonito(k).replace(' al ', '\nal '), par[k].representative_point().x, par[k].representative_point().y, 21, 'sl') for k in ORDEN]
r1 = ph.construir(HERE, 'atlas_1866_marzo', titulo_pagina='Ciudad de Buenos Aires, provinciales de 1866', title='Provinciales en la Ciudad de Buenos Aires de',
                  year='1866', unidades=U, modos=MODES, cand=CAND, etiquetas=ETQ, bins=BINS_EX,
                  bin_labels=['-20', '20', '50', '100', '150', '200', '+300'], labels=dict(results='Parroquias ganadas · tono: exceso de votos'),
                  buscar='Buscar parroquia…', todas='Toda la ciudad')
CONTROL['marzo'] = dict(excesos={geo.bonito(k): [c, v] for k, (c, v) in EX.items()}, impresos=IMP, sin_dato=[geo.bonito(k) for k in ORDEN if k not in EX], poster=r1)

# ============================================================================ julio: Convención Constituyente
ba, _ = geo.buenos_aires()
NUM, CUAL = {}, {}
for r in JUL:
    t, nom = r['tipo_unidad'], r['unidad_territorial']
    if t == 'parroquia':
        k = ('p', PNOM[geo.norm(nom.replace(' de Bari', '').replace('Sud', 'Sur'))])
    elif t == 'partido':
        shp, crit = geo.partido_1869(nom, ba)
        assert shp, nom
        k = ('d', shp)
    else:
        continue
    if r['tipo_cifra'] == 'votos_lista':
        c = LIB if r['lista_o_candidato'] == 'Club Libertad' else DIS
        NUM.setdefault(k, {})[c] = r['votos_literal'] if not r['votos_num'] else int(r['votos_num'])
    else:
        CUAL.setdefault(k, []).append((r['lista_o_candidato'], r['votos_literal'], r['tipo_cifra'], r['observaciones']))
TOT = {LIB: 1869, DIS: 231}
num_ok = {k: v for k, v in NUM.items() if all(isinstance(x, int) for x in v.values())}
assert sum(v[LIB] for v in num_ok.values()) == 1860 and sum(v[DIS] for v in num_ok.values()) == 204

asig = {p: geo.bonito(p) for p in ba}
U2, CONT = geo.ba_unidades(asig, ciudad='parroquias')
pat = ph.Patrones()
EMP = pat.rayado('h_emp', ph.shade(CAND[LIB]['base'], 2), ph.shade(CAND[DIS]['base'], 2), 6)
MISTA = pat.rayado('h_mista', '#bdbdbd', ph.shade(CAND[LIB]['base'], 1), 6, 2)
NOEL = pat.rayado('h_noel', ph.GRIS2, '#ffffff', 6, 1.4)
BINS = [55, 60, 70, 80, 90, 100]
units2 = []
for u in U2:
    k = ('p', u['clave']) if u['k'] == 'parroquia' else ('d', u['partidos'][0])
    cual = CUAL.get(k, [])
    secs = [dict(title='Lo que dice el diario (26 de julio)', rows=[[l[:70] + ('…' if len(l) > 70 else ''), v] for l, v, _t, _o in cual])] if cual else []
    if k in NUM:
        v = NUM[k]
        if k not in num_ok:
            units2.append(dict(fill=MISTA, sections=secs, metrics=[['Club Libertad', str(v[LIB])], ['Disidentes', str(v[DIS])]],
                               note='El cuadro imprime puntos suspensivos y «mista.»: lista mixta, sin cifras. El 26 de julio el diario dice que triunfó una lista con nombres de las dos.'))
            continue
        T = v[LIB] + v[DIS]
        ln = ph.lineas(v)
        if v[LIB] == v[DIS]:
            units2.append(dict(fill=EMP, lines=ln, metrics=[['Votos', ph.fmt(T)]], sections=secs, note='Empate en el cuadro.'))
            continue
        w = max(v, key=v.get)
        units2.append(dict(w=w, q=round(100 * v[w] / T, 2), lines=ln, metrics=[['Votos', ph.fmt(T)]], sections=secs,
                           note='La Nación Argentina, 25 de julio de 1866.' + (' En la ciudad solo votaron dos parroquias.' if u['k'] == 'parroquia' else '')))
    elif any(t == 'nota_no_eleccion' for _l, _v, t, _o in cual):
        units2.append(dict(fill=NOEL, sections=secs, note='No hubo elección: ' + '; '.join(o.split('; ', 1)[-1] for *_x, o in cual) + '.'))
    else:
        units2.append(dict(fill=ph.BEIGE, note='El diario no informa este ' + ('parroquia' if u['k'] == 'parroquia' else 'partido') + '. Sin dato.'))
NAT2 = ph.national([(LIB, TOT[LIB]), (DIS, TOT[DIS])], metrics=[['Unidades con cifras', str(len(num_ok))], ['Sin elección', '10']])
PROV2 = {p: dict(w=LIB, q=NAT2['cands'][0]['pct'], lines=[[LIB, 1869, NAT2['cands'][0]['pct']], [DIS, 231, NAT2['cands'][1]['pct']]],
                 metrics=NAT2['metrics'], note='Total parcial impreso (ciudad y campaña): 1.869 y 231; las filas suman 1.860 y 204.')
         for p in ('Ciudad', 'Campaña', 'Sin correspondencia')}
LISTAS = [r for r in JUL if r['tipo_cifra'] == 'nota_resultado']
SIDE2 = dict(title='Listas que menciona el diario', sub='26 de julio', rows=[
    [CAND[LIB]['base'], 'Lista de Quilmes (Tejedor, Obligado…)', f"{sum('Quilmes' in r['lista_o_candidato'] for r in LISTAS)} partidos", None],
    [CAND[DIS]['base'], 'Lista de las Conchas (Saavedra, Vélez…)', f"{sum('Saavedra' in r['lista_o_candidato'] for r in LISTAS)} partidos", None],
    ['#8f8f8f', 'Lista de la ciudad (Tejedor, Obligado…)', '2 parroquias', None],
    ['#bdbdbd', 'Lista de Belgrano (mixta)', '1 partido', None]])
NOTA2 = ('Convención Constituyente de Buenos Aires, 22 de julio de 1866. La Nación Argentina, 25 de julio (cuadro por parroquia y partido: '
         'Club Libertad contra disidentes; total parcial impreso 1.869 a 231, las filas suman 1.860 a 204) y 26 de julio (dónde no hubo '
         'elección y qué lista ganó). En la ciudad votaron solo San Nicolás y Concepción; en ocho parroquias no se formó la mesa. Donde '
         'hay cifras, la lista «de Quilmes» gana donde gana el Club Libertad y la «de las Conchas» donde ganan los disidentes. Belgrano: '
         'lista mixta, sin cifras. Sin dato: beige. Geometría: partidos del censo de 1869 y parroquias de 1864 (Rodríguez y De Grande, '
         'CEUR-CONICET; reconstrucción del proyecto); Lomas de Zamora es La Paz en 1869.')
MODES2 = [dict(id='gan', tile='JULIO', subtitle='La Nación Arg. · 25-26 jul.', note=NOTA2, units=units2, national=NAT2, prov=PROV2,
               legend=dict(keys=[[EMP, 'Empate (San Nicolás, 17 a 17)'], [MISTA, 'Lista mixta, sin cifras (Belgrano)'],
                                 [NOEL, 'No hubo elección'], [ph.BEIGE, 'Sin dato en el diario']]),
               pie1='Votos por lista', pie2='Total parcial impreso', side=SIDE2)]
con_dato = unary_union([g for g, u in zip([u['geom'] for u in U2], units2) if u.get('w') or u.get('fill') in (EMP, MISTA, NOEL)])
ETQ2 = []
for u, r in zip(U2, units2):
    if u['k'] != 'parroquia' and (r.get('w') or r.get('fill') in (EMP, MISTA, NOEL)) and u['geom'].area > 0.03:
        c = u['geom'].representative_point()
        ETQ2.append((u['n'], c.x, c.y, 15, 'sl'))
for u in U2:
    if u['k'] == 'parroquia':
        c = u['geom'].representative_point()
        ETQ2.append((u['n'].replace(' al ', '\nal '), c.x, c.y, 15, 'slc'))
REC = [dict(label='Ciudad: parroquias', bbox=unary_union(list(par.values())).bounds, f=[1440, 128, 460, 520], so=2.2, pad=0.03)]
r2 = ph.construir(HERE, 'atlas_1866_julio', titulo_pagina='Buenos Aires, Convención Constituyente de 1866', title='Convención Constituyente de Buenos Aires de',
                  year='1866', unidades=U2, modos=MODES2, cand=CAND, encuadre=con_dato.buffer(0.05), contorno=CONT, etiquetas=ETQ2,
                  recuadros=REC, patrones=pat, bins=BINS, bin_labels=['50%', '55%', '60%', '70%', '80%', '90%', '100%'],
                  labels=dict(results='Resultados · tono: % de la mesa'), buscar='Buscar partido o parroquia…', todas='Toda la provincia')
CONTROL['julio'] = dict(con_cifras={f'{a}:{geo.bonito(b)}': v for (a, b), v in num_ok.items()}, impresos=TOT,
                        suma_filas={LIB: 1860, DIS: 204}, sin_eleccion=[geo.bonito(b) for (a, b), c in CUAL.items() if any(t == 'nota_no_eleccion' for _l, _v, t, _o in c)],
                        ganan={c: sum(1 for u in units2 if u.get('w') == c) for c in CAND}, poster=r2)
(HERE / 'CONTROL_1866.json').write_text(json.dumps(CONTROL, ensure_ascii=False, indent=1), encoding='utf-8')
print(json.dumps(CONTROL, ensure_ascii=False)[:1500])
