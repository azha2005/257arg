"""Electores de presidente y vicepresidente, 2 de abril de 1916: filas por unidad para el atlas de entreguerras.

    python transcripciones/1916presi/datos_1916p.py      # controles de cierre

Fuentes (los supuestos pedidos por el usuario van en la reserva de cada fila):
- Capital Federal: La Prensa, 7 y 12 de abril de 1916, p. 11 (circunscripciones 1 a 14, «votos para las listas de electores»);
  circunscripciones 15 a 20: La Vanguardia, 13 y 14 de abril de 1916, p. 2 (capital_laprensa.csv); si faltara alguna, CD con la mayor como UCR.
- Buenos Aires: La Vanguardia, 21 de abril de 1922, p. 4 (borrador de mapas/mapa1916dip/ba16presi/), PR/PC/PS por partido.
- Salta: 41-P-1916 por colegio, incluida la complementaria de Rivadavia (apym_1916).
- Resto: prensa y actas por departamento (laprensa_departamentos.csv).
- Totales provinciales: tabla «Resultados por distrito» de la Wikipedia (wiki_provincias_1916.json, rev. 176409558).
"""
from pathlib import Path
import csv, json

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

# Wikipedia (rev. 176409558): fila de la tabla -> bloque del atlas. CON = Rojas-Serú (Concentración Conservadora);
# PDP = De la Torre-Carbó (PDP, Unión Provincial de Salta, Concentración Catamarqueña); DIS = UCR Disidente (Santa Fe).
NATIONAL = dict(art='Elecciones presidenciales de Argentina de 1916',
                blocs=dict(UCR=340802, CON=150245, PDP=121691, PS=66397, DIS=28116),
                otros=1107, positivos=708358, blancos=26256, dif=0, total=734614, inscriptos=1189254)
# Corrección de Capital Federal (14-dic-2026, pedido del usuario) con el acta de proclamación de la Junta Escrutadora
# (expediente 21-P-1916, pp. 6-7): el PDP no presentó lista de electores; los 13.617 de la tabla de la Wikipedia son de
# Carlos Ibarguren, candidato a diputado. La tabla omite la lista del Partido Socialista Argentino (760). Votantes de Capital
# con el mismo criterio de la tabla (suma de las listas, sin blancos): 115.259. Wikipedia: PDP 135.308, otros 347,
# positivos 721.215, votantes 747.471.
CORRECCION_PROV = {'Capital Federal': dict(PDP=None, otros=760, vot=61604 + 52895 + 760)}
assert sum(NATIONAL['blocs'].values()) + NATIONAL['otros'] == NATIONAL['positivos']
assert NATIONAL['positivos'] + NATIONAL['blancos'] == NATIONAL['total']

# Rótulo de cada lista en cada provincia (nombres de la fila de la Wikipedia; De la Torre en Corrientes, como la tabla, va al PDP)
LISTA = {
    'UCR': {None: 'Unión Cívica Radical'},
    'CON': {'Buenos Aires': 'Partido Conservador', 'La Rioja': 'Partido Conservador', 'Mendoza': 'Partido Popular',
            'San Luis': 'Partido Popular', 'Santiago del Estero': 'Unión Democrática', 'Corrientes': 'Partido Autonomista',
            'San Juan': 'Concentración Cívica', 'Jujuy': 'Partido Provincial'},
    'PDP': {None: 'Partido Demócrata Progresista', 'Salta': 'Unión Provincial', 'Catamarca': 'Concentración Catamarqueña',
            'Corrientes': 'Demócratas (lista De la Torre)'},
    'PS': {None: 'Partido Socialista'},
    'DIS': {None: 'UCR Disidente'},
    'OTR': {'Buenos Aires': 'Partido Socialista Argentino', 'Capital Federal': 'Partido Socialista Argentino'},
}


def lista(b, prov):
    d = LISTA[b]
    return d.get(prov, d.get(None, b))


def wiki_prov():
    """Totales provinciales de la Wikipedia: {prov: dict(P={rótulo: votos}, bloc={bloque: votos}, ins, vot, bla)}."""
    raw = json.loads((HERE / 'wiki_provincias_1916.json').read_text(encoding='utf-8'))
    out = {}
    for p, d in raw.items():
        if p == 'Total':
            continue
        d = {**d, **CORRECCION_PROV.get(p, {})}
        P, bloc = {}, {}
        for b in ('UCR', 'CON', 'PDP', 'PS'):
            if d[b]:
                P[lista(b, p)] = d[b]; bloc[b] = d[b]
        if d['otros']:
            b = 'DIS' if p == 'Santa Fe' else 'OTR'
            P[lista(b, p)] = d['otros']
            if b != 'OTR': bloc[b] = d['otros']
        out[p] = dict(P=P, bloc=bloc, ins=d['ins'], vot=d['vot'], bla=d['blancos'] or 0,
                      cierra=sum(P.values()) + (d['blancos'] or 0) == d['vot'])
    tot = {b: sum(v['bloc'].get(b, 0) for v in out.values()) for b in NATIONAL['blocs']}
    assert tot == NATIONAL['blocs'], tot
    return out


ABREV = {'La Prensa': 'LP', 'La Nación': 'LN', 'La Vanguardia': 'LV', 'La Época': 'LE', 'Diario Santa Fe': 'DSF', 'La Reacción': 'LR',
         'Actas de la Junta Escrutadora de La Rioja (expediente 9-D-1916 de la Cámara de Diputados)': 'Exp. 9-D',
         'Acta de la Junta Escrutadora de Mendoza (expediente 31-P-1916 de la Cámara de Diputados)': 'Exp. 31-P'}


def _row(prov, name, P, bloc, fuente, ins=None, vot=None, blancos=0, circ=None, reserva='', unresolved=False, page=''):
    return dict(prov=prov, name=name, circ=circ, P=P, bloc=bloc, ins=ins, vot=vot, blancos=blancos, nulos=0, page=page,
                book='', marks={}, fuente=fuente, reserva=reserva, unresolved=unresolved)


def capital():
    """Circunscripciones 1-20 de Capital Federal; La Nación 16-abr p. 11 y el acta de proclamación (21-P-1916, pp. 6-7) confirman que el PDP no presentó lista de electores (13.617 en Wiki corresponde a Carlos Ibarguren diputado)."""
    lp = list(csv.DictReader(open(HERE / 'capital_laprensa.csv', encoding='utf-8')))
    cd = {}
    for r in csv.DictReader(open(ROOT / 'datos/canton_ciudad/cd_largo.csv', encoding='utf-8-sig')):
        if r['n'] == '36':
            cd.setdefault(int(r['unidad_num']), {'unidad': r['unidad']})[r['columna']] = int(float(r['valor']))
    rows = []
    for r in lp:
        c = int(r['circ']); x = cd[c]
        rad, soc = int(r['radicales']), int(r['socialistas'])
        P = {lista('UCR', 'Capital Federal'): rad, lista('PS', 'Capital Federal'): soc}
        src = ((r['fuente'] if r['fuente'].startswith('La ') else 'La Prensa, ' + r['fuente']) + f': votos para las listas de electores, cómputo de la Junta Escrutadora. '
               f'Inscriptos (censo de 1914) y votantes: CD de Cantón y Jorrat, planilla 36; los votantes son los de la elección, no solo de electores. ')
        if r['nota']:
            src += r['nota'] + ' '
        rows.append(_row('Capital Federal', x['unidad'], P, {'UCR': rad, 'PS': soc}, src, x['INSCRIPTOS'], x['VOTANTES'], circ=c, page=r['fuente']))
    hechas = {int(r['circ']) for r in lp}
    for c in sorted(set(cd) - hechas):
        x = cd[c]; a, b = x['U.C.R'], x['SOCIALISTA']
        src = ('CD de Cantón y Jorrat, planilla 36 (CF1916PRV; fuente: La Nación, 7 y 14 de abril de 1916). ' +
               f'Cifras {a:,} y {b:,} '.replace(',', '.') + ('sin partido verificado: en las circunscripciones 2, 4 y 8 la planilla pone en la columna UCR la cifra '
               'que La Prensa atribuye a los socialistas (siempre la mayor); no hay cuadro de La Prensa para esta circunscripción en los '
               'ejemplares digitalizados.'))
        res = ('supuesto (pedido del usuario, 8-dic-2026): la cifra mayor es la UCR, como dice la planilla; en esta circunscripción los '
               'radicales ganan los diputados con holgura (CD, planilla 35). No verificado con La Prensa.')
        P = {lista('UCR', 'Capital Federal'): a, lista('PS', 'Capital Federal'): b}
        r = _row('Capital Federal', x['unidad'], P, {'UCR': a, 'PS': b}, src, x['INSCRIPTOS'], x['VOTANTES'], circ=c,
                 reserva=res, page='CD planilla 36')
        r['nivel'] = 'supuesto'
        rows.append(r)
    return rows


BA_ALIAS = {'Brandzen': 'Brandsen', 'General Madariaga': 'Gnral.Juan Madariaga', 'Juárez': 'Benito Juarez',
            'Las Conchas': 'Las Conchas (Tigre)', 'Las Heras': 'Gnral.Las Heras', 'Matanza': 'La Matanza',
            'San Martín': 'Gnral.San Martín', 'Veinticinco de Mayo': '25 de Mayo'}


def buenos_aires():
    d = json.loads((ROOT / 'mapas/mapa1916dip/ba16presi/buenos_aires_presidencial_1916_transcripcion.json').read_text(encoding='utf-8'))
    rows = []
    for r in d['filas']:
        v = r['votos']; n = r['unidad_literal']
        if all(v[k] is None for k in ('PS', 'PR', 'PC')):
            continue          # González Chaves y Leandro N. Alem: fila sin cifras (partidos de 1916 sin polígono de 1914)
        P, bloc, marks = {}, {}, {}
        for k, b in (('PR', 'UCR'), ('PC', 'CON'), ('PS', 'PS')):
            if v[k] is None:
                marks[lista(b, 'Buenos Aires')] = 'guion'
                continue
            P[lista(b, 'Buenos Aires')] = v[k]; bloc[b] = v[k]
        src = ('La Vanguardia, 21 de abril de 1922, p. 4, cuadro «Presidente y vice» 1916 (borrador de transcripción visual, '
               'mapas/mapa1916dip/ba16presi/). Columnas PR, PC y PS del impreso; el cuadro no separa al Partido Socialista Argentino. ')
        res = ''
        if 'inferido' in r['control_año']:
            res = ('esta fila está en la continuación Rojas–Zárate, cuyo encabezado impreso dice 1920; '
                   'se atribuye a 1916 por continuidad del cuadro y porque coincide mejor con los diputados de 1916 (ver COTEJO_presidencial_BA.md).')
        name = BA_ALIAS.get(n, n)
        if name == 'Salto':
            # La Vanguardia 21-abr-1922 repite por error UCR=746 y PS=34 de la fila de Rojas; La Nación 13-abr-1916 p. 10 (y Cantón diputados: 1.046/439/11) confirman 437/1044/11.
            P = {lista('UCR', 'Buenos Aires'): 437, lista('CON', 'Buenos Aires'): 1044, lista('PS', 'Buenos Aires'): 11}
            bloc = {'UCR': 437, 'CON': 1044, 'PS': 11}
            src = ('La Nación, 13 de abril de 1916, p. 10, despacho «La Plata, 12»: electores conservadores 1.044, radicales 437, socialistas 11 '
                   '(corrige error de La Vanguardia, 21 de abril de 1922, p. 4, que repetía UCR=746 y PS=34 de Rojas). ')
            res = ('Corrige el error de copia de La Vanguardia 1922 (UCR=746, CON=1.046, PS=34); LN 13-abr p. 10 y Cantón diputados (CON 1.046, UCR 439, PS 11) confirman el triunfo conservador.')
            rows.append(_row('Buenos Aires', name, P, bloc, src, reserva=res, page='LN 13-abr-1916 p. 10'))
            continue
        if name == 'San Antonio de Areco':
            res = (res + ' ' if res else '') + ('Reserva crítica: La Nación, 13 de abril de 1916, p. 10 (ln_12a18.csv) invierte CON=708, UCR=550, PS=19 frente a La Vanguardia 1922 y Cantón diputados (UCR 707 / CON 552); '
                   'LN desglosa además Socialistas Argentinos (SAR) en 12 partidos según ln_12a18_notas.md (Villarino 1, Navarro 5, Olavarría 18, Pehuajó 1, 9 de Julio 21, Pergamino 14, Quilmes 1, Saavedra 2, San Fernando 29, Gral. San Martín 28, San Nicolás 60, San Pedro 2).')
        row = _row('Buenos Aires', name, P, bloc, src, reserva=res, page='LV 21-abr-1922 p. 4')
        row['marks'] = {k: 'guion (sin cifra; no equivale a cero)' for k in marks}
        rows.append(row)
    return rows


def salta():
    """Una columna nominal completa por lista, constante para los 38 colegios."""
    rows = []
    with (HERE / 'apym_1916/salta_departamentos.csv').open(encoding='utf-8') as f:
        for r in csv.DictReader(f):
            n = r['departamento_propuesto']
            bloc = dict(PDP=int(r['Uriburu']), UCR=int(r['Outes']), PS=int(r['Alarcon']))
            P = {lista(b, 'Salta'): v for b, v in bloc.items()}
            src = ('Porcentajes sobre tres candidatos a elector, uno por lista. Juan R. Uriburu (Unión Provincial), '
                   'Carlos Outes (UCR) y Ernesto Alarcón (PS). '
                   f'Junta Escrutadora de Salta, 41-P-1916, pp. 9–11 y 17–19. Colegios del acta: {r["colegios"]}. '
                   'Agrupación territorial provisional. ')
            if n == 'Oran':
                src += 'Se incluye Luna Muerta con reserva por la existencia de un homónimo en Rivadavia. '
            vot = int(r['votantes_15abril'])
            if n == 'Rivadavia':
                src += (f'Uriburu suma 120 del primer escrutinio y 82 de la mesa 5 repetida el 23 de abril. '
                        f'Los {vot} votantes corresponden solo al acta del 15 de abril. ')
                vot = None
            row = _row('Salta', n, P, bloc, src, vot=vot, blancos=int(r['blancos']), page='41-P-1916 pp. 9–11, 17–19')
            row.update(nulos=int(r['anulados']), nominal=True)
            rows.append(row)
    assert len(rows) == len({r['name'] for r in rows}) == 21
    assert {b: sum(r['bloc'][b] for r in rows) for b in ('PDP','UCR','PS')} == dict(PDP=10909, UCR=6768, PS=120)
    return rows


def provincias():
    f = HERE / 'laprensa_departamentos.csv'
    if not f.exists():
        return []
    rows = []
    for r in csv.DictReader(open(f, encoding='utf-8')):
        p = r['provincia']; P, bloc = {}, {}
        if p == 'Salta':  # Se conservan los nueve despachos para cotejo.
            continue
        for b in ('UCR', 'CON', 'PDP', 'PS', 'DIS'):
            if r[b].strip():
                P[r.get('rotulo_' + b) or lista(b, p)] = int(r[b]); bloc[b] = int(r[b])
        src = (f'{r.get("diario") or "La Prensa"}, {r["fecha"]}, p. {r["pagina"]}'
               + (f', despacho de {r["despacho"]}' if r['despacho'] else '')
               + (f': «{r["texto_fuente"]}»' if r['texto_fuente'] else '')
               + f'. Cómputo: {r["tipo"]}. ')
        if r['nota']:
            src += r['nota'] + ' '
        row = _row(p, r['departamento'], P, bloc, src, reserva=r.get('reserva', ''), page=f'{ABREV.get(r.get("diario") or "La Prensa", "LP")} {r["fecha"]} p. {r["pagina"]}')
        if r['tipo'] in ('parcial derivado de dos acumulados de electores', 'parcial urbano directo de electores'):
            row['parcial'] = True
        rows.append(row)
    return rows


# Respaldo (pedido del usuario, 8-dic-2026: «todo lo posible coloreado»): donde la prensa no da cifra de electores, los votos a
# diputados nacionales del mismo comicio, tal como los pinta mapas/mapa1916dip (Cantón 1968, t. II; Salta: exp. 58-D-1916).
# Cada columna de Cantón va al bloque presidencial que la tabla provincial de la Wikipedia da a ese partido en esa provincia.
CANTON_BLOC = {'P_UCR': 'UCR', 'P_RSI': 'UCR', 'P_RDI': 'DIS', 'P_PDP': 'PDP', 'P_SOC': 'PS'}
CANTON_CONS = {'Buenos Aires': 'CON', 'Catamarca': 'PDP', 'Córdoba': 'PDP', 'Entre Ríos': 'PDP', 'Jujuy': 'CON', 'La Rioja': 'CON',
               'Mendoza': 'CON', 'Salta': 'PDP', 'San Juan': 'CON', 'Tucumán': 'PDP'}
CANTON_ESP = {('Corrientes', 'P_LIB'): 'PDP', ('Corrientes', 'P_AUT'): 'CON', ('San Luis', 'P_DEM'): 'PDP', ('San Luis', 'P_UPO'): 'CON',
              ('Santa Fe', 'P_PDP'): 'PDP'}


def canton_proxy(unames):
    """unames: nombres de los 444 polígonos de Departamentos_1914 en el orden del constructor (el mismo de mapa1916dip)."""
    d = json.loads((ROOT / 'mapas/mapa1916dip/dataset_1916.json').read_text(encoding='utf-8'))
    C = d['candidates']; rows = []
    assert len(unames) == len(d['territories'])
    for nm, t, u in zip(unames, d['territories'], d['modes'][0]['units']):
        p = t['p']
        if not u.get('lines') or p in ('Capital Federal', 'Buenos Aires'):
            continue
        P, bloc = {}, {}
        for code, v, _ in u['lines']:
            if code == 'P_OTR':
                continue
            b = CANTON_ESP.get((p, code)) or CANTON_BLOC.get(code) or CANTON_CONS.get(p)
            assert b, (p, code)
            lab = C[code]['n'] + ' (diputados)'
            P[lab] = P.get(lab, 0) + v; bloc[b] = bloc.get(b, 0) + v
        src = ('Sin cifra de electores en las fuentes leídas: se usan los votos a diputados nacionales del mismo comicio (2 de abril de 1916), '
               'tal como los pinta el atlas de diputados (mapas/mapa1916dip: Cantón 1968, t. II; Salta, expediente 58-D-1916; San Juan Capital, '
               'La Época). Cada lista va al bloque presidencial de su partido en la tabla provincial de la Wikipedia. ')
        if u.get('note'):
            src += 'Nota del atlas de diputados: ' + u['note'] + ' '
        r = _row(p, nm, P, bloc, src, reserva='sustituto: votos a diputados, no a electores (pedido del usuario).', page='mapa1916dip')
        r['nivel'] = 'diputados'
        rows.append(r)
    return rows


def _k(p, n):
    import unicodedata, re
    return p, re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', n.lower()).encode('ascii', 'ignore').decode())


def norm_k(n):
    return _k('', n)[1]


def unit_names():
    import pickle
    U = pickle.load(open(ROOT / 'mapas/mapa1930/units_raw.pkl', 'rb'))
    U.sort(key=lambda u: (u['prov'], u['name']))
    return [u['name'] for u in U]


def dip_metrics(unames):
    """Inscriptos y votantes del comicio por polígono, tal como los trae el atlas de diputados (mismo día, mismas mesas).
    Se omiten los polígonos con un dato compartido entre varios (Necochea, Tres Arroyos, Juárez; Juárez Celman, General Roca)."""
    d = json.loads((ROOT / 'mapas/mapa1916dip/dataset_1916.json').read_text(encoding='utf-8'))
    out = []      # por índice de polígono
    for nm, t, u in zip(unames, d['territories'], d['modes'][0]['units']):
        m = {} if 'ompartido' in (u.get('note') or '') else {k: int(v.replace('.', '')) for k, v in u.get('metrics', []) if k in ('Inscriptos', 'Votantes')}
        out.append((m.get('Inscriptos'), m.get('Votantes')))
    return out


METRICS_NOTE = ('Inscriptos y votantes: los del comicio en el atlas de diputados (Cantón 1968, t. II; Salta, expediente 58-D-1916); '
                'un mismo votante elegía diputados y electores. ')


# Pedido del usuario (13-dic-2026): no usar sustituto de diputados; todo departamento sin cifra de electores queda en gris
# (salvo Santiago del Estero, que va pintada sólida con su total provincial). Con un número en UMBRAL_SUSTITUTO se activaría
# el sustituto de diputados de mapa1916dip donde la diferencia provincial en fuerzas > PESO_MINIMO % no supere ese umbral.
UMBRAL_SUSTITUTO = None
PESO_MINIMO = 5.0


def diferencia_sustituto():
    """{provincia: (mayor diferencia en %, {bloque: diferencia en %})} entre diputados y electores."""
    W = wiki_prov()
    d = json.loads((ROOT / 'mapas/mapa1916dip/dataset_1916.json').read_text(encoding='utf-8'))
    out = {}
    for p, rec in d['modes'][0]['prov'].items():
        if p not in W or not rec.get('lines'):
            continue
        dip = {}
        for code, v, _ in rec['lines']:
            if code == 'P_OTR':
                continue
            b = CANTON_ESP.get((p, code)) or CANTON_BLOC.get(code) or CANTON_CONS.get(p)
            if b:
                dip[b] = dip.get(b, 0) + v
        el = W[p]['bloc']; tot = sum(el.values())
        dif = {b: 100 * (dip.get(b, 0) - v) / v for b, v in el.items() if v and 100 * v / tot > PESO_MINIMO}
        out[p] = (max(abs(x) for x in dif.values()), dif)
    return out


def load(proxy=True, unames=None):
    rows = capital() + buenos_aires() + provincias() + salta()
    for r in rows:
        r.setdefault('nivel', 'electores')
    if proxy:
        have = {_k(r['prov'], r['name']) for r in rows}
        DIF = diferencia_sustituto()
        for r in canton_proxy(unames or unit_names()):
            if _k(r['prov'], r['name']) in have:
                continue
            mx, dif = DIF.get(r['prov'], (100.0, {}))
            txt = ', '.join(f'{b} {x:+.1f} %'.replace('.', ',') for b, x in sorted(dif.items(), key=lambda kv: -abs(kv[1])))
            if UMBRAL_SUSTITUTO is None or mx > UMBRAL_SUSTITUTO:
                r.update(unresolved=True, gris=True, P={}, bloc={},
                         fuente=('Sin cifra de electores en las fuentes leídas (falta buscarla). Hay votos a diputados del mismo comicio en el atlas de diputados, '
                                 f'pero no se usan; en la provincia difieren de los de electores así: {txt} (electores según la tabla provincial de la Wikipedia).'))
            elif txt:
                r['fuente'] += f'En la provincia, diputados y electores difieren así: {txt} (electores según la tabla provincial de la Wikipedia). '
            rows.append(r)
    return rows


if __name__ == '__main__':
    W = wiki_prov()
    rows = load()
    from collections import defaultdict
    s = defaultdict(lambda: defaultdict(int)); n = defaultdict(int)
    for r in rows:
        if r['unresolved'] or r['nivel'] == 'diputados':
            continue
        n[r['prov']] += 1
        for b, v in r['bloc'].items():
            s[r['prov']][b] += v
    from collections import Counter
    print('filas por nivel', Counter((r['prov'], r['nivel']) for r in rows))
    for p in sorted(s):
        w = W[p]['bloc']
        print(p, n[p], 'filas |', ' '.join(f'{b} {s[p][b]:,} / {w.get(b, 0):,}' for b in sorted(set(s[p]) | set(w))))
