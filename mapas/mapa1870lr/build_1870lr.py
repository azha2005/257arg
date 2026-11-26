"""La Rioja, diputados nacionales del 1 de enero de 1870, por departamento (acta de la Junta, expediente 6-D-1870 de la HCDN).

Pedido del usuario (26-nov-2026): mapear el relevamiento 1809-1870 en el estilo del póster de 1827.
Se elegían dos diputados: cada boleta llevaba dos nombres. Las fórmulas (Luna y Serafín de la Vega; Granillo y Barros) salen de
la coincidencia de sus votos en el acta (Vinchina 226 y 226, San Martín 138 y 138, San Blas 191 y 191, Arauco 216 y 214); no hay
listas impresas. El porcentaje es sobre los nombres votados en el departamento, no sobre votantes.

    "C:/Users/JC/Desktop/Escritorio 26/mosaic_python-main/.venv/Scripts/python.exe" mapas/mapa1870lr/build_1870lr.py
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / 'comun'))
import geo1869 as geo
import poster_historico as ph

CSV = ROOT / 'transcripciones/1809_1870_relevamiento/06_1862_1870/la_rioja_1870_deptos_hcdn.csv'
FILAS = geo.leer_csv(CSV)
ALIAS = {'belgrano': 'Gnral. Belgrano', 'sanmartin': 'Gnral.San Martín', 'independencia': 'Independencia (Chamical)'}

LV, GB, OT = 'LV', 'GB', 'OT'
FORMULA = {'Félix Luna': LV, 'Serafín de la Vega': LV, 'Arsenio Granillo': GB, 'Nicolás Barros': GB}
CAND = {LV: dict(n='Luna y S. de la Vega', sub='Félix Luna · Serafín de la Vega', base='#6a3d9a', logo=''),
        GB: dict(n='Granillo y Barros', sub='Arsenio Granillo · Nicolás Barros', base='#e07b00', logo=''),
        OT: dict(n='Otros nombres', sub='Manuel de la Vega y cuatro más', base='#8f8f8f', logo='')}
# colores de cada nombre en la ficha
for nom, base in (('Félix Luna', '#6a3d9a'), ('Serafín de la Vega', '#9a7cc4'), ('Arsenio Granillo', '#e07b00'),
                  ('Nicolás Barros', '#f2ad5c')):
    CAND[nom] = dict(n=nom, sub='', base=base, logo='')

dep = geo.deptos('46')
idx = {geo.norm(k): k for k in dep}
D, TOT = {}, {}
for r in FILAS:
    v = int(r['votos_num'])
    if r['tipo_unidad'] == 'provincia':
        TOT[r['lista_o_candidato']] = v
        continue
    k = geo.norm(r['unidad_territorial'])
    k = ALIAS.get(k, idx.get(k))
    assert k in dep, r['unidad_territorial']
    D.setdefault(k, dict(fuente=r['unidad_territorial'], v={}))['v'][r['lista_o_candidato']] = v
for c, t in TOT.items():
    assert sum(d['v'].get(c, 0) for d in D.values()) == t, c
for c in CAND:
    if c not in (LV, GB, OT):
        assert c in TOT
for n in TOT:
    CAND.setdefault(n, dict(n=n, sub='', base='#9e9e9e', logo=''))
sin_dato = sorted(set(dep) - set(D))
ORDEN = sorted(dep, key=lambda k: (k in sin_dato, k))
NOM = {k: (D[k]['fuente'] if k in D else geo.bonito(k)) for k in ORDEN}
U = [dict(n=NOM[k], k='departamento', p='La Rioja', geom=dep[k]) for k in ORDEN]


def por_formula(v):
    d = {LV: 0, GB: 0, OT: 0}
    for n, x in v.items():
        d[FORMULA.get(n, OT)] += x
    return d


def lineas_nombres(v):
    T = sum(v.values())
    return [[n, x, round(100 * x / T, 2)] for n, x in sorted(v.items(), key=lambda kv: -kv[1])]


VOT_CORTES = [50, 100, 150, 200, 250, 300]
VOT_COL = ph.rampa('#3d6e8f', 7)
units_gan, units_vot = [], []
for k in ORDEN:
    if k in sin_dato:
        rec = dict(fill=ph.BEIGE, note='Sin fila en el acta de la Junta (9 departamentos escrutados). Sin dato, no se imputa.')
        units_gan.append(rec)
        units_vot.append(rec)
        continue
    v = D[k]['v']
    f = por_formula(v)
    T = sum(f.values())
    w = max(f, key=f.get)
    otros = [f'{n} {x}' for n, x in v.items() if n not in FORMULA]
    nota = 'Dos nombres por boleta: el % es sobre los nombres votados.' + (f' Otros: {", ".join(otros)}.' if otros else '')
    sec = [dict(title='Por fórmula', rows=[[CAND[c]['n'], f'{ph.fmt(f[c])} ({ph.pct(100 * f[c] / T)} %)'] for c in (LV, GB, OT) if f[c]])]
    met = [['Nombres votados', ph.fmt(T)], ['Más votado', ph.fmt(max(v.values()))]]
    if f[LV] == f[GB]:
        fill = 'url(#h_emp)'
        units_gan.append(dict(fill=fill, lines=lineas_nombres(v), metrics=met, note=nota, sections=sec))
    else:
        units_gan.append(dict(w=w, q=round(100 * f[w] / T, 2), lines=lineas_nombres(v), metrics=met, note=nota, sections=sec))
    mx = max(v.values())
    units_vot.append(dict(fill=ph.coropleta(mx, VOT_CORTES, VOT_COL), lines=lineas_nombres(v), metrics=met,
                          note='Votantes, al menos: los votos del nombre más votado (cada boleta lo nombraba una vez).'))

pat = ph.Patrones()
pat.rayado('h_emp', ph.shade(CAND[LV]['base'], 2), ph.shade(CAND[GB]['base'], 2), 6)
TF = por_formula(TOT)
NAT = ph.national([(LV, TF[LV]), (GB, TF[GB]), (OT, TF[OT])],
                  metrics=[['Félix Luna', '932'], ['S. de la Vega', '873'], ['A. Granillo', '586'], ['N. Barros', '487']])
PROV = {'La Rioja': dict(w=LV, q=NAT['cands'][0]['pct'], lines=lineas_nombres(TOT), metrics=NAT['metrics'],
                         note='Total proclamado en letras en el acta; las filas suman exacto.')}
SIDE = dict(title='Total del acta', sub='votos por nombre, dos por boleta',
            rows=[[CAND[n]['base'], n, ph.fmt(x), x / 932] for n, x in sorted(TOT.items(), key=lambda kv: -kv[1])])
NOTA = ('Diputados nacionales por La Rioja, elección del 1 de enero de 1870. Acta de la Junta Escrutadora (sesión extraordinaria del 1 de '
        'febrero de 1870), expediente 6-D-1870 de la Cámara de Diputados; las filas cierran con el total en letras. Dos diputados: cada '
        'boleta llevaba dos nombres, así que el porcentaje es sobre los nombres votados. Fórmulas inferidas por la coincidencia de votos '
        '(no hay listas impresas). Costa Alta y Villa Argentina (Chilecito) no tienen fila en el acta: beige. Geometría: departamentos del '
        'censo de 1869 (Rodríguez y De Grande, CEUR-CONICET, CC BY 2.5 AR).')
KEYS = [['url(#h_emp)', 'Empate entre las dos fórmulas'], [ph.BEIGE, 'Sin fila en el acta']]
MODES = [
    dict(id='gan', tile='GANÓ', subtitle='Acta 6-D-1870 · deptos. de 1869', note=NOTA, units=units_gan, national=NAT, prov=PROV,
         legend=dict(keys=KEYS), pie1='Votos por fórmula', pie2='(dos nombres por boleta)', side=SIDE),
    dict(id='vot', tile='VOT.', subtitle='Votantes, al menos', note=NOTA, units=units_vot, national=NAT, prov=PROV,
         legend=dict(title='Votos del nombre más votado', bars=False, keys=KEYS[1:],
                     stops=[[c, l] for c, l in zip(VOT_COL, ['-50', '50', '100', '150', '200', '250', '+300'])]),
         pie1='Votos por fórmula', pie2='(dos nombres por boleta)', side=SIDE),
]
ETQ = [(NOM[k], dep[k].representative_point().x, dep[k].representative_point().y, 20, 'sl') for k in ORDEN]
res = ph.construir(HERE, 'atlas_1870lr', titulo_pagina='La Rioja, diputados nacionales de 1870', title='Diputados nacionales por La Rioja de',
                   year='1870', unidades=U, modos=MODES, cand=CAND, etiquetas=ETQ, patrones=pat,
                   labels=dict(results='Resultados · tono: % de los nombres'), buscar='Buscar departamento…', todas='Toda la provincia')
control = dict(fuente=str(CSV.relative_to(ROOT)), departamentos_con_dato=len(D), sin_dato=sin_dato, totales=TOT,
               por_formula=TF, ganan={c: sum(1 for u in units_gan if u.get('w') == c) for c in (LV, GB)},
               empates=[NOM[k] for k, u in zip(ORDEN, units_gan) if u.get('fill') == 'url(#h_emp)'], poster=res)
(HERE / 'CONTROL_1870lr.json').write_text(json.dumps(control, ensure_ascii=False, indent=1), encoding='utf-8')
print(json.dumps(control, ensure_ascii=False))
