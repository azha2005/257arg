"""Diputados nacionales por provincia, 1862-1870: escrutinios de las juntas en los expedientes de la HCDN (relevamiento 1809-1870,
hcdn_diputados_1862_1870_escrutinios.csv y hcdn_diputados_1862_1868_extra.csv), más Entre Ríos y La Rioja 1870 por departamento.

Voto por nombres (varios diputados por provincia, sin listas ni partidos): el color es cuántos votaron al menos (los votos del
propietario más votado, porque cada boleta nombraba a cada candidato una sola vez). Selector de año. Pedido del usuario (26-nov-2026).

    "C:/Users/JC/Desktop/Escritorio 26/mosaic_python-main/.venv/Scripts/python.exe" mapas/mapa1862_1870dip/build_1862_1870dip.py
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

REL = ROOT / 'transcripciones/1809_1870_relevamiento/06_1862_1870'
FILAS = geo.leer_csv(REL / 'hcdn_diputados_1862_1870_escrutinios.csv') + geo.leer_csv(REL / 'hcdn_diputados_1862_1868_extra.csv')
COD = {'06': 'Buenos Aires', '10': 'Catamarca', '14': 'Córdoba', '18': 'Corrientes', '30': 'Entre Ríos', '38': 'Jujuy', '46': 'La Rioja',
       '50': 'Mendoza', '66': 'Salta', '70': 'San Juan', '74': 'San Luis', '82': 'Santa Fe', '86': 'Santiago del Estero', '90': 'Tucumán'}
TERR = {'22': 'Chaco', '26': 'Chubut', '34': 'Formosa', '42': 'La Pampa', '54': 'Misiones', '94': 'Tierra del Fuego y Malvinas', '99': 'Patagonia'}
PNORM = {geo.norm(v): v for v in COD.values()}

# elecciones por año y provincia
E = {}
for r in FILAS:
    anio = r['fecha'][:4]
    prov = PNORM[geo.norm(r['provincia'])]
    nom = r['lista_o_candidato']
    m = re.search(r'\((Propietario|Suplente)\)', nom)
    rol = m.group(1) if m else ''
    nom = re.sub(r'\s*\((Propietario|Suplente)\)', '', nom)
    e = E.setdefault(anio, {}).setdefault(prov, {}).setdefault((r['eleccion'], r['fecha']), dict(c=[], sub=[], obs=set()))
    v = int(r['votos_num']) if r['votos_num'] else None
    if r['tipo_unidad'] in ('provincia',):
        e['c'].append((nom, rol, v))
    else:
        e['sub'].append((r['unidad_territorial'], nom, rol, v))
    if r['observaciones']:
        e['obs'].add(r['observaciones'].split(';')[0])
# Entre Ríos y La Rioja 1870, de sus cuadros por departamento (atlas 1870er y 1870lr)
ER = geo.leer_csv(REL / 'entre_rios_1870_schmit.csv')
LR = geo.leer_csv(REL / 'la_rioja_1870_deptos_hcdn.csv')
E['1870']['Entre Ríos'] = {('Diputados Nacionales 1870', '1870'): dict(
    c=[(r['lista_o_candidato'], '', int(r['votos_num'])) for r in ER if r['eleccion'] == 'Diputados Nacionales 1870' and r['tipo_unidad'] == 'provincia'
       and r['tipo_cifra'] == 'total_impreso' and r['votos_num'] and r['lista_o_candidato'] != 'Otros'] + [('Otros (8 nombres)', '', 25)],
    sub=[], obs={'Schmit, cuadros 2 y 3 (AHPER); ver atlas_1870er'})}
E['1870']['La Rioja'] = {('Diputados Nacionales 1870', '1870-01-01'): dict(
    c=[(r['lista_o_candidato'], '', int(r['votos_num'])) for r in LR if r['tipo_unidad'] == 'provincia'], sub=[], obs={'Acta 6-D-1870; ver atlas_1870lr'})}
ANIOS = sorted(E)


def principal(elecs):
    """La elección que pinta el mapa: no anulada ni reemplazo si la hay; la de más votos."""
    ks = sorted(elecs, key=lambda k: (('anulada' in k[0]) * 2 + ('reemplazo' in k[0]), -max((v or 0) for _n, _r, v in elecs[k]['c'] or [('', '', 0)])))
    return ks[0]


g = geo.provincias()
GEO = {c: g[c] for c in COD if c != '06'}
GEO['06'] = unary_union([g['06'], g['02']]).buffer(0)
U = [dict(n=COD[c], k='provincia', p=COD[c], geom=GEO[c]) for c in sorted(COD, key=lambda c: COD[c])]
U += [dict(n=TERR[c], k='territorio', p=TERR[c], geom=g[c]) for c in sorted(TERR)]
CORT = [300, 600, 1000, 2000, 3000, 5000]
COL = ph.rampa('#5a3e85', 7, .28)
pat = ph.Patrones()
ANUL = pat.rayado('h_anul', ph.BEIGE, '#b9a77d', 6, 1.4)
CAND = {'X': dict(n='Votantes, al menos', sub='', base='#5a3e85', logo='')}
MODES, CONTROL = [], {}
for a in ANIOS:
    units, side, ctl = [], [], {}
    for u in U:
        if u['k'] == 'territorio':
            units.append(dict(fill=ph.GRIS, note='Territorio sin elección de diputados nacionales.'))
            continue
        el = E[a].get(u['n'])
        if not el:
            units.append(dict(fill=ph.BEIGE, note=f'El relevamiento no trae escrutinio de diputados de {u["n"]} en {a}. Sin dato.'))
            continue
        k = principal(el)
        e = el[k]
        prop = [x for x in e['c'] if x[1] != 'Suplente'] or e['c']
        mx = max(v for _n, _r, v in prop if v is not None)
        secs = []
        for kk in [k] + [x for x in el if x != k]:
            ee = el[kk]
            filas = [[n + (f' ({r.lower()})' if r else ''), ph.fmt(v) if v is not None else 's/d'] for n, r, v in sorted(ee['c'], key=lambda x: (x[1] == 'Suplente', -(x[2] or 0)))]
            filas += [[f'{t}: {n}', ph.fmt(v)] for t, n, _r, v in ee['sub']]
            secs.append(dict(title=f'{kk[0]} · {kk[1]}' + ('' if kk == k else ' (no pinta el mapa)'), rows=filas[:24]))
        anul = 'anulada' in k[0]
        rec = dict(fill=ANUL if anul else ph.coropleta(mx, CORT, COL), metrics=[['Votos del más votado', ph.fmt(mx)], ['Nombres', str(len(e['c']))]],
                   sections=secs, note=('; '.join(sorted(e['obs'])) + '. ' if e['obs'] else '') + 'Voto por nombres, sin listas: el color es el piso de votantes.')
        units.append(rec)
        side.append([rec['fill'] if not anul else '#b9a77d', u['n'] + (' (anulada)' if anul else ''), ph.fmt(mx), None])
        ctl[u['n']] = dict(eleccion=list(k), mas_votado=mx, otras=[list(x) for x in el if x != k])
    mxs = [int(s[2].replace('.', '')) for s in side]
    for s, m in zip(side, mxs):
        s[3] = m / max(mxs)
    side.sort(key=lambda s: -int(s[2].replace('.', '')))
    NAT = ph.national([('X', sum(mxs))], metrics=[['Provincias con escrutinio', str(len(side))]],
                      slices=[dict(code='X', v=int(s[2].replace('.', '')), fill=s[0]) for s in side])
    PROV = {u['n']: dict(fill='#888') for u in U}
    MODES.append(dict(id=f'y{a}', tile=a, opcion=a, year=a, subtitle='Escrutinios HCDN · por provincia', units=units, national=NAT, prov=PROV,
                      note=(f'Diputados nacionales, {a}: escrutinios de las juntas provinciales en los expedientes de la Cámara de Diputados '
                            '(relevamiento 1809-1870); Entre Ríos y La Rioja 1870 de sus cuadros por departamento. Se votaba por nombres, '
                            'varios diputados por provincia, sin listas: el color es el piso de votantes (votos del propietario más votado). '
                            'Si hay varias elecciones en el año, pinta la no anulada con más votos y las demás van en la ficha. Beige: sin '
                            'escrutinio en el relevamiento; rayado: solo hay una elección anulada. Geometría: provincias del censo de 1869.'),
                      legend=dict(title='Votantes, al menos (propietario más votado)', bars=False,
                                  stops=[[c, l] for c, l in zip(COL, ['-300', '300', '600', '1.000', '2.000', '3.000', '+5.000'])],
                                  keys=[[ANUL, 'Solo una elección anulada'], [ph.BEIGE, 'Sin escrutinio en el relevamiento'], [ph.GRIS, 'Territorio nacional']]),
                      pie1='Piso de votantes por provincia', pie2='(suma de los más votados)', side=dict(title=f'Provincias con escrutinio, {a}', sub='votos del más votado', rows=side, rh=22)))
    CONTROL[a] = ctl
res = ph.construir(HERE, 'atlas_1862_1870dip', titulo_pagina='Diputados nacionales por provincia, 1862-1870', title='Diputados nacionales por provincia,',
                   year=ANIOS[0], unidades=U, modos=MODES, cand=CAND, encuadre=unary_union([GEO[c] for c in GEO] + [g['99'], g['94']]).bounds, patrones=pat,
                   selector='Año', buscar='Buscar provincia…', todas='Todo el país')
(HERE / 'CONTROL_1862_1870dip.json').write_text(json.dumps(dict(anios=ANIOS, por_anio=CONTROL, poster=dict(res, estados=None)), ensure_ascii=False, indent=1), encoding='utf-8')
print(ANIOS, {a: len(c) for a, c in CONTROL.items()}, res['html_kb'])
