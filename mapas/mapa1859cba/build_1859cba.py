"""Córdoba, elección primaria de electores de presidente, septiembre de 1859, por departamento.

Cuadro periodístico del relevamiento (voto_primario_cordoba_corrientes_mendoza_1859.csv): por departamento solo trae los votos del
bando vencedor, así que el mapa muestra quién ganó y cuántos votos sacó, sin porcentaje. Pedido del usuario (26-nov-2026).

    "C:/Users/JC/Desktop/Escritorio 26/mosaic_python-main/.venv/Scripts/python.exe" mapas/mapa1859cba/build_1859cba.py
"""
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / 'comun'))
import geo1869 as geo
import poster_historico as ph

CSV = ROOT / 'transcripciones/1809_1870_relevamiento/05_1852_1860_confed/voto_primario_cordoba_corrientes_mendoza_1859.csv'
FILAS = [r for r in geo.leer_csv(CSV) if r['eleccion'].startswith('Electores') and r['tipo_unidad'] in ('departamento', 'total_provincial')
         and r['lista_o_candidato'] in ('Los Constitucionales', 'Los Contrarios')]
FILAS = [r for r in FILAS if r['unidad_territorial'] not in ('Luján', 'San Vicente')]

# Nombre impreso -> departamento del SHP de 1869. «directo»: mismo departamento con otra grafía. «estimado»: el cuadro nombra la
# villa cabecera o abrevia, y la identificación es nuestra (se raya en el mapa).
IDENT = [
    ('Tichilin', 'Ischilin', 'directo', 'grafía del impreso (Ischilín)'),
    ('San Jabier', 'San Javier', 'directo', 'grafía del impreso'),
    ('Rio 4°', 'Río Cuarto', 'directo', 'abreviatura'),
    ('3° Abajo', 'Tercero Abajo', 'directo', 'abreviatura'),
    ('3° Arriba', 'Tercero Arriba', 'directo', 'abreviatura'),
    ('Rio Seco', 'Río Seco', 'directo', 'grafía'),
    ('Ciudad, de barato', 'Capital', 'directo', 'la ciudad de Córdoba («de barato», literal del impreso)'),
    ('Santa Rosa', 'Río Primero', 'estimado', 'Santa Rosa era la villa cabecera de Río Primero; el cuadro no nombra ese departamento'),
    ('2° idem', 'Río Segundo', 'estimado', 'impreso «2° idem» bajo «3° Abajo»; el SHP de 1869 no separa un Segundo Abajo: se toma Río Segundo'),
    ('Chañar', 'Sobremonte', 'estimado', 'San Francisco del Chañar era la cabecera de Sobremonte; el cuadro no nombra ese departamento'),
]
with open(HERE / 'identificacion_deptos_1859.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['impreso', 'departamento_1869', 'criterio', 'nota'])
    w.writerows(IDENT)
ID = {a: (b, c, n) for a, b, c, n in IDENT}

CON, CTR = 'CON', 'CTR'
CAND = {CON: dict(n='Los Constitucionales', sub='Bando vencedor en 10 deptos.', base='#1f6fb2', logo=''),
        CTR: dict(n='Los Contrarios', sub='Bando vencedor en 9 deptos.', base='#b8323a', logo='')}
COD = {'Los Constitucionales': CON, 'Los Contrarios': CTR}

dep = geo.deptos('14')
idx = {geo.norm(k): k for k in dep}
D, TOT = {}, {}
for r in FILAS:
    c = COD[r['lista_o_candidato']]
    v = int(r['votos_num'])
    if r['tipo_unidad'] == 'total_provincial':
        TOT[c] = v
        continue
    nom = r['unidad_territorial']
    k, crit, nota = ID.get(nom, (idx.get(geo.norm(nom)), 'directo', ''))
    assert k in dep, nom
    assert k not in D, k
    D[k] = dict(fuente=nom, w=c, v=v, crit=crit, nota=nota, obs=r['observaciones'])
suma = {c: sum(d['v'] for d in D.values() if d['w'] == c) for c in CAND}
assert suma[CON] == TOT[CON] == 3804
assert TOT[CTR] == 3584 and suma[CTR] == 3358
assert len(D) == 19
sin_dato = sorted(set(dep) - set(D))
ORDEN = sorted(dep, key=lambda k: (k in sin_dato, k))
NOM = {k: geo.bonito(k) for k in ORDEN}
U = [dict(n=NOM[k], k='departamento', p='Córdoba', geom=dep[k]) for k in ORDEN]

pat = ph.Patrones()
EST = {c: pat.rayado(f'h_est_{c}', CAND[c]['base'], 'rgba(255,255,255,.75)', 7, 1.4) for c in CAND}
VOT_CORTES = [100, 150, 250, 350, 500, 1000]
VOT_COL = {c: ph.rampa(CAND[c]['base'], 7) for c in CAND}
units_gan, units_vot = [], []
for k in ORDEN:
    if k not in D:
        rec = dict(fill=ph.BEIGE, note='El cuadro no trae este departamento (19 filas impresas). Sin dato, no se imputa.')
        units_gan.append(rec)
        units_vot.append(rec)
        continue
    d = D[k]
    nota = (f"Impreso «{d['fuente']}». " if d['fuente'] != NOM[k] else '') + (f"Identificación {d['crit']}: {d['nota']}. " if d['nota'] else '')
    nota += 'El cuadro solo da los votos del bando vencedor en cada departamento: no hay porcentaje.'
    base = dict(lines=[[d['w'], d['v'], None]], metrics=[['Votos del vencedor', ph.fmt(d['v'])]], note=nota, w=d['w'], qtxt=f"{ph.fmt(d['v'])} votos")
    units_gan.append(dict(base, fill=EST[d['w']] if d['crit'] == 'estimado' else CAND[d['w']]['base']))
    units_vot.append(dict(base, fill=ph.coropleta(d['v'], VOT_CORTES, VOT_COL[d['w']])))

NAT = ph.national([(CON, TOT[CON]), (CTR, TOT[CTR])],
                  metrics=[['Constitucionales', '3.804 (10 deptos.)'], ['Contrarios', '3.584 impreso, 3.358 suma']])
PROV = {'Córdoba': dict(w=CON, q=NAT['cands'][0]['pct'], lines=[[CON, 3804, NAT['cands'][0]['pct']], [CTR, 3584, NAT['cands'][1]['pct']]],
                        metrics=NAT['metrics'], note='Totales impresos. Los nueve departamentos de los Contrarios suman 3.358, no 3.584: no se ajusta.')}
filas_side = sorted(D.items(), key=lambda kv: -kv[1]['v'])
SIDE = dict(title='Votos del bando vencedor', sub='por departamento',
            rows=[[CAND[d['w']]['base'], NOM[k], ph.fmt(d['v']), d['v'] / 2431] for k, d in filas_side], rh=21)
NOTA = ('Córdoba, elección primaria de electores de presidente y vicepresidente, septiembre de 1859 (cuadro de prensa transcripto en '
        'el relevamiento 1809-1870). Por departamento el cuadro solo da los votos del bando vencedor: el color dice quién ganó, no por '
        'cuánto. Totales impresos: Constitucionales 3.804 (cierra con sus diez filas), Contrarios 3.584 (sus nueve filas suman 3.358; no '
        'se ajusta). Rayado: identificación estimada del departamento (Santa Rosa, «2° idem» y Chañar). Minas, San Justo y Unión no '
        'figuran: beige. Geometría: departamentos del censo de 1869 (Rodríguez y De Grande, CEUR-CONICET, CC BY 2.5 AR).')
KEYS = [[EST[CON], 'Rayado: departamento identificado por estimación'], [EST[CTR], 'Rayado: departamento identificado por estimación'],
        [ph.BEIGE, 'No figura en el cuadro']]
MODES = [
    dict(id='gan', tile='GANÓ', subtitle='Cuadro de prensa · deptos. de 1869', note=NOTA, units=units_gan, national=NAT, prov=PROV,
         legend=dict(keys=KEYS, noramp=True, title='Resultados · totales impresos'), pie1='Votos de cada bando', pie2='(totales impresos)', side=SIDE),
    dict(id='vot', tile='VOT.', subtitle='Votos del vencedor', note=NOTA, units=units_vot, national=NAT, prov=PROV,
         legend=dict(keys=KEYS[2:], noramp=True, title='Votos del vencedor: 100, 150, 250, 350, 500, 1.000'),
         pie1='Votos de cada bando', pie2='(totales impresos)', side=SIDE),
]
ETQ = [(NOM[k], dep[k].representative_point().x, dep[k].representative_point().y, 17, 'sl') for k in ORDEN]
res = ph.construir(HERE, 'atlas_1859cba', titulo_pagina='Córdoba, primaria presidencial de 1859', title='Primaria presidencial en Córdoba de',
                   year='1859', unidades=U, modos=MODES, cand=CAND, etiquetas=ETQ, patrones=pat, buscar='Buscar departamento…', todas='Toda la provincia')
control = dict(fuente=str(CSV.relative_to(ROOT)), filas=len(D), sin_dato=sin_dato, estimados=[k for k, d in D.items() if d['crit'] == 'estimado'],
               totales_impresos=TOT, suma_filas=suma, ganan={c: sum(1 for d in D.values() if d['w'] == c) for c in CAND}, poster=res)
(HERE / 'CONTROL_1859cba.json').write_text(json.dumps(control, ensure_ascii=False, indent=1), encoding='utf-8')
print(json.dumps(control, ensure_ascii=False))
