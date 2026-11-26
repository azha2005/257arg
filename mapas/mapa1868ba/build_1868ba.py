"""Campaña de Buenos Aires, diputados nacionales del 1 de enero de 1868, por partido (La Nación Argentina, 4 a 8 de enero).

Cada partido publicado votó por una sola lista de seis nombres, por unanimidad: el mapa muestra qué lista y cuántos votos.
Pedido del usuario (26-nov-2026).

    "C:/Users/JC/Desktop/Escritorio 26/mosaic_python-main/.venv/Scripts/python.exe" mapas/mapa1868ba/build_1868ba.py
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

CSV = ROOT / 'transcripciones/1809_1870_relevamiento/06_1862_1870/diputados_1868_ba_partidos_lna.csv'
FILAS = geo.leer_csv(CSV)
# Grafías del diario normalizadas (la ficha conserva la literal)
NOMBRE = {'Jose Marmol': 'José Mármol', 'Emilio Conesa': 'Emilio Conesa', 'Jose Melchor Romero': 'José Melchor Romero',
          'Jose M. Romero': 'José Melchor Romero', 'Jose Maria Romero': 'José Melchor Romero', 'Melchor Romero': 'José Melchor Romero',
          'Mateo Martinez': 'Mateo J. Martínez', 'Mateo J. Martinez': 'Mateo J. Martínez', 'Manuel Arauz': 'Manuel Aráuz',
          'Carlos Keen': 'Carlos Keen', 'Estanislao del Campo': 'Estanislao del Campo', 'Manuel Rocha': 'Manuel Rocha',
          'Eduardo Costa': 'Eduardo Costa', 'Emilio Castro': 'Emilio Castro', 'Juan Maria Gutierrez': 'Juan María Gutiérrez'}
LISTA_A = frozenset(['José Mármol', 'Emilio Conesa', 'José Melchor Romero', 'Mateo J. Martínez', 'Manuel Aráuz', 'Carlos Keen'])
A, B, C = 'A', 'B', 'C'
CAND = {A: dict(n='Mármol, Conesa, Romero…', sub='Martínez, Aráuz y Keen', base='#1f6f8b', logo=''),
        B: dict(n='Lista de Azul', sub='Con del Campo y Rocha, sin Mármol ni Keen', base='#c06c1a', logo=''),
        C: dict(n='Lista de San Isidro', sub='Con Costa, Castro y Gutiérrez', base='#7a4a9a', logo='')}

ba, ciu = geo.buenos_aires()
P = {}
for r in FILAS:
    shp, crit = geo.partido_1869(r['unidad_territorial'], ba)
    assert shp, r['unidad_territorial']
    d = P.setdefault(shp, dict(fuente=r['unidad_territorial'], crit=crit, nombres={}, estado=None, obs=[]))
    if r['tipo_cifra'] == 'votos_candidato':
        d['nombres'][NOMBRE[r['lista_o_candidato']]] = (int(r['votos_num']), r['lista_o_candidato'])
    else:
        d['estado'] = r['tipo_cifra']
        d['obs'].append(r['observaciones'] or r['votos_literal'])
for k, d in P.items():
    if d['nombres']:
        vs = {v for v, _l in d['nombres'].values()}
        assert len(vs) == 1 and len(d['nombres']) == 6, k   # unanimidad, seis nombres
        d['votos'] = vs.pop()
        s = frozenset(d['nombres'])
        d['lista'] = A if s == LISTA_A else B if 'Estanislao del Campo' in s else C
pat = ph.Patrones()
NOEL = pat.rayado('h_noel', ph.GRIS2, '#ffffff', 6, 1.4)
SINRES = pat.rayado('h_sinres', ph.BEIGE, '#bfae86', 6, 1.4)
VCOL = ph.rampa('#1f6f8b', 7)
VCORT = [60, 90, 120, 150, 200, 250]
U = [dict(n='Ciudad', k='ciudad', p='Ciudad', geom=ciu)] + [dict(n=geo.bonito(p), k='partido', p='Campaña', geom=ba[p]) for p in sorted(ba)]
ul, uv = [], []
for u in U:
    if u['k'] == 'ciudad':
        rec = dict(fill=ph.GRIS, note='La ciudad no entra en este recorte del diario (solo partidos de campaña).')
        ul.append(rec)
        uv.append(rec)
        continue
    p = next(p for p in ba if geo.bonito(p) == u['n'])
    d = P.get(p)
    if not d:
        rec = dict(fill=ph.BEIGE, note='El diario no informa este partido. Sin dato.')
    elif d['estado'] == 'nota_no_eleccion':
        rec = dict(fill=NOEL, note='No hubo elección: ' + '; '.join(d['obs']) + '.')
    elif d['estado'] == 'nota_sin_dato':
        rec = dict(fill=SINRES, note='Se practicó la elección, pero el diario ignora el resultado.')
    else:
        sec = [dict(title='Votos (unánimes) y grafía del diario', rows=[[n + (f' («{lit}»)' if lit != n else ''), ph.fmt(v)]
                                                                         for n, (v, lit) in d['nombres'].items()])]
        nota = (f"El diario lo llama «{d['fuente']}». " if d['crit'] != 'mismo nombre' else '') + 'Cada votante votó por los seis nombres de la lista.'
        rec = dict(w=d['lista'], q=100, qtxt=f"{ph.fmt(d['votos'])} votos, unanimidad", lines=[[d['lista'], d['votos'], 100]],
                   metrics=[['Votos', ph.fmt(d['votos'])]], sections=sec, note=nota)
        ul.append(dict(rec, fill=CAND[d['lista']]['base']))
        uv.append(dict(rec, fill=ph.coropleta(d['votos'], VCORT, VCOL)))
        continue
    ul.append(rec)
    uv.append(rec)

tot = {c: sum(d['votos'] for d in P.values() if d.get('lista') == c) for c in CAND}
NAT = ph.national([(c, v) for c, v in tot.items()], metrics=[['Partidos con cifras', str(sum(1 for d in P.values() if d.get('lista')))],
                                                              ['Sin elección', str(sum(1 for d in P.values() if d['estado'] == 'nota_no_eleccion'))]])
PROV = {x: dict(w=A, q=NAT['cands'][0]['pct'], lines=[[c['code'], c['votes'], c['pct']] for c in NAT['cands']], metrics=NAT['metrics'],
                note='Suma de los partidos publicados.') for x in ('Ciudad', 'Campaña')}
cuenta = {}
for d in P.values():
    for n in d['nombres']:
        cuenta[n] = cuenta.get(n, 0) + d['votos']
SIDE = dict(title='Votos de cada candidato', sub='suma de los partidos publicados', rh=22,
            rows=[[CAND[A]['base'] if n in LISTA_A else '#8f8f8f', n, ph.fmt(v), v / max(cuenta.values())] for n, v in sorted(cuenta.items(), key=lambda kv: -kv[1])])
NOTA = ('Diputados nacionales por Buenos Aires, 1 de enero de 1868: resultados de partidos de campaña publicados por La Nación Argentina del '
        '4 al 8 de enero. Cada partido votó por unanimidad una lista de seis nombres; doce partidos con cifras (diez con la misma lista, '
        'Azul y San Isidro con variantes), seis donde no hubo elección por falta de sufragantes y Arrecifes, donde se votó pero el diario no '
        'sabe el resultado. Grafías normalizadas (Romero aparece de cuatro maneras); la ficha conserva la del diario. Sin dato: beige. '
        'Geometría: partidos del censo de 1869 (Rodríguez y De Grande, CEUR-CONICET, CC BY 2.5 AR).')
KEYS = [[NOEL, 'No hubo elección'], [SINRES, 'Se votó, sin resultado en el diario'], [ph.BEIGE, 'Sin dato'], [ph.GRIS, 'Ciudad: fuera de este recorte']]
MODES = [
    dict(id='gan', tile='LISTA', subtitle='La Nación Arg. · 4-8 ene.', note=NOTA, units=ul, national=NAT, prov=PROV,
         legend=dict(keys=KEYS, noramp=True), pie1='Votos por lista', pie2='(partidos publicados)', side=SIDE),
    dict(id='vot', tile='VOT.', subtitle='Votos por partido', note=NOTA, units=uv, national=NAT, prov=PROV,
         legend=dict(title='Votos (todos unánimes)', bars=False, keys=KEYS,
                     stops=[[c, l] for c, l in zip(VCOL, ['-60', '60', '90', '120', '150', '200', '+250'])]),
         pie1='Votos por lista', pie2='(partidos publicados)', side=SIDE),
]
caja = unary_union([u['geom'] for u, r in zip(U, ul) if r.get('w') or r.get('fill') in (NOEL, SINRES)]).buffer(0.08)
ETQ = []
for u, r in zip(U, ul):
    if (r.get('w') or r.get('fill') in (NOEL, SINRES)) and u['geom'].area > 0.02:
        c = u['geom'].representative_point()
        ETQ.append((u['n'], c.x, c.y, 16, 'sl'))
CONT = unary_union([ciu] + list(ba.values()))
REC = [dict(label='Alrededores de la ciudad', bbox=(-58.80, -34.85, -58.30, -34.40), f=[1460, 1190, 440, 420], so=2.2)]
for u, r in zip(U, ul):
    c = u['geom'].representative_point()
    if -58.8 < c.x < -58.3 and -34.85 < c.y < -34.4 and (r.get('w') or r.get('fill') in (NOEL, SINRES)):
        ETQ.append((u['n'], c.x, c.y, 13, 'slc'))
res = ph.construir(HERE, 'atlas_1868ba', titulo_pagina='Campaña de Buenos Aires, diputados nacionales de 1868', title='Diputados nacionales, campaña de Buenos Aires,',
                   year='1868', unidades=U, modos=MODES, cand=CAND, encuadre=caja, contorno=CONT, etiquetas=ETQ, recuadros=REC, patrones=pat,
                   buscar='Buscar partido…', todas='Toda la provincia')
control = dict(fuente=str(CSV.relative_to(ROOT)), con_cifras={geo.bonito(k): [d['lista'], d['votos']] for k, d in P.items() if d.get('lista')},
               sin_eleccion=[geo.bonito(k) for k, d in P.items() if d['estado'] == 'nota_no_eleccion'],
               sin_resultado=[geo.bonito(k) for k, d in P.items() if d['estado'] == 'nota_sin_dato'], por_lista=tot, poster=res)
(HERE / 'CONTROL_1868ba.json').write_text(json.dumps(control, ensure_ascii=False, indent=1), encoding='utf-8')
print(json.dumps(control, ensure_ascii=False))
