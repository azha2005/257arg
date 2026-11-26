"""Póster de 1827 con la plantilla de los atlas nacionales (estilo Wikipedia 1999), a escala provincial.

Lo llama build_1827.py al final con sus variables (geometría suavizada, electos, votos); escribe
atlas_1827_poster.html y dataset_1827_poster.json sin tocar el visor (atlas_1827.html).

Dos modos: JUNTA (22 de julio, lista «enemigos del Imperio Brasilero» contra los electos de afuera) y GOB.
(12 de agosto, Dorrego contra los demás). El color de cada sección sale de sus electos (el tono es la
proporción de la sección): fuera de la ciudad solo se publicaron los votos de los ganadores, así que el voto
estimado por sección es la proporción de bancas con otro nombre. La torta y las barras son el voto popular
estimado del visor (votos de los electos divididos por las bancas, cinco secciones con votos publicados).
Parches a la plantilla tomados de 1874 (mapa1874/build_1874.py) y del AMBA 2025 (mapaAMBA2025/tail_amba.py).
"""
import html as _html
import json
import math

import numpy as np
import shapely
from shapely.ops import unary_union

LISTA, OTRA, DOR, OTR = 'LISTA', 'OTRA', 'DOR', 'OTR'
SHADE_K = [None, 1, .92, .84, .76, .68, .60]   # como 1928 y 1874: con 100 % de las bancas no queda casi negro
BINS = [40, 50, 60, 70, 80, 90]
GRIS_FUERA, GRIS_MG, BEIGE, INCORP = '#ececec', '#c9c9c9', '#e6dcc3', '#9fb3c8'


def construir(g):
    HERE, ROOT = g['HERE'], g['ROOT']
    GEOM, SECC, NB, BANCAS, EST = g['GEOM'], g['SECC'], g['NB'], g['BANCAS'], g['EST']
    ELECTOS, por_secc, L0, cat = g['ELECTOS'], g['por_secc'], g['L0'], g['cat']
    COL, VOTOS_SN, n_vacias = g['COL'], g['VOTOS_SN'], g['n_vacias']
    TERR, FUERA, RESTO, LINEA, PROV = g['TERR'], g['FUERA'], g['RESTO'], g['LINEA'], g['PROV']
    esc = _html.escape

    # ------------------------------------------------------------ proyección: el territorio de 1826 llena el marco
    LAT0 = -35.7
    KX = math.cos(math.radians(LAT0))
    bx0, by0, bx1, by1 = TERR.bounds
    S = min(1100 / ((bx1 - bx0) * KX), 1490 / (by1 - by0))
    X0 = 640 + (1100 - (bx1 - bx0) * KX * S) / 2
    Y0 = 132

    def ll(lon, lat):
        return ((lon - bx0) * KX * S + X0, (by1 - lat) * S + Y0)

    def proj(a):
        a = np.asarray(a, float).copy()
        a[:, 0] = (a[:, 0] - bx0) * KX * S + X0
        a[:, 1] = (by1 - a[:, 1]) * S + Y0
        return a

    def f2(x):
        return ('%.2f' % x).rstrip('0').rstrip('.')

    def ring_d(c):
        pts = list(c.coords)
        return 'M' + 'L'.join('%s %s' % (f2(x), f2(y)) for x, y in pts[:-1]) + 'Z'

    def geom_d(gg):
        out = []
        for p in getattr(gg, 'geoms', [gg]):
            if p.geom_type == 'Polygon' and not p.is_empty:
                out.append(ring_d(p.exterior))
                out += [ring_d(h) for h in p.interiors]
        return ''.join(out)

    def line_d(gg):
        out = []
        for l in getattr(gg, 'geoms', [gg]):
            if l.geom_type == 'LineString' and len(l.coords) > 1:
                out.append('M' + 'L'.join('%s %s' % (f2(x), f2(y)) for x, y in l.coords))
        return ''.join(out)

    # unidades: las once secciones, Martín García (dentro de la frontera, sin sección) y la provincia de 1869 fuera de ella
    U = [dict(n=s, k='sección electoral', geom=GEOM[s]) for s in SECC]
    U.append(dict(n='Fuera de la frontera de 1826', k='provincia de 1869', geom=FUERA))
    U.append(dict(n='Isla Martín García', k='sin sección', geom=RESTO))
    G_raw = [shapely.transform(u['geom'], proj) for u in U]
    try:
        G = list(shapely.coverage_simplify(np.array(G_raw, dtype=object), 0.25))
    except Exception:
        G = [x.simplify(0.25) for x in G_raw]
    IX = {s: i for i, s in enumerate(SECC)}

    # ------------------------------------------------------------ tonos (misma fórmula que la plantilla)
    def hex2(h):
        return [int(h[i:i + 2], 16) for i in (1, 3, 5)]

    def rgb(c):
        return '#%02x%02x%02x' % tuple(max(0, min(255, round(v))) for v in c)

    def shade(base, i):
        c = hex2(base)
        return rgb([v + (255 - v) * .15 for v in c]) if i == 0 else rgb([v * SHADE_K[i] for v in c])

    def bin_of(q):
        i = 0
        while i < len(BINS) and q >= BINS[i]:
            i += 1
        return i

    CAND = {
        LISTA: dict(n='Enemigos del Imperio Brasilero', sub='Lista de la Gaceta Mercantil 1103', base=COL['LISTA'], logo=''),
        OTRA: dict(n='Fuera de esa lista', sub='Los demás electos', base=COL['OTRA'], logo=''),
        DOR: dict(n='Manuel Dorrego', sub='Gobernador, 12 de agosto', base=COL['Dorrego'], logo=''),
        OTR: dict(n='Los demás', sub='Las Heras, López y Anchorena', base='#8f8f8f', logo=''),
    }
    defs = ['<defs>']

    def rayado(pid, fondo, raya, ancho=5.0, grueso=None):
        grueso = grueso or ancho / 2
        defs.append(f'<pattern id="{pid}" patternUnits="userSpaceOnUse" width="{ancho}" height="{ancho}" patternTransform="rotate(45)">'
                    f'<rect width="{ancho}" height="{ancho}" fill="{fondo}"/><rect width="{f2(grueso)}" height="{ancho}" fill="{raya}"/></pattern>')
        return f'url(#{pid})'

    EMPATE = rayado('h_emp', shade(COL['OTRA'], 2), shade(COL['LISTA'], 2), 6)
    ANUL = rayado('h_anul', COL['ANUL'], '#ffffff', 5, 1.4)

    # ------------------------------------------------------------ voto estimado por sección (como voto_popular del visor)
    def votos_est(s, clave):
        d = {}
        for e in por_secc[s]:
            v = e['votos_N1114'] or e['votos_cronica68']
            if not v or e['lista'] == 'ANUL':
                continue
            k = clave(e)
            d[k] = d.get(k, 0) + int(v) / NB[s]
        return d

    clave_lis = lambda e: LISTA if cat(e, L0) == 'LISTA' else OTRA
    clave_gob = lambda e: DOR if e['voto_gobernador'] == 'Dorrego' else OTR

    def votos_txt(e):
        a, b = e['votos_N1114'], e['votos_cronica68']
        if a and b and a != b:
            return f'{a} / {b} votos'
        return f'{a or b} votos' if (a or b) else 'sin votos publicados'

    def nota_sec(s):
        b = next(x for x in BANCAS if x['seccion'] == s)
        t = 'Pueblos del decreto: ' + b['pueblos_decreto'].replace(';', ', ') + '.'
        if EST[s]:
            sur = [r['partido_1869'] for r in EST[s] if r['criterio'] == 'sur del Salado']
            otros = [r['partido_1869'] for r in EST[s] if r['criterio'] != 'sur del Salado']
            t += (' Límite estimado: el mapa suma partidos de 1869 sin pueblo en el decreto'
                  + (f' (al sur del Salado, como parte de Monsalvo: {", ".join(sur)})' if sur else '')
                  + (f' ({", ".join(otros)}, por genealogía o vecindad)' if otros else '') + '.')
        if b['nota']:
            t += ' ' + b['nota']
        return t

    def lineas(d):
        T = sum(d.values())
        if not T:
            return []
        return sorted([[k, round(v), round(100 * v / T, 2)] for k, v in d.items()], key=lambda x: -x[1])

    PAT_PARC = {}

    def parcial(code, q):
        if code not in PAT_PARC:
            PAT_PARC[code] = rayado(f'h_parc_{code}', shade(CAND[code]['base'], bin_of(q)), 'rgba(255,255,255,.8)', 7, 1.3)
        return PAT_PARC[code]

    def rec_fijos():
        return [dict(fill=GRIS_FUERA, lines=[], note='Parte de la provincia de 1869 que en 1827 quedaba fuera de la frontera de 1826 (aproximada). Sin elección.'),
                dict(fill=GRIS_MG, lines=[], note='Dentro de la frontera, sin sección en el decreto de convocatoria.')]

    # ------------------------------------------------------------ JUNTA (22 de julio)
    units_lis = []
    for s in SECC:
        ee = por_secc[s]
        nb = NB[s]
        filas = [[e['nombre'], ('en la lista' if cat(e, L0) == 'LISTA' else 'elección anulada' if e['lista'] == 'ANUL' else 'fuera de la lista')
                  + ' · ' + votos_txt(e)] for e in ee]
        if len(ee) < nb:
            filas.append([f'{nb - len(ee)} banca sin identificar', ''])
        r = dict(lines=lineas(votos_est(s, clave_lis)), note=nota_sec(s), sections=[dict(title='Electos', rows=filas)])
        if ee and all(e['lista'] == 'ANUL' for e in ee):
            r.update(fill=ANUL, lines=[], metrics=[['Bancas', str(nb)], ['Anulada', '23 a 7']],
                     note=r['note'] + ' La Sala anuló la elección (coacción del juez de paz de Baradero); se repitió el 1 de enero de 1828.')
            r['sections'].append(dict(title='Votos por candidato (Galimberti, cuadro 5)',
                                      rows=[[x['candidato'], x['total']] for x in VOTOS_SN]))
            units_lis.append(r)
            continue
        if not ee:
            r.update(fill=BEIGE)
            units_lis.append(r)
            continue
        a = sum(cat(e, L0) == 'LISTA' for e in ee)
        b = len(ee) - a
        r['metrics'] = [['Bancas', str(nb)], ['En la lista', str(a)], ['Fuera', str(b)]]
        if a == b:
            r['fill'] = EMPATE
        else:
            w = LISTA if a > b else OTRA
            q = 100 * max(a, b) / len(ee)
            r.update(w=w, q=round(q, 2), qtxt=f'{max(a, b)} de {len(ee)} electos' + (f' identificados ({nb} bancas)' if len(ee) < nb else ''))
            if len(ee) < nb:
                r['fill'] = parcial(w, q)
        units_lis.append(r)
    units_lis += rec_fijos()

    # ------------------------------------------------------------ GOBERNADOR (12 de agosto)
    VOTO = ('Dorrego', 'Las Heras', 'López', 'J. J. Anchorena')
    units_gob = []
    for s in SECC:
        ee = por_secc[s]
        nb = NB[s]
        filas = [[e['nombre'], e['voto_gobernador'] + ' · ' + votos_txt(e)] for e in ee]
        if len(ee) < nb:
            filas.append([f'{nb - len(ee)} banca sin identificar', ''])
        r = dict(lines=lineas(votos_est(s, clave_gob)), note=nota_sec(s), sections=[dict(title='Electos y su voto', rows=filas)])
        if ee and all(e['lista'] == 'ANUL' for e in ee):
            r.update(fill=ANUL, lines=[], note=r['note'] + ' Elección anulada: sus electos no votaron.')
            units_gob.append(r)
            continue
        ev = [e for e in ee if e['voto_gobernador'] in VOTO]
        if not ev:
            r.update(fill=INCORP, metrics=[['Bancas', str(nb)], ['Votaron', '0']])
            units_gob.append(r)
            continue
        d = sum(e['voto_gobernador'] == 'Dorrego' for e in ev)
        o = len(ev) - d
        r['metrics'] = [['Bancas', str(nb)], ['Votaron', str(len(ev))], ['Dorrego', str(d)]]
        if d == o:
            r['fill'] = BEIGE
        else:
            w = DOR if d > o else OTR
            q = 100 * max(d, o) / len(ev)
            r.update(w=w, q=round(q, 2), qtxt=f'{max(d, o)} de {len(ev)} que votaron')
        units_gob.append(r)
    units_gob += rec_fijos()

    # ------------------------------------------------------------ totales (torta y barras: voto popular estimado)
    def total(clave, codes):
        t = {c: 0.0 for c in codes}
        for s in SECC:
            for k, v in votos_est(s, clave).items():
                t[k] += v
        T = sum(t.values())
        cands = sorted([dict(code=c, votes=round(v), pct=round(100 * v / T, 2)) for c, v in t.items()], key=lambda c: -c['votes'])
        return dict(cands=cands, slices=[dict(code=c['code'], v=c['votes']) for c in cands], partp=None)

    def cuenta(clave):
        c = {}
        for e in ELECTOS:
            c[clave(e)] = c.get(clave(e), 0) + 1
        return c

    nat_lis = total(clave_lis, (LISTA, OTRA))
    cl = cuenta(lambda e: cat(e, L0))
    nat_lis['metrics'] = [['Bancas', '47'], ['En la lista', str(cl.get('LISTA', 0))], ['Fuera', str(cl.get('OTRA', 0))],
                          ['Anuladas', str(cl.get('ANUL', 0))], ['Sin identificar', str(n_vacias)]]
    nat_gob = total(clave_gob, (DOR, OTR))
    cg = cuenta(lambda e: e['voto_gobernador'])
    nat_gob['metrics'] = [['Dorrego', str(cg.get('Dorrego', 0))], ['Las Heras', str(cg.get('Las Heras', 0))],
                          ['López', str(cg.get('López', 0))], ['Anchorena', str(cg.get('J. J. Anchorena', 0))]]
    prov_lis = {'Buenos Aires': dict(lines=[[c['code'], c['votes'], c['pct']] for c in nat_lis['cands']], w=LISTA, q=nat_lis['cands'][0]['pct'],
                                      metrics=nat_lis['metrics'], note='Voto popular estimado de las cinco secciones con votos publicados.')}
    prov_gob = {'Buenos Aires': dict(lines=[[c['code'], c['votes'], c['pct']] for c in nat_gob['cands']], w=DOR, q=nat_gob['cands'][0]['pct'],
                                      metrics=nat_gob['metrics'], note='Voto popular estimado de los electos según cómo votaron el 12 de agosto.')}

    KEYS_COMUN = [[GRIS_FUERA, 'Fuera de la frontera de 1826 (provincia de 1869)'], [GRIS_MG, 'Dentro de la frontera, sin sección (Martín García)']]
    keys_lis = [[EMPATE, 'Un electo de cada lado'], *[[v, 'Rayado blanco: una banca sin identificar'] for v in PAT_PARC.values()],
                [ANUL, 'Elección anulada (San Nicolás)'], [BEIGE, 'Sin electos identificados'], *KEYS_COMUN]
    keys_gob = [[INCORP, 'Sus electos se incorporaron después'], [ANUL, 'Elección anulada (San Nicolás)'], [BEIGE, 'Empate'], *KEYS_COMUN]
    NOTA = ('Junta de Representantes de Buenos Aires: elección del 22 de julio de 1827 y votación del gobernador del 12 de agosto. '
            'Color de cada sección: sus electos (tono = proporción de los electos de la sección). Fuera de la ciudad solo se publicaron '
            'los votos de los ganadores. Torta y barras: voto popular estimado, suma de los votos de los electos de cada lado dividida por '
            'las bancas de la sección, en las cinco secciones con votos publicados (ciudad, Flores, San Isidro, Morón y Luján). '
            'En «Gob.» cada electo lleva sus votos del 22 de julio a lo que votó el 12 de agosto: es el voto de quienes eligieron a Dorrego, '
            'no un voto por Dorrego. Fuentes: Gaceta Mercantil 1096-1134, Crónica Política y Literaria 46-80, Registro Nacional nº 2197, '
            'Galimberti (San Nicolás). Geometría: partidos del censo de 1869 (Rodríguez y De Grande, CONICET) agrupados en las secciones '
            'del decreto; los partidos sin pueblo en el decreto, por estimación (al sur del Salado, a Monsalvo). Frontera de 1826 aproximada '
            '(mapa escolar georreferenciado y HGIS de las Indias); Patagones con la Comandancia del HGIS.')
    MODES = [
        dict(id='gan', tile='JUNTA', note=NOTA, subtitle='22 jul. · por sección · prensa', units=units_lis, prov=prov_lis,
             national=nat_lis, legend=dict(keys=keys_lis), pie1='Voto popular estimado', pie2='Ciudad, Flores, S. Isidro, Morón, Luján'),
        dict(id='gob', tile='GOB.', note=NOTA, subtitle='12 ago. · voto del gobernador', units=units_gob, prov=prov_gob,
             national=nat_gob, legend=dict(keys=keys_gob), pie1='Voto estimado de sus electores', pie2='(no es un voto directo por Dorrego)'),
    ]

    # ------------------------------------------------------------ hemiciclo de la Sala (47 bancas)
    def hemi(clave, orden, rot):
        filas = [(clave(e), e['nombre'], e['seccion']) for e in ELECTOS] + [('Sin identificar', 'Banca sin identificar', 'Chascomús')] * n_vacias
        filas.sort(key=lambda f: orden.index(f[0]))
        pts = g['asientos']()
        k = 1.12
        out = [[round(48 + x * k, 1), round(612 + y * k, 1), COL[f[0]], f'{f[1]} ({f[2]}): {rot[f[0]]}'] for (x, y), f in zip(pts, filas)]
        n = {}
        for f in filas:
            n[f[0]] = n.get(f[0], 0) + 1
        return dict(pts=out, keys=[[COL[c], rot[c], n[c]] for c in orden if c in n])

    ROT = g['ROT']
    rot_lis = dict(ROT, LISTA='En la lista', OTRA='Fuera de la lista', ANUL='Anulada (San Nicolás)', **{'Sin identificar': 'Sin identificar'})
    rot_gob = dict(ROT, **{'Dorrego': 'Dorrego', 'Las Heras': 'Las Heras', 'López': 'López', 'J. J. Anchorena': 'J. J. Anchorena',
                           'Presidente (no vota)': 'Presidía (no vota)', 'No figura': 'No figura', 'Incorporado después': 'Incorporados después',
                           'Elección anulada': 'Anulada (San Nicolás)', 'Sin identificar': 'Sin identificar'})
    HEMI = dict(gan=hemi(lambda e: cat(e, L0), ['LISTA', 'OTRA', 'ANUL', 'Sin identificar'], rot_lis),
                gob=hemi(lambda e: e['voto_gobernador'], g['CLAVE_GOB'], rot_gob))

    # ------------------------------------------------------------ SVG
    body = [''.join(defs) + '</defs>']
    for i, gg in enumerate(G):
        body.append('<path class="d" data-i="%d" d="%s"/>' % (i, geom_d(gg)))
    body.append('<path class="out" d="%s"/>' % line_d(shapely.transform(PROV, proj).simplify(0.25).boundary))
    body.append('<path class="front" d="%s"/>' % line_d(shapely.transform(LINEA, proj).simplify(0.3)))

    def etiqueta(s, cls, size, dy=0):
        c = GEOM[s].representative_point()
        x, y = ll(c.x, c.y)
        return (f'<text class="{cls}" x="{f2(x)}" y="{f2(y + dy)}" font-size="{f2(size)}">{esc(s)}</text>'
                f'<text class="{cls} n" x="{f2(x)}" y="{f2(y + dy + size * 1.05)}" font-size="{f2(size * .85)}">{NB[s]}</text>')

    for s in ('San Nicolás', 'Arrecifes', 'Pilar', 'Luján', 'Quilmes', 'Chascomús'):
        body.append(etiqueta(s, 'sl', 22))

    # recuadros
    def window(b, aspect, pad=0.06):
        x0, y0, x1, y1 = b
        ww, hh = (x1 - x0) * (1 + 2 * pad), (y1 - y0) * (1 + 2 * pad)
        if ww / hh < aspect:
            ww = hh * aspect
        else:
            hh = ww / aspect
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        return [round(mx - ww / 2, 2), round(my - hh / 2, 2), round(ww, 2), round(hh, 2)]

    cx0, cy0 = ll(-58.66, -34.38)
    cx1, cy1 = ll(-58.16, -34.80)
    F_CITY = [1395, 128, 500, 430]
    W_CITY = window((cx0, cy0, cx1, cy1), F_CITY[2] / F_CITY[3], 0.0)
    zc = F_CITY[2] / W_CITY[2]
    for s in ('Ciudad', 'Flores', 'San Isidro', 'Morón'):
        body.append(etiqueta(s, 'slc', 17 / zc, (-9 / zc if s == 'Ciudad' else 0)))
    pb = shapely.transform(GEOM['Patagones'], proj).bounds
    F_PAT = [1632, 1400, 265, 235]
    W_PAT = window(pb, F_PAT[2] / F_PAT[3], 0.18)
    body.append('<rect class="mk" x="%s" y="%s" width="%s" height="%s"/>' % tuple(f2(v) for v in W_CITY))
    INSETS = [
        dict(id='city', label='Ciudad y alrededores', f=F_CITY, win=W_CITY, show=['d', 'out', 'slc'], sd=1.6, so=2.2),
        dict(id='pat', label='Patagones (1 banca)', f=F_PAT, win=W_PAT, show=['d', 'out'], sd=1.4, so=2.2, lx=1790),
    ]

    ds = dict(
        slug='junta_bsas_1827', locale='es-AR', country='Argentina',
        title='Junta de Representantes de Buenos Aires de', year='1827',
        labels=dict(pie1='Voto popular estimado', pie2='', provinces='', results='Resultados · tono: % de los electos'),
        exterior=False, candidates=CAND, sets={'1': dict(label='1827')},
        modes=MODES, insets=INSETS, hemi=HEMI, shade_k=SHADE_K,
        territories=[dict(n=u['n'], p='Buenos Aires, 1827', k=u['k']) for u in U],
    )
    (HERE / 'dataset_1827_poster.json').write_text(json.dumps(ds, ensure_ascii=False), encoding='utf-8')

    # ------------------------------------------------------------ plantilla
    tpl = (ROOT / '.claude/skills/mapa-electoral-wikipedia-1999/assets/template.html').read_text(encoding='utf8')

    def sub(old, new, count=1):
        nonlocal tpl
        assert tpl.count(old) == count, (old[:80], tpl.count(old))
        tpl = tpl.replace(old, new)

    sub('<title>Atlas electoral</title>', '<title>Junta de Representantes de Buenos Aires, 1827</title>')
    sub('style="--v-d:inline;--v-dc:inline;--v-pb:inline;--sd:1.5px;--sp:3px;--so:3.2px"',
        'style="--v-d:inline;--v-out:inline;--v-front:inline;--v-sl:inline;--v-mk:inline;--sd:1.5px;--sp:3px;--so:2.6px"')
    sub('<image id="frontiers" href="{{FRONTIERS}}" x="570" y="100" width="840" height="1540"/>', '<g id="frontiers"></g>')
    sub('#frontiers,.pb,.out,.out2,.antf,.antg,.mal{pointer-events:none}',
        '#frontiers,.pb,.out,.out2,.antf,.antg,.mal,.sl,.slc,.mk,.front{pointer-events:none}\n'
        '.sl,.slc{fill:#3a3a3a;text-anchor:middle;paint-order:stroke;stroke:#fff;stroke-linejoin:round}\n'
        '.sl{display:var(--v-sl,none);stroke-width:4px}.slc{display:var(--v-slc,none);stroke-width:1.1px}\n'
        '.sl.n,.slc.n{fill:#616161}\n'
        '.front{display:var(--v-front,none);fill:none;stroke:#3a3a3a;stroke-width:calc(2.2px / var(--k,1));stroke-dasharray:9 6}\n'
        '.mk{display:var(--v-mk,none);fill:none;stroke:#616261;stroke-width:1.4}')
    i0 = tpl.index('const INSETS=[')
    i1 = tpl.index('];', i0) + 2
    tpl = tpl[:i0] + 'const INSETS=DATA.insets||[];' + tpl[i1:]
    sub('<defs><clipPath id="mapclip"><path clip-rule="evenodd" d="M570 100h840v1540h-840z M570 300h80v185h-80z M570 545h79v159h-79z M1247 785h163v320h-163z M1247 1166h163v452h-163z M985 1200h200v320h-200z"/></clipPath></defs>',
        '<defs><clipPath id="mapclip"><path id="clippath" clip-rule="evenodd" d="M560 100h1360v1549h-1360z"/></clipPath></defs>')
    sub('function drawInsets(){', '''function clipHoles(){
  const R=[560,100,1920,1649];let d="M560 100h1360v1549h-1360z";
  for(const I of INSETS){if(I.noclip)continue;const [x,y,w,h]=I.f;const x0=Math.max(x,R[0]),y0=Math.max(y,R[1]),x1=Math.min(x+w,R[2]),y1=Math.min(y+h,R[3]);
    if(x1>x0&&y1>y0)d+=` M${x0} ${y0}h${x1-x0}v${y1-y0}h${x0-x1}z`;}
  $("#clippath").setAttribute("d",d);
}
function drawInsets(){
  clipHoles();''')
    sub('    if(I.sf)st+=`;--sf:${(I.sf/sc).toFixed(4)}px`;', '    if(I.sf)st+=`;--sf:${(I.sf/sc).toFixed(4)}px`;\n    if(I.so)st+=`;--so:${(I.so/sc).toFixed(4)}px`;')
    sub('function drawExterior(){\n  const g=$("#exterior");g.replaceChildren();',
        'function drawExterior(){\n  const g=$("#exterior");g.replaceChildren();\n  if(DATA.exterior===false){$("#malv").replaceChildren();return;}')
    # leyenda: claves (solo las que se usan en el mapa) y sin sigla (en 1827 no hay emblemas)
    sub('''    y+=h+(idx+1<rows.length&&!LG&&wins[rows[idx+1].code]?5:7);
  });''', '''    y+=h+(idx+1<rows.length&&!LG&&wins[rows[idx+1].code]?5:7);
  });
  if(KEYS){
    y+=(rows.length?22:14);
    KEYS.keys.filter(([k])=>USED(k)).forEach(([col,lab])=>{el("rect",{x:93,y:y-12,width:16,height:14,fill:col,stroke:"#616161","stroke-width":.8},g);el("text",{x:118,y:y,"font-size":15,fill:"#616161"},g,lab);y+=22;});
  }''')
    sub('''  const LG=MODES[MODE].legend;                                   // leyenda propia para mapas de color explícito (coropletas)''',
        '''  const LG0=MODES[MODE].legend;const LG=(LG0&&LG0.stops)?LG0:null;   // leyenda propia para mapas de color explícito (coropletas)
  const KEYS=LG0&&LG0.keys?LG0:null;
  const USED=c=>[...document.querySelectorAll('#B .d')].some(e=>(e.getAttribute("fill")||"").toLowerCase()===c.toLowerCase());
  drawHemi(g);
  ''')
    sub('const rows=(LG&&LG.bars===false)?[]:N.cands;', 'const rows=(LG0&&LG0.bars===false)?[]:N.cands;')
    sub('const lg=C.logo||c.code;', 'const lg=C.logo!=null?C.logo:c.code;')
    sub('$("#pie1").textContent=LAB.pie1;$("#pie2").textContent=LAB.pie2;',
        'const _M=MODES[MODE];$("#pie1").textContent=_M.pie1||LAB.pie1;$("#pie2").textContent=_M.pie2!=null?_M.pie2:LAB.pie2;')
    sub('if(set.subtitle){sub.textContent=set.subtitle;', 'if(MODES[MODE].subtitle||set.subtitle){sub.textContent=MODES[MODE].subtitle||set.subtitle;')
    sub('${r.q!=null?" · "+f2(r.q)+" %":""}', '${r.qtxt?" · "+esc(r.qtxt):r.q!=null?" · "+f2(r.q)+" %":""}')
    sub('<option value="">Todo el país</option>', '<option value="">Toda la provincia</option>')
    sub('placeholder="Buscar departamento…"', 'placeholder="Buscar sección…"')
    # hemiciclo de la Sala en la columna izquierda (donde los atlas nacionales llevan el mini de provincias)
    sub('function drawLegend(N){', '''function drawHemi(g){
  const H=(DATA.hemi||{})[MODE];if(!H)return;
  el("text",{x:290,y:590,"font-size":24,fill:"#616261","text-anchor":"middle"},g,"La Sala: 47 representantes");
  H.pts.forEach(([x,y,c,t])=>{const k=el("circle",{cx:x,cy:y,r:11,fill:c,stroke:"#fff","stroke-width":1.5},g);el("title",{},k,t);});
  const n=H.keys.length,half=Math.ceil(n/2);
  H.keys.forEach(([c,lab,v],i)=>{const col=n>4?(i<half?0:1):0,row=n>4?(i<half?i:i-half):i,x=60+col*250,y=880+row*25;
    el("circle",{cx:x+7,cy:y-5,r:7,fill:c},g);el("text",{x:x+20,y,"font-size":16,fill:"#616161"},g,lab+" "+v);});
}
function drawLegend(N){''')
    tpl = tpl.replace('{{MAIN_S}}', '1').replace('{{MAIN_TX}}', '0').replace('{{MAIN_TY}}', '0')
    out = (tpl.replace('{{MAP}}', ''.join(body)).replace('{{PV}}', '')
           .replace('{{DATA}}', json.dumps(ds, ensure_ascii=False, separators=(',', ':'))).replace('{{MODE}}', 'gan'))
    (HERE / 'atlas_1827_poster.html').write_text(out, encoding='utf8', newline='\n')
    ganan = {m['id']: {} for m in MODES}
    for m in MODES:
        for u in m['units']:
            k = u.get('w') or u.get('fill')
            ganan[m['id']][k] = ganan[m['id']].get(k, 0) + 1
    return dict(poster_kb=round(len(out.encode('utf8')) / 1024), escala=round(S, 1), ganan=ganan,
                torta_junta=[(c['code'], c['pct']) for c in nat_lis['cands']], torta_gob=[(c['code'], c['pct']) for c in nat_gob['cands']])
