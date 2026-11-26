"""Póster de 1816 con la plantilla de los atlas nacionales (estilo Wikipedia 1999), como el de 1827 y el atlas de 1868.

Lo llama build_1816.py al final con sus variables; escribe atlas_1816_poster.html y dataset_1816_poster.json sin tocar el
visor (atlas_1816.html). Dos modos:
- CONGRESO: pueblos que eligieron diputados, tono = proporción de sus diputados que firmó el acta del 9 de julio; Liga de
  los Pueblos Libres, Paraguay, Alto Perú ocupado (rayado: republiqueta), territorios sin control colonial y Malvinas con
  color propio.
- MONARQUÍA: lista de la mayoría de los diputados de cada pueblo en el debate de julio y agosto de 1816 (tono = qué parte).
  Torta y barras: voto popular estimado por lista, solo Buenos Aires (cadena de 1815), como el voto estimado de 1827.
Parches a la plantilla tomados de mapas/mapa1827/poster_1827.py.
"""
import csv as _csv
import html as _html
import json
import math

import numpy as np
import shapely

SHADE_K = [None, 1, .92, .84, .76, .68, .60]
BINS = [40, 50, 60, 70, 80, 90]
CTX_GRIS, SIN_DIP, BEIGE = '#ececec', '#dcdcdc', '#e6dcc3'
PCOL = {'LIGA': '#b4472f', 'PAR': '#9a8a3c', 'OCU': '#6e5f86', 'IND': '#ddd8c8', 'MAL': '#a9a9a9'}
TINT = {k: '#%02x%02x%02x' % tuple(round(255 + (int(PCOL[k][i:i + 2], 16) - 255) * .3) for i in (1, 3, 5))
        for k in ('LIGA', 'PAR', 'OCU')}
RL = {'LIGA': (55, -120), 'OCU': (-45, -40)}           # corrimiento de los rótulos de región
CIU_W = (7, 3.2, 3, 4.6)                                # ventana de la ciudad alrededor de su centro (px del póster)
PROT = {'LIGA': 'Liga de los Pueblos Libres (Artigas)', 'PAR': 'Paraguay, independiente de hecho',
        'OCU': 'Alto Perú en poder realista', 'IND': 'Sin control colonial', 'MAL': 'Malvinas (abandonadas en 1811)'}


def construir(g):
    HERE, ROOT = g['HERE'], g['ROOT']
    GEOM, ORDEN, CAT, DIPU, DIP = g['GEOM'], g['ORDEN'], g['CAT'], g['DIPU'], g['DIP']
    REPQ, NOTA_U, CTX, TODO, VPOP = g['REPQ'], g['NOTA_U'], g['CTX'], g['TODO'], g['VPOP']
    LCOL, LROT, BASE, COL = g['LCOL'], g['LROT'], g['BASE'], g['COL']
    esc = _html.escape

    # ------------------------------------------------------------ proyección lineal sobre la Albers del visor
    bx0, by0, bx1, by1 = TODO.bounds
    S = min(1000 / (bx1 - bx0), 1490 / (by1 - by0))
    X0 = 640 + (1000 - (bx1 - bx0) * S) / 2
    Y0 = 128

    def ll(x, y):
        return ((x - bx0) * S + X0, (by1 - y) * S + Y0)

    def proj(a):
        a = np.asarray(a, float).copy()
        a[:, 0] = (a[:, 0] - bx0) * S + X0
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

    U = list(ORDEN)
    # cobertura limpia (cobertura.py) simplificada en metros, así no se abren rendijas; después a coordenadas del póster
    G = [shapely.transform(x, proj) for x in shapely.coverage_simplify([GEOM[u] for u in U], 0.3 / S)]
    # Buenos Aires se ve en dos recuadros con zoom: su relleno sale de la simplificación fina (0,04 px, como las mesas). Su
    # borde con los vecinos difiere del de ellos en menos de 0,3 px del póster (no se nota en el mapa grande).
    _fino = shapely.coverage_simplify([GEOM[u] for u in U], 0.04 / S)
    G[U.index('Buenos Aires')] = shapely.transform(_fino[U.index('Buenos Aires')], proj)
    U_MES = []
    MES_COL, MES_RESTO = g['MES_COL'], '#d6d6d6'

    def hex2(h):
        return [int(h[i:i + 2], 16) for i in (1, 3, 5)]

    def rgb(c):
        return '#%02x%02x%02x' % tuple(max(0, min(255, round(v))) for v in c)

    def shade(base, i):
        c = hex2(base)
        return rgb([v + (255 - v) * .15 for v in c]) if i == 0 else rgb([v * SHADE_K[i] for v in c])

    defs = ['<defs>']

    def rayado(pid, fondo, raya, ancho=6.0, grueso=None):
        grueso = grueso or ancho / 2
        defs.append(f'<pattern id="{pid}" patternUnits="userSpaceOnUse" width="{ancho}" height="{ancho}" patternTransform="rotate(45)">'
                    f'<rect width="{ancho}" height="{ancho}" fill="{fondo}"/><rect width="{f2(grueso)}" height="{ancho}" fill="{raya}"/></pattern>')
        return f'url(#{pid})'

    REPQ_PAT = rayado('h_repq', PCOL['OCU'], 'rgba(255,255,255,.75)', 7, 1.6)
    EMPATE = rayado('h_emp', '#8c8c8c', 'rgba(255,255,255,.7)', 6, 1.6)

    CAND = {
        'FIR': dict(n='Firmaron el acta', sub='9 de julio de 1816', base=COL['REP'], logo=''),
        'AUS': dict(n='Ausentes el 9 de julio', sub='Electos que no firmaron', base=COL['AUS'], logo=''),
        'A': dict(n='Incaica', sub='Monarquía con el Inca', base=LCOL['A'], logo=''),
        'B': dict(n='Sin el Inca', sub='Monarquía constitucional', base=LCOL['B'], logo=''),
        'C': dict(n='Consultar', sub='A los pueblos, o república', base=LCOL['C'], logo=''),
        'D': dict(n='Sin postura', sub='Sin dato o ausentes', base=LCOL['D'], logo=''),
        'NOD': dict(n='Otros nombres', sub='No salieron diputados', base='#8f8f8f', logo=''),
        'FUE': dict(n='No electores', sub='Votos a quien no fue elector', base='#c2577a', logo=''),
    }

    def filas_dip(u, mon):
        out = []
        for d in DIPU.get(u, []):
            t = 'firmó' if d['firmo'] == 'si' else 'ausente: ' + d['ausencia']
            if mon:
                t = f"{LROT[d['lista']]} ({BASE[d['base']]})" + ('' if d['firmo'] == 'si' else ' · ' + t)
            out.append([d['diputado'], t])
        return out

    def nota(u):
        t = PROT.get(CAT[u], '')
        if REPQ.get(u):
            t += (' · ' if t else '') + 'Republiqueta (guerrilla patriota) en 1815-1816: ' + ', '.join(sorted(REPQ[u])) + '.'
        for n in dict.fromkeys(NOTA_U.get(u, [])):
            t += (' ' if t else '') + n
        return t

    # ------------------------------------------------------------ CONGRESO
    units_con = []
    for u in U:
        c = CAT[u]
        r = dict(note=nota(u), lines=[])
        dd = DIPU.get(u, [])
        if dd:
            f = sum(d['firmo'] == 'si' for d in dd)
            r['sections'] = [dict(title='Diputados', rows=filas_dip(u, False))]
            r['metrics'] = [['Diputados', str(len(dd))], ['Firmaron', str(f)]]
            r['lines'] = [['FIR', f, round(100 * f / len(dd), 2)], ['AUS', len(dd) - f, round(100 * (len(dd) - f) / len(dd), 2)]]
            w = 'FIR' if f >= len(dd) - f and f else 'AUS'
            q = 100 * (f if w == 'FIR' else len(dd) - f) / len(dd)
            r.update(w=w, q=round(q, 2), qtxt=f'{f} de {len(dd)} firmaron')
        else:
            r['fill'] = REPQ_PAT if c == 'OCU' and REPQ.get(u) else PCOL[c]
        units_con.append(r)

    nf = sum(d['firmo'] == 'si' for d in DIP)
    nat_con = dict(cands=[dict(code='FIR', votes=nf, pct=round(100 * nf / 35, 2)), dict(code='AUS', votes=35 - nf, pct=round(100 * (35 - nf) / 35, 2))],
                   slices=[dict(code='FIR', v=nf), dict(code='AUS', v=35 - nf)], partp=None,
                   metrics=[['Diputados', '35'], ['Firmaron', str(nf)], ['Pueblos', '16']])
    keys_con = [[PCOL['LIGA'], PROT['LIGA']], [PCOL['PAR'], PROT['PAR']], [PCOL['OCU'], PROT['OCU']],
                [REPQ_PAT, 'Rayado: con republiqueta en 1815-1816'], [PCOL['IND'], 'Sin control colonial (pueblos indígenas)'],
                [PCOL['MAL'], PROT['MAL']], [CTX_GRIS, 'Chile, Perú y América portuguesa']]

    # ------------------------------------------------------------ MONARQUÍA
    units_mon = []
    for u in U:
        dd = DIPU.get(u, [])
        r = dict(note=nota(u), lines=[])
        if not dd:
            r['fill'] = PCOL['MAL'] if CAT[u] == 'MAL' else TINT.get(CAT[u], SIN_DIP)
            units_mon.append(r)
            continue
        cnt = {}
        for d in dd:
            cnt[d['lista']] = cnt.get(d['lista'], 0) + 1
        r['sections'] = [dict(title='Diputados y su postura', rows=filas_dip(u, True))]
        r['metrics'] = [['Diputados', str(len(dd))]] + [[LROT[l].split(',')[0], str(cnt[l])] for l in 'ABCD' if l in cnt]
        r['lines'] = sorted([[l, n, round(100 * n / len(dd), 2)] for l, n in cnt.items()], key=lambda x: -x[1])
        sin_d = {l: n for l, n in cnt.items() if l != 'D'}
        if not sin_d:
            r.update(w='D', q=100.0, qtxt=f'{len(dd)} de {len(dd)} sin postura conocida')
        else:
            top = sorted(sin_d.items(), key=lambda x: -x[1])
            if len(top) > 1 and top[0][1] == top[1][1]:
                r['fill'] = EMPATE
            else:
                l, n = top[0]
                r.update(w=l, q=round(100 * n / len(dd), 2), qtxt=f'{n} de {len(dd)} diputados')
        if u == 'Buenos Aires':
            r['note'] += (f" Voto popular estimado (1815, en la ciudad votos por candidato ÷ 12): de {VPOP['total']:.0f} votos, "
                          f"{VPOP['B']:.0f} llegan a diputados de la lista B, {VPOP['no']:.0f} a nombres que no salieron diputados y "
                          f"{VPOP['fuera']:.0f} a quienes no salieron electores. Fuera de las mesas de 1815, en gris.")
            r.pop('w', None)
            r['fill'] = MES_RESTO
        units_mon.append(r)

    # barras: bancas por lista; torta: voto popular estimado de Buenos Aires (como el póster de 1827)
    cl = {l: sum(d['lista'] == l for d in DIP) for l in 'ABCD'}
    cands_m = sorted([dict(code=l, votes=cl[l], pct=round(100 * cl[l] / 35, 2)) for l in 'ABCD'], key=lambda c: -c['votes'])
    pie = [('B', VPOP['B']), ('NOD', VPOP['no']), ('FUE', VPOP['fuera'])]
    # leyenda bajo la torta: porcentaje de cada porción con su color, y participación de Galimberti (2021, cuadros 1 y 7):
    # votantes de 1815 (campaña: la elección más concurrida de cada mesa, 18 de 23 mesas; ciudad: el más votado, piso) sobre
    # la población de 1815. No había padrón: es sobre habitantes, y es un piso.
    tot_pie = sum(v for _, v in pie)
    with open(ROOT / 'transcripciones/1815/mesas_1815.csv', encoding='utf-8') as fh:
        vot_campa = sum(int(r['votantes']) for r in _csv.DictReader(fh) if r['votantes'].isdigit())
    assert vot_campa == 2718, vot_campa
    VOT, POB = dict(campa=vot_campa, ciudad=177), dict(campa=41117, ciudad=49737)
    pp = lambda a, b: f'{100 * a / b:.1f}'.replace('.', ',')
    miles = lambda n: f'{n:,}'.replace(',', '.')
    pieleg = dict(items=[[CAND[c]['base'], {'B': 'Lista B', 'NOD': 'Otros nombres', 'FUE': 'No electores'}[c],
                          pp(v, tot_pie) + ' %'] for c, v in pie],
                  part=[f"Participación: {pp(sum(VOT.values()), sum(POB.values()))} % de la población (al menos)",
                        f"{miles(sum(VOT.values()))} votantes de {miles(sum(POB.values()))} hab. · campaña "
                        f"{pp(VOT['campa'], POB['campa'])} %, ciudad {pp(VOT['ciudad'], POB['ciudad'])} % (Galimberti)"])
    nat_mon = dict(cands=cands_m, slices=[dict(code=c, v=round(v)) for c, v in pie if v], partp=None,
                   metrics=[['Incaica', str(cl['A'])], ['Sin el Inca', str(cl['B'])], ['Consultar', str(cl['C'])], ['Sin dato', str(cl['D'])]])
    keys_mon = [[LCOL['B'], 'Mesa de Buenos Aires (1815): tono = parte de su voto que llega a B', 1],
                [MES_COL['NO'], 'Mesa cuyos votos fueron a quienes no salieron electores'],
                [MES_COL['SD'], 'Mesa sin votos por candidato con nombre'], [MES_COL['SE'], 'Partido sin elección en 1815'],
                [EMPATE, 'Empate entre listas (Mendoza, Tucumán)'],
                [TINT['LIGA'], 'Liga de los Pueblos Libres, sin diputados'], [TINT['PAR'], 'Paraguay, independiente de hecho'],
                [TINT['OCU'], 'Alto Perú en poder realista, sin diputado'], [SIN_DIP, 'Sin control colonial (pueblos indígenas)'],
                [PCOL['MAL'], PROT['MAL']]]

    # ------------------------------------------------------------ mesas de Buenos Aires (1815): unidades extra, solo en INCA
    for r in g['MES'].itertuples():
        t = r.total or 0
        nombre = 'Fuera de las mesas de 1815' if r.mesa == '_resto' else r.mesa
        rc = dict(hide=True, fill='none', lines=[], note='')
        rm = dict(note='Mesa de 1815 (ver el atlas de Buenos Aires 1815).', lines=[])
        if r.mesa == '_resto':
            rm.update(fill=MES_RESTO, note='Buenos Aires fuera de las mesas de 1815.')
        else:
            rm['fill'] = r.fill
            if t:
                rm['lines'] = [[c, round(v, 1), round(100 * v / t, 2)] for c, v in (('B', r.B), ('NOD', r.no), ('FUE', r.fuera)) if v]
                rm['metrics'] = [['Votos (ciudad: ÷ 12)' if r.mesa == 'Ciudad' else 'Votos', f'{round(t):,}'.replace(',', '.')]]
                rm['qtxt'] = f'{round(100 * r.B / t)} % llega a la lista B'
            else:
                rm['note'] = ('Partido sin elección en 1815. ' if r.fill == MES_COL['SE'] else 'Sin votos por candidato con nombre. ') + rm['note']
        units_con.append(rc)
        units_mon.append(rm)
        U_MES.append('Mesa · ' + nombre)

    prov = {'Provincias Unidas, 1816': dict(lines=[[c['code'], c['votes'], c['pct']] for c in nat_con['cands']], w='FIR',
                                            q=nat_con['cands'][0]['pct'], metrics=nat_con['metrics'], note='')}
    prov_mon = {'Provincias Unidas, 1816': dict(lines=[[c['code'], c['votes'], c['pct']] for c in cands_m], w=cands_m[0]['code'],
                                                q=cands_m[0]['pct'], metrics=nat_mon['metrics'], note='Diputados por lista.')}
    NOTA = ('Congreso de las Provincias Unidas en Sudamérica (Tucumán, 1816). Jurisdicciones de 1808 del HGIS de las Indias '
            '(Stangl, doi:10.7910/DVN/YPEU5E, CC BY-NC-SA) agrupadas en los pueblos que eligieron diputados; límites de 1808, no de 1816. '
            'Diputados, firmas y ausencias de la Wikipedia en español. Posturas en el debate de la monarquía (julio y agosto de 1816): '
            'El Redactor del Congreso, Pérez Guilhou (1966), Fraga (2016), Souto (2016), el informe de Sáenz (Ravignani), Durán (2016) y '
            'Aroca; no hubo votación nominal y cada diputado va a la lista más cercana a su postura. Voto popular: solo Buenos Aires '
            'conserva votos primarios (1815); cada voto sigue a su elector y se reparte en los siete nombres de su boleta en la Junta.')
    MODES = [
        dict(id='gan', tile='FIRMAS', note=NOTA, subtitle='9 jul. 1816 · firmantes del acta', units=units_con, prov=prov,
             national=nat_con, legend=dict(keys=keys_con), pie1='Diputados electos', pie2='Firmaron el acta del 9 de julio'),
        dict(id='mon', tile='INCA', note=NOTA, subtitle='jul.-ago. 1816 · Inca o no', units=units_mon, prov=prov_mon,
             national=nat_mon, legend=dict(keys=keys_mon, y0=990), pieleg=pieleg, pie1='Voto popular estimado, Buenos Aires',
             pie2='Mesas de 1815 (ciudad: votos ÷ 12)'),
    ]

    # ------------------------------------------------------------ hemiciclo de 35
    pts = g['asientos']()
    k = 1.12

    def hemi(orden, clave, col, rot):
        dd = sorted(DIP, key=lambda d: (orden.index(clave(d)), d['unidad']))
        out = [[round(48 + x * k, 1), round(612 + y * k, 1), col(d), f"{d['diputado']} ({d['unidad']}): {rot(d)}"] for (x, y), d in zip(pts, dd)]
        n = {}
        for d in dd:
            n[clave(d)] = n.get(clave(d), 0) + 1
        return out, n

    p_con, n_con = hemi(['si', 'no'], lambda d: d['firmo'], lambda d: COL['REP'] if d['firmo'] == 'si' else COL['AUS'],
                        lambda d: 'firmó' if d['firmo'] == 'si' else 'ausente: ' + d['ausencia'])
    p_mon, n_mon = hemi(list('ACBD'), lambda d: d['lista'], lambda d: LCOL[d['lista']], lambda d: f"{LROT[d['lista']]} ({BASE[d['base']]})")
    HEMI = dict(gan=dict(pts=p_con, keys=[[COL['REP'], 'Firmaron', n_con['si']], [COL['AUS'], 'Ausentes', n_con['no']]]),
                mon=dict(pts=p_mon, keys=[[LCOL[l], LROT[l], n_mon[l]] for l in 'ACBD']))

    # ------------------------------------------------------------ SVG
    body = [''.join(defs) + '</defs>']
    for r in CTX.itertuples():
        body.append('<path class="ctx" d="%s"/>' % geom_d(shapely.transform(r.geometry, proj).simplify(0.4)))
    for i, gg in enumerate(G):
        body.append('<path class="d" data-i="%d" d="%s"/>' % (i, geom_d(gg)))
    GM = [shapely.transform(x, proj) for x in shapely.coverage_simplify(list(g['MES'].geometry), 0.04 / S)]
    for k, gg in enumerate(GM):
        body.append('<path class="d dm" data-i="%d" d="%s"/>' % (len(U) + k, geom_d(gg)))
    # contorno: 0,3 px en el mapa grande; dentro de la zona de Buenos Aires (recuadros con zoom ×10 a ×30), 0,02 px
    _borde = shapely.transform(TODO, proj).boundary
    _caja = shapely.box(*shapely.transform(GEOM['Buenos Aires'], proj).bounds).buffer(8)
    def _lineas(x):
        return shapely.MultiLineString([p for p in shapely.get_parts(shapely.get_parts(x)) if p.geom_type == 'LineString'])
    body.append('<path class="out" d="%s"/>' % (line_d(_lineas(_borde.difference(_caja)).simplify(0.3))
                                                + line_d(_lineas(_borde.intersection(_caja)).simplify(0.02))))
    for r in CTX.itertuples():
        c = r.geometry.representative_point()
        x, y = ll(c.x, c.y)
        x = min(max(x, 700), 1850)
        body.append(f'<text class="cl" x="{f2(x)}" y="{f2(y)}" font-size="26">{esc(r.nombre)}</text>')

    def etiqueta(u, size, dx=0, dy=0, cls='sl'):
        c = GEOM[u].representative_point()
        x, y = ll(c.x, c.y)
        return f'<text class="{cls}" x="{f2(x + dx)}" y="{f2(y + dy)}" font-size="{f2(size)}">{esc(u)}</text>'

    body.append(etiqueta('Paraguay', 13, 0, 17, cls='sl rl2').replace('>Paraguay<', '>(independiente)<'))
    for u in ('Buenos Aires', 'Córdoba', 'Tucumán', 'Salta', 'Mendoza', 'Paraguay', 'Banda Oriental', 'Entre Ríos', 'Santa Fe',
              'Corrientes', 'Santiago del Estero', 'Catamarca', 'La Rioja', 'San Juan', 'San Luis', 'Jujuy'):
        body.append(etiqueta(u, 17, *{'Catamarca': (-22, 18), 'Santiago del Estero': (12, -6)}.get(u, (0, 0))))

    def region(cats, texto, size=19, dx=0, dy=0):
        z = shapely.unary_union([GEOM[u] for u in U if CAT[u] in cats])
        if z.geom_type == 'MultiPolygon':
            z = max(z.geoms, key=lambda p: p.area)
        c = z.representative_point()
        x, y = ll(c.x, c.y)
        t = ''.join(f'<tspan x="{f2(x + dx)}" dy="{0 if i == 0 else size * 1.1:.1f}">{esc(l)}</tspan>'
                    for i, l in enumerate(texto.split('|')))
        return f'<text class="rl" x="{f2(x + dx)}" y="{f2(y + dy)}" font-size="{size}">{t}</text>'

    body.append(region(('LIGA',), 'Liga de los|Pueblos Libres', 19, *RL['LIGA']))
    body.append(region(('OCU',), 'Alto Perú|en poder realista', 19, *RL['OCU']))

    def window(b, aspect, pad=0.06):
        x0, y0, x1, y1 = b
        ww, hh = (x1 - x0) * (1 + 2 * pad), (y1 - y0) * (1 + 2 * pad)
        if ww / hh < aspect:
            ww = hh * aspect
        else:
            hh = ww / aspect
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        return [round(mx - ww / 2, 2), round(my - hh / 2, 2), round(ww, 2), round(hh, 2)]

    # recuadro del Alto Perú (Charcas, Chichas, Mizque, Tarija, Cochabamba y vecinos)
    alto = shapely.unary_union([GEOM[u] for u in ('Charcas', 'Chichas', 'Mizque', 'Tarija', 'Cochabamba', 'Potosí')])
    F_ALTO = [1395, 128, 500, 470]
    W_ALTO = window(shapely.transform(alto, proj).bounds, F_ALTO[2] / F_ALTO[3], 0.05)
    za = F_ALTO[2] / W_ALTO[2]
    for u in ('Charcas', 'Chichas', 'Mizque', 'Tarija', 'Cochabamba', 'Potosí'):
        body.append(etiqueta(u, 15 / za, cls='slc'))
    body.append('<rect class="mk" x="%s" y="%s" width="%s" height="%s"/>' % tuple(f2(v) for v in W_ALTO))
    mb = [shapely.transform(x, proj) for x, m in zip(g['MES'].geometry, g['MES'].mesa) if m not in ('_resto', 'Patagones')]
    F_BA = [1440, 690, 455, 430]
    W_BA = window(shapely.unary_union(mb).bounds, F_BA[2] / F_BA[3], 0.03)
    cc = shapely.transform(g['MES'][g['MES'].mesa == 'Ciudad'].geometry.iloc[0], proj).centroid
    F_CIU = [1440, 1180, 455, 250]
    W_CIU = window((cc.x - CIU_W[0], cc.y - CIU_W[1], cc.x + CIU_W[2], cc.y + CIU_W[3]), F_CIU[2] / F_CIU[3], 0)
    body.append('<rect class="mk" x="%s" y="%s" width="%s" height="%s"/>' % tuple(f2(v) for v in W_BA))
    zb, zc = F_BA[2] / W_BA[2], F_CIU[2] / W_CIU[2]
    MESR = {'Salto': (0, 0), 'Pergamino': (0, 0), 'San Antonio de Areco': (0, 0), 'Arrecifes': (0, 0),
            'San Vicente, Ranchos, Monte y Chascomús': (0, 0)}

    def punto(geo, w):                                   # punto del rótulo dentro de la ventana del recuadro
        x0, y0, ww, hh = w
        z = geo.intersection(shapely.box(x0 + ww * .08, y0 + hh * .08, x0 + ww * .92, y0 + hh * .92))
        return (z if not z.is_empty else geo).representative_point()

    for r in g['MES'].itertuples():
        gp = shapely.transform(r.geometry, proj)
        c = punto(gp, W_BA)
        if r.mesa in MESR:
            t = {'San Vicente, Ranchos, Monte y Chascomús': 'San Vicente, Ranchos…', 'San Antonio de Areco': 'Areco',
                 'San José de Flores': 'Flores'}.get(r.mesa, r.mesa)
            body.append(f'<text class="slb" x="{f2(c.x)}" y="{f2(c.y)}" font-size="{f2(13 / zb)}" style="stroke-width:{f2(3 / zb)}px">{esc(t)}</text>')
        if r.mesa in ('Ciudad', 'San José de Flores', 'San Isidro', 'Morón y Matanza', 'Magdalena y Quilmes', 'Las Conchas', 'San Fernando'):
            t = {'San José de Flores': 'Flores', 'Magdalena y Quilmes': 'Magdalena y Q.'}.get(r.mesa, r.mesa)
            c = punto(gp, W_CIU)
            body.append(f'<text class="slm" x="{f2(c.x)}" y="{f2(c.y)}" font-size="{f2(13 / zc)}" style="stroke-width:{f2(3 / zc)}px">{esc(t)}</text>')
    INSETS = [dict(id='alto', label='Alto Perú', f=F_ALTO, win=W_ALTO, show=['d', 'out', 'slc'], sd=1.4, so=2.2),
              dict(id='ba', label='Buenos Aires por mesa (1815)', f=F_BA, win=W_BA, show=['d', 'out', 'slb'], sd=1.2, so=2),
              dict(id='ciu', label='Ciudad y alrededores', f=F_CIU, win=W_CIU, show=['d', 'out', 'slm'], sd=1.2, so=2)]

    ds = dict(
        slug='congreso_tucuman_1816', locale='es-AR', country='Provincias Unidas',
        title='Congreso de las Provincias Unidas de', year='1816',
        labels=dict(pie1='Diputados electos', pie2='', provinces='', results='Resultados · tono: % de los diputados'),
        exterior=False, candidates=CAND, sets={'1': dict(label='1816')},
        modes=MODES, insets=INSETS, hemi=HEMI, shade_k=SHADE_K,
        territories=[dict(n=u, p='Provincias Unidas, 1816', k=PROT.get(CAT[u], 'pueblo con diputados')) for u in U]
                    + [dict(n=u, p='Provincias Unidas, 1816', k='mesa de 1815') for u in U_MES],
    )
    (HERE / 'dataset_1816_poster.json').write_text(json.dumps(ds, ensure_ascii=False), encoding='utf-8')

    # ------------------------------------------------------------ plantilla (parches de poster_1827)
    tpl = (ROOT / '.claude/skills/mapa-electoral-wikipedia-1999/assets/template.html').read_text(encoding='utf8')

    def sub(old, new, count=1):
        nonlocal tpl
        assert tpl.count(old) == count, (old[:80], tpl.count(old))
        tpl = tpl.replace(old, new)

    sub('<title>Atlas electoral</title>', '<title>Congreso de Tucumán, 1816</title>')
    sub('style="--v-d:inline;--v-dc:inline;--v-pb:inline;--sd:1.5px;--sp:3px;--so:3.2px"',
        'style="--v-d:inline;--v-out:inline;--v-sl:inline;--v-mk:inline;--v-ctx:inline;--sd:1.2px;--sp:3px;--so:2.6px"')
    sub('<image id="frontiers" href="{{FRONTIERS}}" x="570" y="100" width="840" height="1540"/>', '<g id="frontiers"></g>')
    sub('#frontiers,.pb,.out,.out2,.antf,.antg,.mal{pointer-events:none}',
        '#frontiers,.pb,.out,.out2,.antf,.antg,.mal,.sl,.slc,.mk,.ctx,.cl{pointer-events:none}\n'
        '.ctx{display:var(--v-ctx,none);fill:' + CTX_GRIS + ';stroke:#bdbdbd;stroke-width:calc(1px / var(--k,1))}\n'
        '.cl{display:var(--v-ctx,none);fill:#8a8a8a;font-style:italic;text-anchor:middle}\n'
        '.sl,.slc{fill:#3a3a3a;text-anchor:middle;paint-order:stroke;stroke:#fff;stroke-linejoin:round}\n'
        '.sl{display:var(--v-sl,none);stroke-width:3.5px}.slc{display:var(--v-slc,none);stroke-width:1px}\n'
        '.mk{display:var(--v-mk,none);fill:none;stroke:#616261;stroke-width:1.4}\n'
        '.rl{fill:#3f3f3f;font-style:italic;font-weight:600;text-anchor:middle;paint-order:stroke;stroke:rgba(255,255,255,.85);'
        'stroke-width:3.5px;stroke-linejoin:round;pointer-events:none;display:var(--v-sl,none)}\n'
        '.rl2{font-style:italic}\n'
        '.slb,.slm{fill:#3a3a3a;text-anchor:middle;paint-order:stroke;stroke:#fff;stroke-linejoin:round;pointer-events:none}\n'
        '.slb{display:var(--v-slb,none);stroke-width:' + f2(3 / (455 / 1)) + 'px}.slm{display:var(--v-slm,none)}\n'
        '.dm{stroke-width:calc(var(--sd,2px) / var(--k,1) / 3)}')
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
    sub('''    y+=h+(idx+1<rows.length&&!LG&&wins[rows[idx+1].code]?5:7);
  });''', '''    y+=h+(idx+1<rows.length&&!LG&&wins[rows[idx+1].code]?5:7);
  });
  if(KEYS){
    y=KEYS.y0||y+(rows.length?22:14);
    KEYS.keys.filter(([k,,f])=>f||USED(k)).forEach(([col,lab])=>{el("rect",{x:93,y:y-12,width:16,height:14,fill:col,stroke:"#616161","stroke-width":.8},g);el("text",{x:118,y:y,"font-size":15,fill:"#616161"},g,lab);y+=22;});
  }''')
    sub('''  const LG=MODES[MODE].legend;                                   // leyenda propia para mapas de color explícito (coropletas)''',
        '''  const LG0=MODES[MODE].legend;const LG=(LG0&&LG0.stops)?LG0:null;   // leyenda propia para mapas de color explícito (coropletas)
  const KEYS=LG0&&LG0.keys?LG0:null;
  const USED=c=>c==="''' + CTX_GRIS + '''"||[...document.querySelectorAll('#B .d')].some(e=>(e.getAttribute("fill")||"").toLowerCase()===c.toLowerCase());
  drawHemi(g);
  ''')
    sub('const rows=(LG&&LG.bars===false)?[]:N.cands;', 'const rows=(LG0&&LG0.bars===false)?[]:N.cands;')
    sub('const lg=C.logo||c.code;', 'const lg=C.logo!=null?C.logo:c.code;')
    sub('$("#pie1").textContent=LAB.pie1;$("#pie2").textContent=LAB.pie2;',
        'const _M=MODES[MODE];$("#pie1").textContent=_M.pie1||LAB.pie1;$("#pie2").textContent=_M.pie2!=null?_M.pie2:LAB.pie2;')
    sub('if(set.subtitle){sub.textContent=set.subtitle;', 'if(MODES[MODE].subtitle||set.subtitle){sub.textContent=MODES[MODE].subtitle||set.subtitle;')
    sub('${r.q!=null?" · "+f2(r.q)+" %":""}', '${r.qtxt?" · "+esc(r.qtxt):r.q!=null?" · "+f2(r.q)+" %":""}')
    sub('<option value="">Todo el país</option>', '<option value="">Todos los pueblos</option>')
    sub('placeholder="Buscar departamento…"', 'placeholder="Buscar pueblo…"')
    sub('function drawLegend(N){', '''function drawPieLeg(g){
  const PL=MODES[MODE].pieleg;if(!PL)return;
  PL.items.forEach(([c,lab,p],i)=>{const x=[52,182,372][i],y=512;
    el("rect",{x,y:y-12,width:14,height:14,fill:c},g);
    const t=el("text",{x:x+20,y,"font-size":16,fill:"#616161"},g,lab+" ");el("tspan",{"font-weight":700,fill:c},t,p);});
  PL.part.forEach((s,i)=>el("text",{x:52,y:537+i*17,"font-size":i?13:15,fill:"#616161","font-style":i?"italic":"normal"},g,s));
}
function drawHemi(g){
  drawPieLeg(g);
  const H=(DATA.hemi||{})[MODE];if(!H)return;
  el("text",{x:290,y:590,"font-size":24,fill:"#616261","text-anchor":"middle"},g,"El Congreso: 35 diputados");
  H.pts.forEach(([x,y,c,t])=>{const k=el("circle",{cx:x,cy:y,r:10,fill:c,stroke:"#fff","stroke-width":1.5},g);el("title",{},k,t);});
  H.keys.forEach(([c,lab,v],i)=>{const x=60,y=880+i*25;
    el("circle",{cx:x+7,cy:y-5,r:7,fill:c},g);el("text",{x:x+20,y,"font-size":16,fill:"#616161"},g,lab+" "+v);});
}
function drawLegend(N){''')
    sub('e.setAttribute("fill",c);e.style.stroke=sol?c:"";}',
        'e.setAttribute("fill",c);e.style.stroke=sol?c:"";e.style.display=recOf(MODE,i).hide?"none":"";}')
    tpl = tpl.replace('{{MAIN_S}}', '1').replace('{{MAIN_TX}}', '0').replace('{{MAIN_TY}}', '0')
    out = (tpl.replace('{{MAP}}', ''.join(body)).replace('{{PV}}', '')
           .replace('{{DATA}}', json.dumps(ds, ensure_ascii=False, separators=(',', ':'))).replace('{{MODE}}', 'gan'))
    (HERE / 'atlas_1816_poster.html').write_text(out, encoding='utf8', newline='\n')
    ganan = {m['id']: {} for m in MODES}
    for m in MODES:
        for u in m['units']:
            kk = u.get('w') or u.get('fill')
            ganan[m['id']][kk] = ganan[m['id']].get(kk, 0) + 1
    return dict(poster_kb=round(len(out.encode('utf8')) / 1024), escala=S, ganan=ganan,
                torta_mon=[(c['code'], c['pct']) for c in cands_m])
