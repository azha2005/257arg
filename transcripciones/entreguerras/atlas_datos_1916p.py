"""Contrato de datos del constructor de entreguerras para la presidencial de 1916 (electores, 2 de abril).

Lo llama construir.py con el argumento «1916p». Las filas salen de transcripciones/1916presi/datos_1916p.py.
Diferencias con atlas_datos.prepare:
- la provincia (mini de provincias, ficha provincial) siempre usa la fila de la tabla provincial de la Wikipedia,
  porque las filas departamentales de prensa no cubren ninguna provincia del interior entera;
- una provincia sin ninguna fila departamental se pinta entera con ese total (DATA.solid);
- una provincia con filas parciales pinta sus departamentos con dato y deja el resto en beige.
"""
from pathlib import Path
from collections import Counter, defaultdict
import base64, sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / 'transcripciones/1916presi'))
import datos_1916p as D

TERR = {'Chaco', 'Chubut', 'Formosa', 'La Pampa', 'Misiones', 'Neuquén', 'Río Negro', 'Santa Cruz', 'Tierra del Fuego'}
LOSANDES = {('Catamarca', 'Antofagasta de la Sierra'), ('Jujuy', 'Susques'), ('Salta', 'Pastos Grandes'), ('Salta', 'San Antonio de los Cobres')}


def _logo(fn, ar):
    t = (ROOT / 'logos' / fn).read_text(encoding='utf-8')
    return dict(img='data:image/svg+xml;base64,' + base64.b64encode(t.encode('utf-8')).decode(), ar=ar)


def prepare(y, U, norm):
    assert y == 1916
    rows = D.load(unames=[u['name'] for u in U])
    W = D.wiki_prov()
    # bloques, colores y emblemas de mapas/mapa1916dip (Wikipedia); nombres de los candidatos, como el atlas de 1937
    CAND = {
        'UCR': dict(n='Hipólito Yrigoyen', sub='Unión Cívica Radical', logo='UCR', base='#e10019'),
        'CON': dict(n='Ángel D. Rojas', sub='Concentración Conservadora', logo='CC', base='#30d5c8', bar='#1fa89d', txt='#1a8f86'),
        'PDP': dict(n='Lisandro de la Torre', sub='PDP y aliados', logo='PDP', base='#005c9e'),
        'PS': dict(n='Juan B. Justo', sub='Partido Socialista', logo='PS', base='#ff9900', bar='#e08700', txt='#b87500'),
        'DIS': dict(n='UCR Disidente', sub='Santa Fe, sin fórmula', logo='UCRD', base='#c2185b'),
    }
    CAND['UCR'].update(_logo('Bandera_UCR_bicolor.svg', 850 / 510))   # bandera radical antigua; el escudo es de 1931
    # bl = alto del logo sobre el alto de la barra; eje = centrado bajo la parte visible de la bandera UCR (ajustados a ojo)
    CAND['PDP'].update(_logo('Boleta_Partido_Democrata_Cordoba_1919_blanco.svg', 1032 / 781), bl=0.84, eje=True)   # «P. D.» de la boleta del Partido Demócrata de Córdoba (167-OV-1919, p. 26); pedido del usuario aunque es de 1919
    CAND['CON'].update(_logo('Boleta_Concentracion_Civica_San_Juan_1916_color.svg', 686 / 610), bl=0.92, eje=True)   # bandera entera de la boleta de Concentración Cívica de San Juan (19-P-1916, p. 40), rayado pasado a celeste
    CAND['PS'].update(_logo('Emblema_del_Partido_Socialista_Argentino.svg', 1.0), eje=True)
    KEY = {(u['prov'], norm(u['name'])): i for i, u in enumerate(U)}
    unit_src = {}; unmapped = []; disp = {}
    for r in rows:
        p, n = r['prov'], r['name']
        names = [f'Circ. {r["circ"]:02d}'] if p == 'Capital Federal' else [n]
        idx = [KEY[(p, norm(s))] for s in names if (p, norm(s)) in KEY]
        if not idx:
            unmapped.append(r); continue
        for i in idx:
            assert i not in unit_src, (p, n, U[i]['name'])
            unit_src[i] = r
            disp[i] = f'Circunscripción {r["circ"]} · {n}' if p == 'Capital Federal' else n
            if p == 'San Luis':
                disp[i] = {'Coronel pringles': 'Coronel Pringles', 'Gnral.Pedernera': 'General Pedernera'}.get(n, n)
    raw_wins = Counter(max(r['bloc'], key=r['bloc'].get) for r in rows if r['bloc'] and not r['unresolved'])
    for p, v in W.items():       # las provincias sólidas también ganan su mapa
        if not any(r['prov'] == p for r in rows):
            raw_wins[max(v['bloc'], key=v['bloc'].get)] += 1
    BLOCS = [b for b in D.NATIONAL['blocs'] if raw_wins[b]]
    GREY_T, GREY_N = '#cfcfcf', '#e6dcc3'
    KEYS = [[GREY_T, 'Sin elección nacional propia (territorio)'], [GREY_N, 'Sin dato para esta vista']]
    GREY_D = '#9e9e9e'
    if any(r.get('gris') for r in rows):
        KEYS.append([GREY_D, 'Sin cifra de electores por departamento (falta buscarla)'])
    BINS = (40, 50, 60, 70, 80, 90)
    SHADE_K = (None, 1.0, 0.85, 0.70, 0.55, 0.40, 0.25)
    def _bin_of(p):
        i = 0
        while i < len(BINS) and p >= BINS[i]: i += 1
        return i
    def _shade(hexc, p):
        bidx = _bin_of(p)
        r, g, b = (int(hexc[i:i + 2], 16) for i in (1, 3, 5))
        if bidx == 0: r, g, b = (round(c + (255 - c) * 0.15) for c in (r, g, b))
        else: k = SHADE_K[bidx]; r, g, b = (max(0, min(255, round(c * k))) for c in (r, g, b))
        return f'#{r:02x}{g:02x}{b:02x}'
    def _tie(bl):
        v = sorted(bl.values(), reverse=True)
        return len(v) > 1 and v[0] == v[1]
    def _tie_blocs(bl):
        mx = max(bl.values())
        return [b for b in BLOCS if bl.get(b) == mx]
    PATTERNS = {}
    TIE_PAIRS = {}
    labels = sorted({s for r in rows for s in r['P']} | {s for v in W.values() for s in v['P']})
    party_code = {s: 'P_' + str(i) for i, s in enumerate(labels)}
    lab_bloc = {}
    for r in rows:
        for s, v in r['P'].items():
            b = [k for k, x in r['bloc'].items() if x == v]
            if b: lab_bloc.setdefault(s, b[0])
    for v in W.values():
        for s, x in v['P'].items():
            b = [k for k, xx in v['bloc'].items() if xx == x]
            lab_bloc.setdefault(s, b[0] if b else None)
    for s, c in party_code.items():
        b = lab_bloc.get(s)
        CAND[c] = dict(n=s, base=CAND[b]['base'] if b in CAND else '#808080', logo='')
    CAND['P_BLA'] = dict(n='En blanco', base='#dadada')
    CAND['P_NUL'] = dict(n='Anulados', base='#999999')

    def analysis(P, bloc, ins, vot, bla=0):
        return dict(P=dict(P), bloc=dict(bloc), ins=ins or None, vot=vot or None, D=sum(P.values()), blancos=bla or 0, nulos=0)

    def rec(a, note):
        d = a['D']; lines = [[party_code[c], v, round(100 * v / d, 2)] for c, v in sorted(a['P'].items(), key=lambda kv: -kv[1])]
        if a['blancos'] and not a.get('nominal'):
            den = a['vot'] or (d + a['blancos'])
            lines.append(['P_BLA', a['blancos'], round(100 * a['blancos'] / den, 2)])
        metrics = []
        for label, k in [('Inscriptos', 'ins'), ('Votantes', 'vot')]:
            if a[k] is not None: metrics.append([label, f'{a[k]:,}'.replace(',', '.')])
        if a['ins'] and a['vot']: metrics.append(['Participación', ('%.1f %%' % (100 * a['vot'] / a['ins'])).replace('.', ',')])
        out = dict(lines=lines, metrics=metrics, note=note)
        w = max(a['bloc'], key=a['bloc'].get)
        if _tie(a['bloc']):
            b1, b2 = _tie_blocs(a['bloc'])[:2]
            q = 100 * a['bloc'][b1] / d
            bidx = _bin_of(q)
            pid = f'emp-{b1}-{b2}-{bidx}'
            c1, c2 = _shade(CAND[b1]['base'], q), _shade(CAND[b2]['base'], q)
            PATTERNS.setdefault(pid, f'<pattern id="{pid}" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" height="6" fill="{c1}"/><rect width="3" height="6" fill="{c2}"/></pattern>')
            TIE_PAIRS.setdefault(pid, (b1, b2))
            out.update(fill=f'url(#{pid})', note=note + ' Empate en el primer puesto.')
        elif w in BLOCS: out.update(w=w, q=round(100 * a['bloc'][w] / d, 2))
        else: out.update(fill='#9a9a9a')
        return out

    covered = {i for i, r in unit_src.items() if not r['unresolved']}
    voting = defaultdict(list)
    for i, u in enumerate(U):
        if u['prov'] not in TERR and (u['prov'], u['name']) not in LOSANDES:
            voting[u['prov']].append(i)
    # Santiago conserva el sólido provincial salvo Capital. Los faltantes de las demás provincias van en gris.
    SOLID = {'Santiago del Estero'}
    SOLIDX = sorted(i for i in unit_src if U[i]['prov'] in SOLID and (i in covered or unit_src[i].get('gris')))
    unit_rec = {}; unit_an = {}; usedrows = set()
    MET = D.dip_metrics([u['name'] for u in U])
    for i, u in enumerate(U):
        p = u['prov']; r = unit_src.get(i)
        if p in TERR or (p, u['name']) in LOSANDES:
            unit_rec[i] = dict(fill=GREY_T, lines=[], note='Territorio nacional: sus habitantes no votaban electores de presidente.'); continue
        if p in SOLID and i not in SOLIDX:
            unit_rec[i] = dict(fill=GREY_N, lines=[], note='Sin cómputo departamental en las fuentes leídas: se pinta con el total de la provincia (tabla provincial de la Wikipedia).'); continue
        if not r:
            unit_rec[i] = dict(fill=GREY_D, lines=[], note=('Sin cifra de electores ni de diputados por departamento en las fuentes leídas (falta buscarla; '
                                                             'la provincia solo tiene el total de la tabla provincial de la Wikipedia). No equivale a cero.'))
            continue
        if r.get('gris'):
            unit_rec[i] = dict(fill=GREY_D, lines=[], note=r['fuente']); continue
        ins, vot, note = r['ins'], r['vot'], r['fuente']
        if r.get('parcial'):
            note = 'Escrutinio parcial. Porcentajes sobre las listas consignadas en el tramo. ' + note
        if not r.get('nominal') and ins is None and vot is None and any(MET[i]):
            ins, vot = MET[i]; note += D.METRICS_NOTE
        a = analysis(r['P'], r['bloc'], ins, vot, r['blancos'])
        if r.get('reserva'): note += ' Reserva de fuente: ' + r['reserva']
        if r['marks']: note += ' Listas sin cifra en la fuente: ' + ', '.join(r['marks']) + ' (guion; no equivale a cero).'
        if r.get('nominal'):
            # La suma de tres nombres no es un recuento de sobres. Mostrar los
            # blancos y anulados por separado, sin calcular porcentajes con ella.
            a.update(nominal=True, nulos=r['nulos'])
        elif r.get('parcial') and vot is not None:
            note += ' La participación corresponde al departamento entero.'
        elif vot is not None and a['D'] + a['blancos'] != vot:
            f = lambda v: f'{v:,}'.replace(',', '.')
            note += (f' Suma de las listas: {f(a["D"])}; votantes: {f(vot)}. La diferencia no se atribuye a nadie '
                     '(votos a otras listas, en blanco o anulados no publicados por unidad, o fuentes distintas para listas y votantes).')
        unit_rec[i] = rec(a, note)
        if r.get('nominal'):
            unit_rec[i]['nominal'] = True
            unit_rec[i]['metrics'].extend([['En blanco', str(r['blancos'])], ['Anulados', str(r['nulos'])]])
        if r.get('parcial'):
            unit_rec[i]['parcial'] = True
            a['sin_cifra'] = {'PS'} if 'PS' not in a['bloc'] else set()
        if r['unresolved']:
            unit_rec[i].pop('w', None); unit_rec[i].pop('q', None); unit_rec[i]['fill'] = GREY_N
        else:
            unit_an[i] = a
        usedrows.add((r['prov'], r['name']))
    prov_an = {}; prov_rec = {}
    for p in sorted({u['prov'] for u in U}):
        if p in TERR:
            prov_rec[p] = dict(fill=GREY_T, lines=[], note='Territorio nacional: sin elección de electores.'); continue
        v = W[p]
        a = analysis(v['P'], v['bloc'], v['ins'], v['vot'], v['bla'])
        prov_an[p] = a
        n_el = sum(1 for r in rows if r['prov'] == p and not r['unresolved'] and r.get('nivel') != 'diputados')
        n_dip = sum(1 for r in rows if r['prov'] == p and not r['unresolved'] and r.get('nivel') == 'diputados')
        if p in SOLID:
            txt = ('Los 25 departamentos sin desglose se pintan con el total provincial de Wikipedia. '
                   'Capital muestra el escrutinio parcial del centro urbano.')
        else:
            partes = []
            if n_el: partes.append(f'{n_el} unidades con cifras de electores')
            if n_dip: partes.append(f'{n_dip} con sustituto de diputados')
            txt = (f'Total provincial: tabla «Resultados por distrito» de la Wikipedia. El mapa pinta {" y ".join(partes)}; '
                   'su suma no es el total provincial.')
        if p == 'Salta':
            txt += (' El acta 41-P-1916 da 10.909 a Uriburu, 6.768 a Outes y 120 a Alarcón. '
                    'El mapa usa esos tres nombres en los 21 departamentos. Saravia obtuvo un voto más que Outes '
                    'en la proclamación, pero su desglose suma uno menos.')
        prov_rec[p] = rec(a, txt)
    for pid, (b1, b2) in TIE_PAIRS.items():
        KEYS.append([f'url(#{pid})', f'Empate en el primer puesto ({b1} / {b2})'])
    return locals()
