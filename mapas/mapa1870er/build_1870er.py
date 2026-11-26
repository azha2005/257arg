"""Entre Ríos, diputados nacionales de 1870, por departamento (Schmit, cuadros 2 y 3, del AHPER).

Pedido del usuario (26-nov-2026): mapear el relevamiento 1809-1870 en el estilo del póster de 1827.

    "C:/Users/JC/Desktop/Escritorio 26/mosaic_python-main/.venv/Scripts/python.exe" mapas/mapa1870er/build_1870er.py
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / 'comun'))
import geo1869 as geo
import poster_historico as ph

CSV = ROOT / 'transcripciones/1809_1870_relevamiento/06_1862_1870/entre_rios_1870_schmit.csv'
FILAS = [r for r in geo.leer_csv(CSV) if r['eleccion'] == 'Diputados Nacionales 1870']
ALIAS = {'rosariodeltala': 'Tala'}   # el SHP de 1869 lo llama Tala; Schmit imprime «R TALA»

URQ, OCA, OTR = 'URQ', 'OCA', 'OTR'
CAND = {URQ: dict(n='Justo José de Urquiza', sub='Diputado nacional', base='#c8102e', logo=''),
        OCA: dict(n='Eusebio Ocampo', sub='Diputado nacional', base='#1c3f94', logo=''),
        OTR: dict(n='Otros', sub='Ocho nombres, 25 votos', base='#8f8f8f', logo='')}
NOMBRE = {'J. C. Urquiza': URQ, 'E. Ocampo': OCA, 'Otros': OTR}

dep = geo.deptos('30')
idx = {geo.norm(k): k for k in dep}
D = {}
for r in FILAS:
    if r['tipo_unidad'] != 'departamento':
        continue
    k = geo.norm(r['unidad_territorial'])
    k = ALIAS.get(k, idx.get(k))
    assert k in dep, r['unidad_territorial']
    d = D.setdefault(k, dict(nombre_fuente=r['unidad_territorial'], v={}, obs=r['observaciones']))
    if r['lista_o_candidato'] == 'Registro Cívico':
        d['rc'] = int(r['votantes_num'])
        d['ciud'] = int(r['observaciones'].split('CIUD.=')[1].split(';')[0])
        d['por'] = r['observaciones'].split('POR% ')[1].split(',')[0:2]
    elif r['lista_o_candidato'] == 'Total votantes':
        d['vot'] = int(r['votantes_num'])
    else:
        d['v'][NOMBRE[r['lista_o_candidato']]] = int(r['votos_num'])
TOT = {r['lista_o_candidato']: int(r['votos_num'] or r['votantes_num']) for r in FILAS if r['tipo_unidad'] == 'provincia' and r['tipo_cifra'] == 'total_impreso'}
OTROS = [(r['lista_o_candidato'], int(r['votos_num'])) for r in FILAS if r['unidad_territorial'].startswith('Entre Ríos (nota')]

# controles contra los totales impresos
for c, n in ((URQ, 'J. C. Urquiza'), (OCA, 'E. Ocampo'), (OTR, 'Otros')):
    assert sum(d['v'][c] for d in D.values()) == TOT[n], c
assert sum(d['vot'] for d in D.values()) == TOT['Total votantes'] == 4632
assert sum(v for _, v in OTROS) == TOT['Otros'] == 25
for k, d in D.items():
    assert sum(d['v'].values()) == d['vot'], k
suma_rc = sum(d['rc'] for d in D.values())          # 10.870 contra 10.890 impreso
sin_dato = sorted(set(dep) - set(D))                 # Nogoyá: falta en los cuadros 2 y 3

ORDEN = sorted(dep, key=lambda k: (k in sin_dato, k))
NOM = {k: (D[k]['nombre_fuente'] if k in D else geo.bonito(k)) for k in ORDEN}
U = [dict(n=NOM[k], k='departamento', p='Entre Ríos', geom=dep[k]) for k in ORDEN]
pat = ph.Patrones()
INCONS = '#cfcfcf'


def rec_sin(k):
    return dict(fill=ph.BEIGE, note='Nogoyá no figura en los cuadros 2 y 3 de Schmit (13 departamentos publicados). Sin dato, no se imputa.')


def metr(d):
    return [['Registro Cívico', ph.fmt(d['rc'])], ['Votantes', ph.fmt(d['vot'])], ['Ciudadanos', ph.fmt(d['ciud'])]]


def nota_dep(k, d):
    t = f"El SHP de 1869 lo llama {k}" if geo.norm(d['nombre_fuente']) != geo.norm(k) else ''
    imp = ', '.join(x.strip() for x in d['por'])
    t += (('. ' if t else '') + f'Porcentajes impresos (cuadro 2): {imp}.')
    if d['vot'] > d['rc']:
        t += f' Votantes ({d["vot"]}) más que inscriptos ({d["rc"]}) en el cuadro: padrón inconsistente.'
    return t


units_gan, units_par, units_reg = [], [], []
PAR_CORTES = [20, 30, 40, 50, 60, 70]
PAR_COL = ph.rampa('#5b3f99', 7)
REG_CORTES = [20, 30, 40, 50, 60, 70]
REG_COL = ph.rampa('#2e7d6b', 7)
for k in ORDEN:
    if k in sin_dato:
        for L in (units_gan, units_par, units_reg):
            L.append(rec_sin(k))
        continue
    d = D[k]
    w = max(d['v'], key=d['v'].get)
    q = 100 * d['v'][w] / d['vot']
    ln = ph.lineas(d['v'])
    units_gan.append(dict(w=w, q=round(q, 2), lines=ln, metrics=metr(d), note=nota_dep(k, d)))
    p = 100 * d['vot'] / d['rc']
    if d['vot'] > d['rc']:
        units_par.append(dict(fill=INCONS, lines=ln, metrics=metr(d), qtxt='', note=nota_dep(k, d)))
    else:
        units_par.append(dict(fill=ph.coropleta(p, PAR_CORTES, PAR_COL), lines=ln,
                              metrics=metr(d) + [['Participación', ph.pct(p) + ' %']], note=nota_dep(k, d)))
    r = 100 * d['rc'] / d['ciud']
    units_reg.append(dict(fill=ph.coropleta(r, REG_CORTES, REG_COL), lines=ln,
                          metrics=metr(d) + [['Inscriptos', ph.pct(r) + ' %']], note=nota_dep(k, d)))

partp = round(100 * TOT['Total votantes'] / 10890, 2)
NAT = ph.national([(URQ, TOT['J. C. Urquiza']), (OCA, TOT['E. Ocampo']), (OTR, TOT['Otros'])], partp=partp,
                  metrics=[['Votantes', ph.fmt(4632)], ['Registro Cívico', '10.890'], ['Participación', '42,5 %']])
PROV = {'Entre Ríos': dict(w=URQ, q=NAT['cands'][0]['pct'], lines=[[c['code'], c['votes'], c['pct']] for c in NAT['cands']],
                           metrics=NAT['metrics'], note='Totales impresos de Schmit (cuadros 2 y 3); las filas suman exacto.')}
SIDE = dict(title='Otros: 25 votos', sub='nota al pie del cuadro 3', rows=[['#8f8f8f', n, str(v), v / 7] for n, v in sorted(OTROS, key=lambda x: -x[1])])
NOTA = ('Diputados nacionales de Entre Ríos, 1870. Schmit, «Entre Ríos, década de 1860» (historiapolitica.com), cuadros 2 y 3, '
        'del Archivo Histórico de la Provincia (AHPER). 13 departamentos; Nogoyá no figura y queda en beige. Totales impresos: '
        'Urquiza 3.626, Ocampo 981, otros 25, votantes 4.632 (las filas suman exacto); Registro Cívico impreso 10.890 (las filas suman '
        f'{ph.fmt(suma_rc)}). Geometría: departamentos del censo de 1869 (Rodríguez y De Grande, CEUR-CONICET, CC BY 2.5 AR).')
KEYS_G = [[ph.BEIGE, 'Sin dato (Nogoyá)']]
MODES = [
    dict(id='gan', tile='GANÓ', subtitle='Schmit · deptos. de 1869', note=NOTA, units=units_gan, national=NAT, prov=PROV,
         legend=dict(keys=KEYS_G), pie1='Votos por candidato', pie2='Anillo: votantes sobre el Registro Cívico', side=SIDE),
    dict(id='par', tile='PART.', subtitle='Votantes / Registro Cívico', note=NOTA, units=units_par, national=NAT, prov=PROV,
         legend=dict(title='Votantes sobre inscriptos', bars=False,
                     stops=[[c, l] for c, l in zip(PAR_COL, ['-20%', '20%', '30%', '40%', '50%', '60%', '+70%'])],
                     keys=[[INCONS, 'Padrón inconsistente (más votantes que inscriptos)'], *KEYS_G]),
         pie1='Votos por candidato', pie2='Anillo: votantes sobre el Registro Cívico', side=SIDE),
    dict(id='reg', tile='REG.', subtitle='Inscriptos / ciudadanos', note=NOTA, units=units_reg, national=NAT, prov=PROV,
         legend=dict(title='Registro Cívico sobre ciudadanos', bars=False,
                     stops=[[c, l] for c, l in zip(REG_COL, ['-20%', '20%', '30%', '40%', '50%', '60%', '+70%'])], keys=KEYS_G),
         pie1='Votos por candidato', pie2='Anillo: votantes sobre el Registro Cívico', side=SIDE),
]
ETQ = []
for k in ORDEN:
    c = dep[k].representative_point()
    ETQ.append((NOM[k], c.x, c.y, 20, 'sl'))

res = ph.construir(HERE, 'atlas_1870er', titulo_pagina='Entre Ríos, diputados nacionales de 1870', title='Diputados nacionales por Entre Ríos de',
                   year='1870', unidades=U, modos=MODES, cand=CAND, etiquetas=ETQ, patrones=pat,
                   bins=[70, 80, 90, 95, 98, 100], bin_labels=['-70%', '70%', '80%', '90%', '95%', '98%', '100%'],
                   labels=dict(results='Resultados · tono: % de los votantes'), buscar='Buscar departamento…', todas='Toda la provincia')
control = dict(fuente=str(CSV.relative_to(ROOT)), departamentos_con_dato=len(D), sin_dato=sin_dato,
               totales=dict(urquiza=TOT['J. C. Urquiza'], ocampo=TOT['E. Ocampo'], otros=TOT['Otros'], votantes=4632),
               registro_civico=dict(impreso=10890, suma_filas=suma_rc),
               padron_inconsistente=[k for k, d in D.items() if d['vot'] > d['rc']],
               ganan={c: sum(1 for u in units_gan if u.get('w') == c) for c in CAND}, poster=res)
(HERE / 'CONTROL_1870er.json').write_text(json.dumps(control, ensure_ascii=False, indent=1), encoding='utf-8')
print(json.dumps(control, ensure_ascii=False))
