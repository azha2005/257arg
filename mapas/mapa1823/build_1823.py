"""Ciudad de Buenos Aires, representantes de la 3.ª Legislatura, enero de 1823, por parroquia (El Argos N° 7).

Solo se publicaron los votos de los doce electos (voto múltiple por doce nombres), no los de los derrotados. Sin listas ni bandos: el
mapa muestra cuántos votaron al menos en cada parroquia (los votos del electo más votado, porque cada boleta nombraba a cada candidato
una sola vez) y cuánto se dispersaron los votos entre los doce. Pedido del usuario (26-nov-2026).

    "C:/Users/JC/Desktop/Escritorio 26/mosaic_python-main/.venv/Scripts/python.exe" mapas/mapa1823/build_1823.py
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / 'comun'))
import geo1869 as geo
import poster_historico as ph

CSV = ROOT / 'transcripciones/1809_1870_relevamiento/02_1821_1828_ba/elecciones_ba_1823_1824_argos_parroquias.csv'
FILAS = [r for r in geo.leer_csv(CSV) if r['fecha'].startswith('1823')]
par = geo.parroquias_1829()
V, TOT = {}, {}
for r in FILAS:
    n = r['lista_o_candidato'].replace('D. ', '')
    if r['tipo_unidad'] == 'distrito':
        TOT[n] = int(r['votos_num'])
    else:
        assert r['unidad_territorial'] in par, r['unidad_territorial']
        V.setdefault(r['unidad_territorial'], {})[n] = int(r['votos_num'])
assert set(V) == set(par) and len(TOT) == 12 and all(len(v) == 12 for v in V.values())
DIF = {n: TOT[n] - sum(V[p][n] for p in V) for n in TOT}
assert sum(1 for d in DIF.values() if d) == 5

ORDEN = sorted(par)
U = [dict(n=k, k='parroquia de 1829', p='Ciudad de Buenos Aires', geom=par[k]) for k in ORDEN]
VCOL = ph.rampa('#7b1e3a', 7)
VCORT = [100, 150, 200, 250, 350, 500]
DCOL = ph.rampa('#2a6f97', 7)
DCORT = [2, 4, 6, 8, 10, 15]
uv, ud = [], []
for k in ORDEN:
    v = V[k]
    mx, mn = max(v.values()), min(v.values())
    disp = 100 * (mx - mn) / mx
    sec = [dict(title='Votos de los doce electos', rows=[[n, ph.fmt(x)] for n, x in sorted(v.items(), key=lambda kv: -kv[1])])]
    met = [['Más votado', ph.fmt(mx)], ['Menos votado', ph.fmt(mn)], ['Dispersión', ph.pct(disp) + ' %']]
    nota = 'Solo se publicaron los votos de los electos. Límites de 1829 estimados desde las parroquias de 1864 (mapas/mapa1829).'
    uv.append(dict(fill=ph.coropleta(mx, VCORT, VCOL), metrics=met, sections=sec, note=nota))
    ud.append(dict(fill=ph.coropleta(disp, DCORT, DCOL), metrics=met, sections=sec, note=nota))
mins = {k: max(V[k].values()) for k in ORDEN}
PAL = ['#7b1e3a', '#2a6f97', '#e07b00', '#3f8f4f', '#6a3d9a', '#b8860b', '#c2577a', '#5f6b73']
COLP = dict(zip(sorted(ORDEN, key=lambda k: -mins[k]), PAL))
CAND = {k: dict(n=k, sub='', base=COLP[k], logo='') for k in ORDEN}
NAT = ph.national([(k, mins[k]) for k in ORDEN], metrics=[['Electos', '12'], ['Votantes, al menos', ph.fmt(sum(mins.values()))]])
PROV = {'Ciudad de Buenos Aires': dict(fill='#888', metrics=NAT['metrics'], note='Suma de los votos del electo más votado de cada parroquia.')}
SIDE0 = dict(title='Votantes, al menos', sub='torta: electo más votado de cada parroquia', rh=22,
             rows=[[COLP[k], k, ph.fmt(mins[k]), mins[k] / max(mins.values())] for k in sorted(ORDEN, key=lambda k: -mins[k])])
SIDE = dict(title='Los doce electos', sub='votos en la ciudad (total impreso)', rh=21,
            rows=[['#7b1e3a', n + (f' ({DIF[n]:+d})' if DIF[n] else ''), ph.fmt(x), x / 2059] for n, x in sorted(TOT.items(), key=lambda kv: -kv[1])])
NOTA = ('Representantes de la ciudad de Buenos Aires para la 3.ª Legislatura, enero de 1823. El Argos N° 7: «Candidatos que han resultado '
        'electos», doce nombres con sus votos en cada una de las ocho parroquias y en la ciudad. No se publicaron los votos de los no electos, '
        'así que no hay listas ni porcentajes: «VOT.» pinta el piso de votantes (votos del electo más votado; cada boleta nombraba a un '
        'candidato una sola vez) y «DISP.» la diferencia entre el más y el menos votado de los doce, sobre el más votado (cuánto se '
        'apartaron los votantes de una misma lista de doce). Las parroquias suman distinto del total impreso en cinco electos (entre '
        'paréntesis al costado: total menos suma); no se ajusta. Parroquias de 1829 estimadas (mapas/mapa1829: iglesias confirmadas y '
        'límites de 1769 de Briand sobre las parroquias de 1864).')
MODES = [
    dict(id='vot', tile='VOT.', subtitle='El Argos N° 7 · ene. 1823', note=NOTA, units=uv, national=NAT, prov=PROV,
         legend=dict(title='Votantes, al menos (electo más votado)', bars=False, stops=[[c, l] for c, l in zip(VCOL, ['-100', '100', '150', '200', '250', '350', '+500'])]),
         pie1='Votantes, al menos, por parroquia', pie2='', piefoot_total='Votantes, al menos', side=[SIDE0, SIDE]),
    dict(id='disp', tile='DISP.', subtitle='Dispersión entre los doce', note=NOTA, units=ud, national=NAT, prov=PROV,
         legend=dict(title='Más votado menos menos votado (% del más votado)', bars=False, stops=[[c, l] for c, l in zip(DCOL, ['-2%', '2%', '4%', '6%', '8%', '10%', '+15%'])]),
         pie1='Votantes, al menos, por parroquia', pie2='', piefoot_total='Votantes, al menos', side=[SIDE0, SIDE]),
]
ETQ = [(f'{k}\n{ph.fmt(mins[k])}', par[k].representative_point().x, par[k].representative_point().y, 24, 'sl') for k in ORDEN]
res = ph.construir(HERE, 'atlas_1823', titulo_pagina='Ciudad de Buenos Aires, 3.ª Legislatura de 1823', title='3.ª Legislatura, Ciudad de Buenos Aires,',
                   year='1823', unidades=U, modos=MODES, cand=CAND, etiquetas=ETQ, buscar='Buscar parroquia…', todas='Toda la ciudad')
control = dict(fuente=str(CSV.relative_to(ROOT)), total_menos_suma=DIF, votantes_minimos=mins, poster=res)
(HERE / 'CONTROL_1823.json').write_text(json.dumps(control, ensure_ascii=False, indent=1), encoding='utf-8')
print(json.dumps(control, ensure_ascii=False))
