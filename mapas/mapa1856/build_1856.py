"""Ciudad de Buenos Aires, representantes provinciales del 30 de marzo de 1856, por parroquia (El Nacional, cuadro del 3 de abril).

Lista Blanca (la de Eduardo Costa) contra Lista Amarilla (la de Joaquín Hornos). Pedido del usuario (26-nov-2026).

    "C:/Users/JC/Desktop/Escritorio 26/mosaic_python-main/.venv/Scripts/python.exe" mapas/mapa1856/build_1856.py
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / 'comun'))
import geo1869 as geo
import poster_historico as ph

CSV = ROOT / 'transcripciones/1809_1870_relevamiento/04_1852_1861_ba/el_nacional_1856_ba.csv'
FILAS = geo.leer_csv(CSV)
# Parroquia impresa -> parroquia de 1864. Colegio = Catedral al Sud (iglesia de San Ignacio, del Colegio: transcripciones/1829/
# genealogia_1864_1829.csv); Catedral = Catedral al Norte; Santa Lucía = Barracas al Norte (estimado: es la única parroquia de 1864
# sin otra correspondencia, y Santa Lucía es la iglesia de Barracas).
PARR = {'Colegio (Catedral al Norte / Sud)': ('Catedral Al Sur', 'Colegio = Catedral al Sud (San Ignacio), genealogía de 1829'),
        'Catedral': ('Catedral Al Norte', 'la iglesia matriz'), 'Santa Lucía': ('Barracas Al Norte', 'estimado: Santa Lucía de Barracas'),
        'San Nicolás': ('San Nicolas', ''), 'Concepción': ('Concepcion', '')}
BL, AM = 'BL', 'AM'
CAND = {BL: dict(n='Lista Blanca', sub='Encabezada por Eduardo Costa', base='#4f6d8f', logo=''),
        AM: dict(n='Lista Amarilla', sub='Encabezada por Joaquín Hornos', base='#d19a00', logo='')}
COD = {'Lista Blanca (ref. Eduardo Costa)': BL, 'Lista Amarilla (ref. Joaquín Hornos)': AM}

par = geo.parroquias('1864')
D, SUB = {}, {}
for r in FILAS:
    if r['eleccion'] != 'Representantes Provinciales (Ciudad por parroquia) 1856':
        continue
    c = COD[r['lista_o_candidato']]
    if r['tipo_unidad'] == 'subtotal_ciudad':
        SUB[(r['unidad_territorial'][:12], c)] = int(r['votos_num'])
        continue
    nom = r['unidad_territorial']
    k, crit = PARR.get(nom, (nom, ''))
    assert k in par, nom
    d = D.setdefault(k, dict(fuente=nom, crit=crit, v={}, obs=r['observaciones']))
    if r['tipo_cifra'] == 'sin_dato':
        d['sin'] = True
    else:
        d['v'][c] = int(r['votos_num'])
    d['viciada'] = 'interrumpida' in r['observaciones']
assert set(D) == set(par), set(par) ^ set(D)
reg = [k for k, d in D.items() if d['v'] and not d['viciada']]
vic = [k for k, d in D.items() if d['v'] and d['viciada']]
assert len(reg) == 7 and len(vic) == 4
S = {g: {c: sum(D[k]['v'][c] for k in ks) for c in CAND} for g, ks in (('reg', reg), ('vic', vic))}
assert S['vic'] == {BL: 769, AM: 98}
# Subtotal impreso de las regulares: 933 y 1.224, con Balvanera invertida (267 blanca, 194 amarilla). La fila de Balvanera ya va
# rectificada (El Nacional del 4 de abril): las filas suman 860 y 1.297.
assert SUB[('Subtotal 7 p', BL)] == 933 and SUB[('Subtotal 7 p', AM)] == 1224
assert S['reg'] == {BL: 860, AM: 1297}
CIUDAD = {}
for r in FILAS:
    if r['eleccion'] in ('Representantes Provinciales (Ciudad) 1856', 'Senadores Provinciales (Ciudad) 1856'):
        CIUDAD.setdefault(r['eleccion'].split()[0], []).append((r['lista_o_candidato'].replace('Sr. D. ', ''), int(r['votos_num']), r['observaciones']))

ORDEN = sorted(par, key=lambda k: geo.bonito(k))
NOM = {k: geo.bonito(k) for k in ORDEN}
U = [dict(n=NOM[k], k='parroquia', p='Ciudad de Buenos Aires', geom=par[k]) for k in ORDEN]
pat = ph.Patrones()
BINS = [55, 60, 70, 80, 90, 95]
VIC = {c: {} for c in CAND}


def viciada_fill(c, q):
    i = ph.bin_of(q, BINS)
    return pat.rayado(f'h_vic_{c}_{i}', ph.shade(CAND[c]['base'], i), 'rgba(255,255,255,.8)', 7, 1.5)


EXCL = pat.rayado('h_excl', '#d9d9d9', '#ffffff', 6, 1.4)
units_tod, units_reg = [], []
for k in ORDEN:
    d = D[k]
    nota = (f"Impreso «{d['fuente']}» ({d['crit']}). " if d['crit'] else '') + d['obs'] + '.'
    if d.get('sin'):
        rec = dict(fill=ph.BEIGE, note=nota + ' El cuadro trae comillas y guiones, sin cifras.')
        units_tod.append(rec)
        units_reg.append(rec)
        continue
    v = d['v']
    T = sum(v.values())
    w = max(v, key=v.get)
    q = 100 * v[w] / T
    rec = dict(w=w, q=round(q, 2), lines=ph.lineas(v), metrics=[['Votos', ph.fmt(T)], ['Diferencia', ph.fmt(abs(v[BL] - v[AM]))]], note=nota)
    if d['viciada']:
        units_tod.append(dict(rec, fill=viciada_fill(w, q), note=nota + ' El Nacional la da por mesa interrumpida o viciada.'))
        units_reg.append(dict(fill=EXCL, lines=rec['lines'], metrics=rec['metrics'], note=nota + ' Excluida en esta vista.'))
    else:
        units_tod.append(rec)
        units_reg.append(rec)

N_TOD = ph.national([(BL, S['reg'][BL] + S['vic'][BL]), (AM, S['reg'][AM] + S['vic'][AM])],
                    metrics=[['Mesas', '11 de 12'], ['Regulares', '7'], ['Interrumpidas', '4']])
N_REG = ph.national([(BL, S['reg'][BL]), (AM, S['reg'][AM])], metrics=[['Mesas regulares', '7'], ['Blanca', '860'], ['Amarilla', '1.297']])
PROV_T = {'Ciudad de Buenos Aires': dict(lines=[[c['code'], c['votes'], c['pct']] for c in N_TOD['cands']], w=N_TOD['cands'][0]['code'],
                                         q=N_TOD['cands'][0]['pct'], metrics=N_TOD['metrics'], note='Once mesas con cifras.')}
PROV_R = {'Ciudad de Buenos Aires': dict(lines=[[c['code'], c['votes'], c['pct']] for c in N_REG['cands']], w=AM, q=N_REG['cands'][0]['pct'],
                                         metrics=N_REG['metrics'], note='Siete mesas regulares (subtotal impreso 933 y 1.224, con Balvanera invertida).')}
rep = CIUDAD['Representantes']
SIDE = dict(title='Representantes de la ciudad', sub='votos en toda la ciudad (12 bancas)', rh=21,
            rows=[[('#4f6d8f' if 'blanca' in o.lower() else '#d19a00' if 'amarilla' in o.lower() else ('#616161' if 'No electo' not in o else '#b5b5b5')),
                   n + ('' if 'No electo' not in o else ' (no electo)'), ph.fmt(v), v / 2698] for n, v, o in rep])
NOTA = ('Ciudad de Buenos Aires, representantes provinciales del 30 de marzo de 1856. El Nacional, cuadro del 3 de abril (rectificado el 4 '
        'para Balvanera, N° 1170). Lista Blanca (Eduardo Costa) contra Lista Amarilla (Joaquín Hornos). Siete mesas regulares (860 a 1.297 '
        'con Balvanera rectificada; el subtotal impreso, 933 a 1.224, la lleva invertida) y cuatro que El Nacional da por interrumpidas o '
        'viciadas (769 a 98): rayadas en «Todas» y excluidas en «Regulares». Catedral sin cifras: beige. Las dos listas compartían '
        'candidatos: el total de la ciudad por candidato va al costado. Geometría: parroquias de 1864 (reconstrucción aproximada del '
        'proyecto sobre la lámina municipal); Colegio es Catedral al Sud y Santa Lucía se toma por Barracas al Norte.')
MODES = [
    dict(id='tod', tile='TODAS', subtitle='El Nacional · 3 abr. 1856', note=NOTA, units=units_tod, national=N_TOD, prov=PROV_T,
         legend=dict(keys=[[ph.BEIGE, 'Catedral: sin cifras'], [next(u['fill'] for u in units_tod if 'h_vic' in u.get('fill', '')), 'Rayado: mesa interrumpida o viciada']]),
         pie1='Votos por lista', pie2='Once mesas', side=SIDE),
    dict(id='reg', tile='REG.', subtitle='Solo las mesas regulares', note=NOTA, units=units_reg, national=N_REG, prov=PROV_R,
         legend=dict(keys=[[EXCL, 'Mesa interrumpida (excluida)'], [ph.BEIGE, 'Catedral: sin cifras']]),
         pie1='Votos por lista', pie2='Siete mesas regulares', side=SIDE),
]
ETQ = [(NOM[k].replace(' al ', '\nal '), par[k].representative_point().x, par[k].representative_point().y, 21, 'sl') for k in ORDEN]
res = ph.construir(HERE, 'atlas_1856', titulo_pagina='Ciudad de Buenos Aires, representantes de 1856', title='Representantes de la Ciudad de Buenos Aires de',
                   year='1856', unidades=U, modos=MODES, cand=CAND, etiquetas=ETQ, patrones=pat, bins=BINS,
                   bin_labels=['50%', '55%', '60%', '70%', '80%', '90%', '+95%'], labels=dict(results='Resultados · tono: % de la mesa'),
                   buscar='Buscar parroquia…', todas='Toda la ciudad',
                   # guiño pedido por el usuario: la caja del año lleva la bandera del Estado de Buenos Aires (1852-1861)
                   bandera=dict(png=ROOT / 'logos/Bandera_Estado_de_Buenos_Aires_1852-1861.png',
                                titulo='Bandera del Estado de Buenos Aires, 1852-1861 (Commons, Samhanin, CC BY-SA 3.0)'))
control = dict(fuente=str(CSV.relative_to(ROOT)), regulares=reg, interrumpidas=vic, suma_regulares=S['reg'], suma_interrumpidas=S['vic'],
               subtotal_impreso_regulares={BL: 933, AM: 1224}, sin_cifras=[k for k, d in D.items() if d.get('sin')],
               ganan={m['id']: {c: sum(1 for u in m['units'] if u.get('w') == c) for c in CAND} for m in MODES}, poster=res)
(HERE / 'CONTROL_1856.json').write_text(json.dumps(control, ensure_ascii=False, indent=1), encoding='utf-8')
print(json.dumps(control, ensure_ascii=False))
