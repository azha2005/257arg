"""Campaña de Buenos Aires: recortes con cifras por partido, 1838-1870 (bloque B del relevamiento 1809-1870).

Siete elecciones con cobertura parcial, cada una en un modo del selector: frontera sur 1838 y 12.ª sección 1842 (votantes; Garavaglia,
Santilli, Lanteri), 9.ª sección 1857 (Lanús contra Cascallares), Congreso 1860 (3.ª, 4.ª y 5.ª secciones), municipales de frontera
1855-1863 (Cordero y Galimberti), diputados nacionales 1870 y provinciales de la 9.ª sección 1870 (La Nación). Pedido del usuario
(26-nov-2026): «mandale a todo esto».

    "C:/Users/JC/Desktop/Escritorio 26/mosaic_python-main/.venv/Scripts/python.exe" mapas/mapaBArecortes/build_ba_recortes.py
"""
import json
import re
import sys
from pathlib import Path

from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / 'comun'))
import geo1869 as geo
import poster_historico as ph

REL = ROOT / 'transcripciones/1809_1870_relevamiento'
ACA = geo.leer_csv(REL / '03_1829_1852/academicos_campana_1830_1844.csv')
OTR = geo.leer_csv(REL / '05_1852_1860_confed/otros_confed_1853_1861.csv')
REF = geo.leer_csv(REL / '04_1852_1861_ba/reforma_pacifica_1856_1861_ba.csv')
MUN = geo.leer_csv(REL / '04_1852_1861_ba/cordero_galimberti_2026_municipales_frontera_1855_1863.csv')
N70 = geo.leer_csv(REL / '06_1862_1870/elecciones_1870_ba_nacion_prensa.csv')
ba, ciu = geo.buenos_aires()
EXTRA_ALIAS = {'F. Independencia': 'Tandil', 'Giles': 'San Andres de Giles', 'Chapaleofu': None}


def shp(nombre):
    n = re.sub(r'\s*\(\d+ª Sección\)', '', nombre).strip()
    if n in EXTRA_ALIAS:
        return EXTRA_ALIAS[n]
    s, _c = geo.partido_1869(n, ba)
    assert s, nombre
    return s


U = [dict(n='Ciudad', k='ciudad', p='Ciudad', geom=ciu)] + [dict(n=geo.bonito(p), k='partido de 1869', p='Campaña', geom=ba[p], shp=p) for p in sorted(ba)]
IX = {u.get('shp'): i for i, u in enumerate(U)}
pat = ph.Patrones()
NOEL = pat.rayado('h_noel', ph.GRIS2, '#ffffff', 6, 1.4)
VCOL = ph.rampa('#2e6b3f', 7, .3)
VCORT = [150, 250, 350, 500, 700, 1000]
CAND = {'LAN': dict(n='Lanús', sub='9.ª sección, 1857', base='#1f5f9e', logo=''), 'CAS': dict(n='Cascallares', sub='9.ª sección, 1857', base='#c0392b', logo=''),
        'EMI': dict(n='Emilio Mitre', sub='3.ª sección', base='#7a4a9a', logo=''), 'ECA': dict(n='Emilio Castro', sub='4.ª sección', base='#1f7a72', logo=''),
        'ELI': dict(n='Francisco de Elizalde', sub='5.ª sección', base='#c06c1a', logo=''), 'VAR': dict(n='Mariano Varela', sub='5.ª sección', base='#8f8f8f', logo=''),
        'CU': dict(n='Clubs Unidos', sub='Lista de los Clubs Unidos', base='#1c3f94', logo=''),
        'REL': dict(n='Rufino Elizalde', sub='Senador, 9.ª sección', base='#1c3f94', logo=''), 'TOL': dict(n='Federico Toledo', sub='Senador, 9.ª sección', base='#b8323a', logo=''),
        'V': dict(n='Votantes', sub='', base='#2e6b3f', logo='')}
MODES, CONTROL = [], {}


def base_units(nota_fuera):
    return [dict(fill=ph.GRIS, note=('La ciudad va aparte. ' if u['k'] == 'ciudad' else '') + nota_fuera) for u in U]


def votantes_modo(id_, anio, tile, filas, titulo, nota, sub, extra_side=None):
    units = base_units('Fuera de este recorte.')
    side, tot = [], 0
    for nom, v, obs in filas:
        partes = [x.strip() for x in re.split(r',| y ', nom) if x.strip()]
        if len(partes) > 1:      # celda unificada: todos sus partidos con la misma cifra, rayados
            tot += v
            c = ph.coropleta(v, VCORT, VCOL)
            for x in partes:
                units[IX[shp(x)]] = dict(fill=pat.rayado('h_uni_' + c[1:], c, 'rgba(255,255,255,.55)', 7, 1.4), metrics=[['Votantes (celda)', ph.fmt(v)]],
                                         note=f'Celda unificada «{nom}»: la cifra es de todos sus partidos juntos. {obs}')
            side.append([c, nom + ' (juntos)', ph.fmt(v), v / 1200])
            continue
        s = shp(nom)
        if s is None:
            side.append(['#9e9e9e', f'{nom} (sin polígono en 1869)', ph.fmt(v) if v else 's/d', None])
            if v:
                tot += v
            continue
        if v is None:
            units[IX[s]] = dict(fill=ph.BEIGE, note=f'«{nom}»: {obs}')
            side.append([ph.BEIGE, nom, 's/d', None])
            continue
        tot += v
        units[IX[s]] = dict(fill=ph.coropleta(v, VCORT, VCOL), metrics=[['Votantes', ph.fmt(v)]], note=f'«{nom}»: {obs}')
        side.append([ph.coropleta(v, VCORT, VCOL), nom, ph.fmt(v), v / 1200])
    NAT = ph.national([('V', tot)], slices=[dict(code='V', v=int(s[2].replace('.', '')), fill=s[0]) for s in side if s[2] not in ('s/d',)])
    MODES.append(dict(id=id_, tile=tile, opcion=f'{anio} · {titulo}', year=anio, subtitle=sub, note=nota, units=units, national=NAT,
                      prov={'Ciudad': dict(fill='#888'), 'Campaña': dict(fill='#888')},
                      legend=dict(title='Votantes', bars=False, stops=[[c, l] for c, l in zip(VCOL, ['-150', '150', '250', '350', '500', '700', '+1.000'])],
                                  keys=[[ph.BEIGE, 'Sin dato individual'], [ph.GRIS, 'Fuera de este recorte']]),
                      pie1='Votantes por partido', pie2='', side=[dict(title=titulo, sub=sub, rows=side)] + (extra_side or [])))
    return tot


# 1838, frontera sur
f38 = [(r['unidad_territorial'], int(r['votos_num']), r['observaciones'].split(';')[0]) for r in ACA if 'Frontera sur' in r['eleccion'] and r['tipo_unidad'] == 'partido']
# Azul y Tapalqué de 1838 (mismo cuadro del AGN; el total de la frontera sur, 2.592, los incluye)
f38 += [(r['unidad_territorial'], int(r['votos_num']), r['observaciones'].split(';')[0]) for r in ACA
        if 'Azul y Tapalque' in r['eleccion'] and r['fecha'] == '1838' and r['votos_num']]
t = votantes_modo('f1838', '1838', '1838', f38, 'Frontera sur, 1838', 'Votantes de la frontera sur en la elección de representantes de 1838 (Garavaglia 2005, cuadro del AGN X-43-10-3). '
                  'Fuerte Independencia es Tandil; Azul y Tapalqué, del mismo cuadro. Suma 2.592 (cierra con el total del cuadro).', 'AGN X-43-10-3')
assert t == 2592
# 1842, 12.ª sección
f42 = [(r['unidad_territorial'], int(r['votos_num']) if r['votos_num'] else None, r['observaciones'][:90]) for r in ACA if '12a Seccion' in r['eleccion'] and r['tipo_unidad'] == 'partido']
f42 += [(r['unidad_territorial'], int(r['votos_num']), r['observaciones'][:90]) for r in ACA if 'Azul y Tapalque' in r['eleccion'] and r['fecha'] == '1842']
t = votantes_modo('s1842', '1842', '1842', f42, '12.ª sección, 1842', 'Votantes de la 12.ª sección de campaña en 1842 (Santilli y Ternavasio, AGN X-30-7-8). Ocho partidos con cifra suman 3.111; '
                  'el total general impreso es 4.156: el bloque Vecino, Pila, Dolores, Monsalvo y Fuerte Independencia (1.045) no tiene cifra por '
                  'partido y va en beige. Chapaleofú no tiene polígono en 1869 (su cifra va al costado).', 'Cuadro 3 · total 4.156')
assert t == 3111

# 1857, 9.ª sección
units = base_units('Fuera de la 9.ª sección o sin dato en el diario.')
v57 = {}
for r in OTR:
    if '9.ª Sección' not in r['eleccion'] or r['tipo_unidad'] != 'partido':
        continue
    s = shp(r['unidad_territorial'])
    if r['tipo_cifra'] == 'votos_populares_candidato':
        v57.setdefault(s, {})['LAN' if r['lista_o_candidato'] == 'Lanús' else 'CAS'] = int(r['votos_num'])
    elif r['tipo_cifra'] == 'sin_eleccion':
        units[IX[s]] = dict(fill=NOEL, note=f"{r['votos_literal']}: {r['observaciones']}")
    else:
        units[IX[s]] = dict(fill=pat.rayado('h_cual', ph.BEIGE, '#c0392b', 6, 1.2), note=f"{r['lista_o_candidato']}: {r['votos_literal']}. {r['observaciones']}")
for s, v in v57.items():
    w = max(v, key=v.get)
    units[IX[s]] = dict(w=w, q=round(100 * v[w] / sum(v.values()), 2), lines=ph.lineas(v), metrics=[['Votos', ph.fmt(sum(v.values()))]],
                        note='Representante provincial, 29 de marzo de 1857 (cartas en la prensa).')
T57 = {c: sum(v[c] for v in v57.values()) for c in ('LAN', 'CAS')}
assert T57 == {'LAN': 646, 'CAS': 218}
MODES.append(dict(id='s1857', tile='1857', opcion='1857 · 9.ª sección', year='1857', subtitle='9.ª sección · 29 mar.', units=units,
                  national=ph.national([('LAN', 646), ('CAS', 218)]), prov={'Ciudad': dict(fill='#888'), 'Campaña': dict(fill='#888')},
                  note='Representante provincial por la 9.ª sección de campaña, 29 de marzo de 1857: Lanús contra Cascallares en Lobos, Navarro y Monte '
                       '(subtotal impreso 646 a 218, cierra exacto). En 25 de Mayo no se votó por el malón de Calfucurá; en Bragado tampoco. Saladillo: el '
                       'corresponsal alega unos 300 votos para la lista opuesta a Lanús, cifra disputada y sin acta (rayado).',
                  legend=dict(keys=[[NOEL, 'No se votó'], ['url(#h_cual)', 'Cifra alegada, sin acta (Saladillo)'], [ph.GRIS, 'Fuera del recorte']]),
                  pie1='Votos por candidato', pie2='Lobos, Navarro y Monte'))

# 1860, Congreso, campaña
units = base_units('Fuera de las secciones 3.ª a 5.ª o sin dato.')
COD60 = {'Cnel. D. Emilio Mitre': 'EMI', 'D. Emilio Castro': 'ECA', 'Dr. D. Francisco de Elizalde': 'ELI', 'D. Mariano Varela': 'VAR'}
v60 = {}
for r in REF:
    if r['eleccion'] != 'Diputados al Congreso Nacional (Campaña) 1860' or r['tipo_unidad'] != 'partido':
        continue
    s = shp(r['unidad_territorial'])
    if r['tipo_cifra'] == 'votos_candidato':
        v60.setdefault(s, {})[COD60[r['lista_o_candidato']]] = int(r['votos_num'])
    elif r['tipo_cifra'] == 'no_hubo':
        units[IX[s]] = dict(fill=NOEL, note=r['observaciones'])
    else:
        units[IX[s]] = dict(fill=pat.rayado('h_sincif60', CAND['ELI']['base'], 'rgba(255,255,255,.75)', 7, 1.5), note=r['observaciones'])
for s, v in v60.items():
    w = max(v, key=v.get)
    units[IX[s]] = dict(w=w, q=round(100 * v[w] / sum(v.values()), 2), lines=ph.lineas(v), metrics=[['Votos', ph.fmt(sum(v.values()))]],
                        note='Diputados al Congreso, 23 de diciembre de 1860 (prensa porteña).')
T60 = {c: sum(v.get(c, 0) for v in v60.values()) for c in ('EMI', 'ECA', 'ELI', 'VAR')}
assert T60['EMI'] == 930 and T60['ECA'] == 669
MODES.append(dict(id='c1860', tile='1860', opcion='1860 · Congreso, 3.ª a 5.ª', year='1860', subtitle='Congreso · 23 dic.', units=units,
                  national=ph.national(list(T60.items())), prov={'Ciudad': dict(fill='#888'), 'Campaña': dict(fill='#888')},
                  note='Diputados al Congreso Nacional, 23 de diciembre de 1860, campaña: Emilio Mitre en la 3.ª sección (930, cierra con Luján, '
                       'Chivilcoy y Mercedes), Emilio Castro en la 4.ª (669) y Francisco de Elizalde en la 5.ª (Bragado 259 a 2; Chascomús sin cifra, '
                       'rayado). Zárate y Exaltación de la Cruz no votaron.',
                  legend=dict(keys=[[NOEL, 'No hubo elección'], ['url(#h_sincif60)', 'Electo sin cifra (Chascomús)'], [ph.GRIS, 'Fuera del recorte']]),
                  pie1='Votos por candidato', pie2='Partidos con cifras'))

# 1855-1863, municipales de frontera (votantes únicos del período)
fm = [(r['unidad_territorial'], int(r['votantes_num']), f"{r['lista_o_candidato']}: {r['votos_num']} votos emitidos, {r['votantes_num']} votantes distintos")
      for r in MUN if 'acumulado' in r['eleccion'] and r['tipo_unidad'] == 'partido']
t = votantes_modo('m1855', '1855', '1855-63', fm, 'Municipales de frontera, 1855-1863', 'Elecciones municipales de siete partidos de frontera, 1855-1863 (Cordero y Galimberti 2026, '
                  'tabla 11): votantes distintos en todo el período (cada partido con su número de elecciones). Suma 8.471.', 'Votantes distintos del período')
assert t == 8471
MODES[-1]['year'] = '1855-63'

# 1870, diputados nacionales (campaña)
units = base_units('Fuera del Boletín Electoral de La Nación.')
SINCIF = pat.rayado('h_sincif70', CAND['CU']['base'], 'rgba(255,255,255,.75)', 7, 1.5)
cu, side70 = 0, []
for r in N70:
    if r['eleccion'] != 'Diputados Nacionales 1870' or r['tipo_unidad'] not in ('partido', 'partidos_agrupados'):
        continue
    nombres = [p.strip() for p in re.split(r',|\by\b', r['unidad_territorial']) if p.strip()]
    for nom in nombres:
        s = shp(nom)
        if r['tipo_cifra'] == 'nota_no_eleccion':
            units[IX[s]] = dict(fill=NOEL, note=r['observaciones'])
        elif r['tipo_cifra'] == 'votos_lista':
            v = int(r['votos_num'])
            units[IX[s]] = dict(w='CU', q=100, qtxt=f'{v} votos', fill=ph.coropleta(v, VCORT, ph.rampa('#1c3f94', 7, .3)), metrics=[['Votos', ph.fmt(v)]],
                                note=f"{r['lista_o_candidato']}. {r['observaciones']}")
        else:
            units[IX[s]] = dict(w='CU', fill=SINCIF, qtxt='triunfo sin cifra', note=f"{r['lista_o_candidato']}: {r['votos_literal']}. "
                                + (f'Celda conjunta: {r["unidad_territorial"]}. ' if len(nombres) > 1 else '') + r['observaciones'])
    if r['tipo_cifra'] == 'votos_lista':
        cu += int(r['votos_num'])
    side70.append([CAND['CU']['base'] if r['tipo_cifra'] != 'nota_no_eleccion' else ph.GRIS2, r['unidad_territorial'], r['votos_literal'][:28], None])
prov70 = [(r['lista_o_candidato'], int(r['votos_num'])) for r in N70 if r['eleccion'] == 'Diputados Nacionales 1870' and r['tipo_unidad'] == 'provincia']
MODES.append(dict(id='d1870', tile='1870', opcion='1870 · Diputados nacionales', year='1870', subtitle='Boletín Electoral · ene. 1870', units=units,
                  national=ph.national([('CU', cu)]), prov={'Ciudad': dict(fill='#888'), 'Campaña': dict(fill='#888')},
                  note='Diputados nacionales, 1 de enero de 1870: lo que el Boletín Electoral de La Nación informa de la campaña. Triunfa la lista de los '
                       'Clubs Unidos (con modificaciones locales); Tandil 528 y Rauch 275 con cifra; Necochea, Tres Arroyos y Tapalqué (inscripción conjunta '
                       'de 350), Arenales, Azul, Juárez y Las Flores sin cifra (rayados); Baradero sin elección. Al costado, el escrutinio provincial del 5 de mayo.',
                  legend=dict(keys=[[SINCIF, 'Triunfo sin cifra'], [NOEL, 'No hubo elección'], [ph.GRIS, 'Fuera del boletín']], noramp=True),
                  pie1='', pie2='', side=[dict(title='Partidos en el boletín', sub='La Nación, 8 de enero de 1870', rows=side70),
                                          dict(title='Escrutinio provincial', sub='5 de mayo de 1870', rows=[['#1c3f94', n, ph.fmt(v), v / 7972] for n, v in prov70])]))

# 1870, provinciales 9.ª sección
units = base_units('Fuera de la 9.ª sección o sin dato.')
sec9 = ['Bragado', '25 de Mayo', 'Nueve de Julio', 'Navarro', 'Lobos', 'Monte']
v9 = {}
for r in N70:
    if r['eleccion'] == 'Provinciales Buenos Aires 1870 (9a Seccion)':
        v9[r['lista_o_candidato']] = int(r['votos_num'])
sen = {'REL': v9['Rufino Elizalde (Senador)'], 'TOL': v9['Federico Toledo (Senador)']}
for p in sec9:
    s = shp(p)
    units[IX[s]] = dict(w='REL', q=round(100 * sen['REL'] / sum(sen.values()), 2), lines=ph.lineas(sen),
                        sections=[dict(title='Escrutinio de la sección (en Lobos)', rows=[[n, ph.fmt(v)] for n, v in v9.items()])],
                        note='Escrutinio de toda la 9.ª sección (Bragado, 25 de Mayo, 9 de Julio, Navarro, Lobos y Monte), sin desglose por partido.')
for r in N70:
    if r['eleccion'] == 'Provinciales Buenos Aires 1870 (Senadores y Diputados)' and r['tipo_unidad'] == 'partido':
        s = shp(r['unidad_territorial'])
        units[IX[s]] = dict(fill=NOEL if 'SIN' in r['lista_o_candidato'] else pat.rayado('h_sincifp', '#9e9e9e', '#ffffff', 6, 1.4),
                            note=f"{r['lista_o_candidato']}: {r['votos_literal']}.")
MODES.append(dict(id='p1870', tile='1870p', opcion='1870 · Provinciales, 9.ª sección', year='1870', subtitle='Provinciales · 27 mar.', units=units,
                  national=ph.national(list(sen.items())), prov={'Ciudad': dict(fill='#888'), 'Campaña': dict(fill='#888')},
                  note='Senadores y diputados provinciales, 27 de marzo de 1870, 9.ª sección de campaña (escrutinio en Lobos): senador Rufino Elizalde 1.027, '
                       'Federico Toledo 321; diputado Daniel Amadeo 1.070, Juan Zemborain 278. Toda la sección lleva el mismo dato. San Isidro no votó; '
                       'en Flores el diario da electos sin cifra (rayado gris).',
                  legend=dict(keys=[[NOEL, 'No hubo elección'], ['url(#h_sincifp)', 'Electos sin cifra'], [ph.GRIS, 'Fuera del recorte']]),
                  pie1='Senador, 9.ª sección', pie2='(escrutinio de la sección)'))

for m in MODES:   # las claves solo se muestran si se usan; quitamos las que apuntan a patrones que el modo no tiene
    m['legend']['keys'] = [k for k in m['legend'].get('keys', []) if any(u.get('fill') == k[0] for u in m['units'])]
caja = unary_union([u['geom'] for i, u in enumerate(U) if u['k'] != 'ciudad' and any(m['units'][i].get('fill') != ph.GRIS for m in MODES)
                    and u['shp'] not in ('Bahia Blanca',)]).buffer(0.05)
res = ph.construir(HERE, 'atlas_ba_recortes', titulo_pagina='Campaña de Buenos Aires: recortes 1838-1870', title='Campaña de Buenos Aires, recortes:',
                   year='1838', unidades=U, modos=MODES, cand=CAND, encuadre=caja, contorno=unary_union([ciu] + list(ba.values())), patrones=pat,
                   selector='Elección', buscar='Buscar partido…', todas='Toda la provincia')
(HERE / 'CONTROL_ba_recortes.json').write_text(json.dumps(dict(modos=[m['opcion'] for m in MODES], t57=T57, t60=T60, poster=dict(res, estados=None)),
                                                          ensure_ascii=False, indent=1), encoding='utf-8')
print([m['opcion'] for m in MODES], res['html_kb'])
