"""Buenos Aires, renovación de la Sala de Representantes del 8 de septiembre de 1853, por sección electoral.

Campaña: actas de las mesas centrales publicadas por La Tribuna (la_tribuna_185309_sep_ba.csv del relevamiento 1809-1870). Ciudad:
los doce electos de la Lista del Pueblo (transcripciones/1853/ciudad_1853.csv) y los no electos del acta. En la campaña no hay
listas: el mapa muestra qué parte de los votos se llevó el electo de cada sección, sin asignar bandos. Pedido del usuario (26-nov-2026).

    "C:/Users/JC/Desktop/Escritorio 26/mosaic_python-main/.venv/Scripts/python.exe" mapas/mapa1853/build_1853.py
"""
import csv
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / 'comun'))
import geo1869 as geo
import poster_historico as ph

CSV = ROOT / 'transcripciones/1809_1870_relevamiento/04_1852_1861_ba/la_tribuna_185309_sep_ba.csv'
FILAS = geo.leer_csv(CSV)
CIU = geo.leer_csv(ROOT / 'transcripciones/1853/ciudad_1853.csv')
RENOV = geo.leer_csv(ROOT / 'transcripciones/1853/renovacion_1853.csv')
ROM = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII', 'XIII', 'XIV']

# Partidos de cada sección. Fuente principal: los encabezados de las actas en La Tribuna. Las secciones 8.ª y 11.ª (sin acta en el
# diario) y los partidos que el acta no nombra salen de la columna de secciones de Galimberti (cuadro 8, elección de 1853).
SECC = {1: (['Flores', 'Morón', 'Matanza'], 'La Tribuna'), 2: (['San Isidro', 'San Fernando', 'Conchas', 'Belgrano'], 'La Tribuna (Belgrano: Galimberti)'),
        3: (['Quilmes', 'San Vicente', 'Cañuelas', 'Barracas al Sud'], 'La Tribuna'), 4: (['Ensenada', 'Magdalena'], 'La Tribuna'),
        5: (['Villa de Luján', 'Guardia de Luján', 'Chivilcoy', 'Bragado'], 'La Tribuna (Galimberti pone Bragado en la 9.ª)'),
        6: (['Pilar', 'Capilla del Señor', 'Zárate'], 'La Tribuna (Zárate: Galimberti)'),
        7: (['San Antonio de Areco', 'Fortín de Areco', 'San Andrés de Giles'], 'La Tribuna'),
        8: (['Chascomús', 'Ranchos'], 'Galimberti, cuadro 8'), 9: (['Lobos', 'Monte', 'Navarro', 'Saladillo', 'Mulitas'], 'La Tribuna'),
        10: (['San Nicolás de los Arroyos', 'San Pedro', 'Baradero'], 'La Tribuna'),
        11: (['Arrecifes', 'Salto', 'Pergamino', 'Rojas', 'Junín'], 'Galimberti, cuadro 8'),
        12: (['Dolores', 'Pila', 'Tordillo', 'Ajó', 'Tuyú', 'Mar Chiquita', 'Lobería', 'Vecino', 'Chapaleofú', 'Azul', 'Tapalqué', 'Las Flores',
              'Monsalvo', 'Tandil'], 'La Tribuna (Monsalvo y Tandil: Galimberti)'),
        13: (['Patagones'], 'Galimberti'), 14: (['Bahía Blanca'], 'Galimberti')}

ba, _ = geo.buenos_aires()
ASIG, CRIT, SIN_POL = {}, [], []
for n, (ps, fte) in SECC.items():
    for p in ps:
        shp, crit = geo.partido_1869(p, ba)
        if shp is None:
            SIN_POL.append((n, p))
            continue
        ASIG[shp] = f'Sección {n}.ª'
        CRIT.append(dict(seccion=n, partido_fuente=p, partido_1869=shp, criterio=crit, fuente_seccion=fte))
with open(HERE / 'secciones_1853.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(CRIT[0]))
    w.writeheader()
    w.writerows(CRIT)

# votos por sección
V, BANCAS = {}, {}
for r in RENOV:
    if r['ambito'] == 'Campaña' and r['seccion']:
        BANCAS[int(r['seccion'])] = BANCAS.get(int(r['seccion']), 0) + int(r['a_elegir'])
for r in FILAS:
    m = re.match(r'Sección (\d+)ª', r['unidad_territorial'])
    if not m:
        continue
    n = int(m.group(1))
    d = V.setdefault(n, dict(c=[], sin=None))
    nom = re.sub(r'^(D\.|Dr\. D\.|Gral\. D\.|Cnel\. D\.)\s*', '', r['lista_o_candidato'])
    if r['tipo_cifra'] == 'solo_electo_sin_votos':
        d['sin'] = nom
    else:
        d['c'].append((nom, int(r['votos_num']), 'Proclamado' in r['observaciones'], r['observaciones']))
for n, d in V.items():
    if d['c']:
        assert sum(x[2] for x in d['c']) == BANCAS[n], (n, BANCAS[n])
assert sum(x[1] for x in V[10]['c']) == 1068

EL, OT, PU = 'EL', 'OT', 'PU'
CAND = {EL: dict(n='Votos a los electos', sub='En cada sección de campaña', base='#1f7a72', logo=''),
        OT: dict(n='Votos a otros candidatos', sub='Los no electos', base='#9e9e9e', logo=''),
        PU: dict(n='Lista del Pueblo', sub='Ciudad: los doce electos', base='#7b1e3a', logo='')}
# Partidos de 1869 creados después de 1853 dentro de la frontera: van a la sección con la que comparten más borde (estimación, como
# en 1827), rayados. Los que en 1853 quedaban fuera de la frontera (aproximado: fuertes y pueblos posteriores), en gris.
FUERA = ['Lincoln', 'Nueve de Julio', 'Arenales', 'Tres Arroyos', 'Necochea', 'Frontera', 'Frontera (costa)', 'Martin Garcia']
VEC = geo.vecindad(ASIG, ba, excluir=FUERA + ['Patagones', 'Bahia Blanca'])
U, CONT = geo.ba_unidades(ASIG, vecinos=VEC)
pat = ph.Patrones()
SINCIF = pat.rayado('h_sin', CAND[EL]['base'], 'rgba(255,255,255,.75)', 7, 1.6)
BINS = [55, 60, 70, 80, 90, 98]
units, side = [], []
tot = {EL: 0, OT: 0}
for u in U:
    if u['k'] == 'ciudad':
        ciu = [(r['candidato'], int(r['votos'])) for r in CIU]
        perd = [(re.sub(r'^(D\.|Dr\. D\.|Cnel\. D\.)\s*', '', r['lista_o_candidato']), int(r['votos_num'])) for r in FILAS if r['unidad_territorial'] == 'Ciudad de Buenos Aires']
        units.append(dict(fill=CAND[PU]['base'], w=PU, qtxt='12 de 12 bancas', metrics=[['Bancas', '12'], ['Votantes, al menos', ph.fmt(max(v for _, v in ciu))]],
                          sections=[dict(title='Electos (Lista del Pueblo)', rows=[[n, ph.fmt(v)] for n, v in ciu]),
                                    dict(title='No electos con votos en el acta', rows=[[n, ph.fmt(v)] for n, v in perd])],
                          note='Los doce electos son los de la Lista del Pueblo (difería de la de la Asociación setembrista en un nombre: Anchorena por Aneiros). '
                               'Votaron al menos 5.382. Sin votos por parroquia.'))
        continue
    if u['k'] == 'asignado por vecindad':
        units.append(dict(vecino=u['unidad']))
        continue
    if u['k'] != 'unidad de época':
        units.append(dict(fill=ph.GRIS, note='Partido del censo de 1869 sin correspondencia con los partidos que nombran las fuentes de 1853 '
                                              '(creado después, desmembrado de otro, o fuera de la frontera de entonces).'))
        continue
    n = int(re.search(r'\d+', u['n']).group())
    ps = ', '.join(geo.bonito(p) for p in u['partidos'])
    faltan = [p for m, p in SIN_POL if m == n]
    base_nota = f'Partidos de 1869: {ps}. Composición: {SECC[n][1]}.' + (f' Sin polígono en 1869: {", ".join(faltan)}.' if faltan else '')
    d = V.get(n)
    if n == 14:
        units.append(dict(fill=ph.GRIS2, note=base_nota + ' La 14.ª no elegía representante en esta renovación (decreto del 20 de agosto).'))
        continue
    if not d:
        units.append(dict(fill=ph.BEIGE, note=base_nota + ' Una banca vacante a elegir; no hay acta ni electo en las fuentes.'))
        continue
    if d['sin']:
        units.append(dict(fill=SINCIF, note=base_nota + f" Electo: {d['sin']} (decreto aprobatorio de la Sala, 22 de septiembre); acta con votos no hallada.",
                          sections=[dict(title='Electo', rows=[[d['sin'], 'sin cifras']])]))
        side.append(['#9e9e9e', f'{n}.ª · {d["sin"]}', 'sin cifras', None])
        continue
    T = sum(x[1] for x in d['c'])
    e = sum(x[1] for x in d['c'] if x[2])
    tot[EL] += e
    tot[OT] += T - e
    electos = [x for x in d['c'] if x[2]]
    q = 100 * e / T
    units.append(dict(w=EL, q=round(q, 2), qtxt=f"{ph.pct(q)} % para {' y '.join(x[0] for x in electos)}",
                      lines=[[EL, e, round(q, 2)], [OT, T - e, round(100 - q, 2)]],
                      metrics=[['Bancas', str(BANCAS[n])], ['Votos', ph.fmt(T)]],
                      sections=[dict(title='Votos por candidato (acta de la mesa central)', rows=[[x[0] + (' (electo)' if x[2] else ''), ph.fmt(x[1])] for x in d['c']])],
                      note=base_nota + ' ' + d['c'][0][3].split('.')[0] + '.' + (' Dos bancas: cada boleta llevaba dos nombres.' if BANCAS[n] == 2 else '')))
    quien = electos[0][0] if len(electos) == 1 else ' y '.join(x[0].split()[-1] for x in electos)
    side.append([ph.shade(CAND[EL]['base'], ph.bin_of(q, BINS)), f'{n}.ª · {quien}', ' y '.join(ph.fmt(x[1]) for x in electos), q / 100])

# los partidos asignados por vecindad copian la ficha de su sección, con rayado
por_nombre = {u['n']: r for u, r in zip(U, units)}
for i, (u, r) in enumerate(zip(U, units)):
    if 'vecino' in r:
        s = dict(por_nombre[r['vecino']])
        col = s['fill'] if s.get('fill') else ph.shade(CAND[s['w']]['base'], ph.bin_of(s['q'], BINS))
        if not col.startswith('url'):
            s['fill'] = pat.rayado('h_vec_' + col[1:], col, 'rgba(255,255,255,.6)', 6, 1.2, ang=-45)
        s['note'] = (f"Partido de 1869 que no existía en 1853: se lo pinta con la {r['vecino']}, con la que comparte más borde (estimación). "
                     + s.get('note', ''))
        units[i] = s
NAT = ph.national([(EL, tot[EL]), (OT, tot[OT])], metrics=[['Secciones con acta', '10 de 14'], ['Votos en la campaña', ph.fmt(sum(tot.values()))]])
PROV = {'Campaña': dict(w=EL, q=NAT['cands'][0]['pct'], lines=[[c['code'], c['votes'], c['pct']] for c in NAT['cands']], metrics=NAT['metrics'],
                        note='Suma de las diez actas de campaña publicadas por La Tribuna.')}
side.sort(key=lambda r: int(r[1].split('.')[0]))
NOTA = ('Renovación de la Sala de Representantes de Buenos Aires, 8 de septiembre de 1853 (26 bancas: 12 de la ciudad y 14 de la campaña). '
        'Campaña: actas de las mesas centrales en La Tribuna, 9 a 14 de septiembre; tono = parte de los votos de la sección que se llevó el '
        'electo (en la 1.ª, los dos electos). En la campaña no hay listas: no se asignan bandos. 8.ª (Mariano Acosta) y 11.ª (Matías Zapiola), '
        'electos sin cifras: rayadas. 13.ª, banca vacante sin acta: beige. 14.ª no elegía. Ciudad: los doce de la Lista del Pueblo. '
        'Composición de las secciones: actas de La Tribuna y Galimberti, cuadro 8; Chapaleofú no tiene polígono en 1869. Geometría: partidos '
        'del censo de 1869 (Rodríguez y De Grande, CEUR-CONICET, CC BY 2.5 AR); los partidos de 1869 creados después van, rayados, a la sección con la que comparten más borde (estimación, como en el atlas de 1827); en gris, los que quedaban fuera de la frontera de 1853 (aproximado).')
KEYS = [[SINCIF, 'Electo sin cifras publicadas (8.ª y 11.ª)'], *[[f, 'Rayado claro: partido posterior, asignado por vecindad'] for f in sorted({u['fill'] for u in units if 'h_vec' in str(u.get('fill'))})][:1], [ph.BEIGE, 'Banca vacante, sin acta (13.ª)'], [ph.GRIS2, 'No elegía (14.ª)'],
        [ph.GRIS, 'Fuera de la frontera de 1853 (aproximado)']]
MODES = [dict(id='gan', tile='SALA', subtitle='La Tribuna · 8 sep. 1853', note=NOTA, units=units, national=NAT, prov=PROV,
              legend=dict(keys=KEYS), pie1='Votos en las diez actas de campaña', pie2='', side=dict(title='Electos de la campaña', sub='votos del electo', rows=side))]

# encuadre: secciones con dato (sin Patagones ni Bahía Blanca, que quedan fuera del cuadro)
from shapely.ops import unary_union
caja = unary_union([u['geom'] for u in U if u['k'] in ('unidad de época', 'ciudad') and u['n'] not in ('Sección 13.ª', 'Sección 14.ª')])
ETQ = []
for u in U:
    if u['k'] == 'unidad de época' and u['n'] not in ('Sección 13.ª', 'Sección 14.ª'):
        c = u['geom'].representative_point()
        ETQ.append((u['n'].replace('Sección ', ''), c.x, c.y, 24, 'sl'))
ETQ += [('Ciudad', -58.43, -34.6, 17, 'slc')]
REC = [dict(label='Ciudad y alrededores', bbox=(-58.75, -34.75, -58.30, -34.40), f=[1460, 128, 440, 380], so=2.2)]
res = ph.construir(HERE, 'atlas_1853', titulo_pagina='Buenos Aires, Sala de Representantes de 1853', title='Sala de Representantes de Buenos Aires de',
                   year='1853', unidades=U, modos=MODES, cand=CAND, encuadre=caja, contorno=CONT, etiquetas=ETQ, recuadros=REC, patrones=pat,
                   bins=BINS, bin_labels=['-55%', '55%', '60%', '70%', '80%', '90%', '+98%'], labels=dict(results='Resultados · tono: % del electo'),
                   buscar='Buscar sección o partido…', todas='Toda la provincia')
control = dict(fuente=str(CSV.relative_to(ROOT)), secciones_con_acta=sorted(n for n, d in V.items() if d['c']),
               electos_sin_cifras={n: d['sin'] for n, d in V.items() if d['sin']}, sin_poligono_1869=SIN_POL,
               votos_campana=tot, asignados_por_vecindad=VEC, fuera_de_la_frontera=FUERA, partidos_sin_correspondencia=[u['n'] for u in U if u['k'].startswith('partido')], poster=res)
(HERE / 'CONTROL_1853.json').write_text(json.dumps(control, ensure_ascii=False, indent=1), encoding='utf-8')
print(json.dumps(control, ensure_ascii=False))
