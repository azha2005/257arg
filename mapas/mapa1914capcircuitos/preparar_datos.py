"""Prepara los datos de Capital Federal 1914 por circuito (diputados nacionales, 22-mar-1914).

Fuentes:
- La Vanguardia, 25-mar a 2-abr-1914, tapas («El escrutinio», cuadros por circuito):
  transcripción y auditoría en transcripciones/busqueda1914/lv1914_circuitos/ (base_larga.csv).
- Cantón-Jorrat CD planilla 34 (CF1914DIV): inscriptos, votantes y votos por sección.
- Geometría: caba_circuitos.shp (209 circuitos históricos pre-2008), la misma del atlas 1916.

python transcripciones/busqueda1914/lv1914_circuitos/consolidar.py
python mapas/mapa1914capcircuitos/preparar_datos.py
python mapas/mapa1914capcircuitos/build_1914_cap_circuitos.py
"""
import csv, json, os, collections, re
import shapefile
from shapely.geometry import shape, Polygon, MultiPolygon, LineString, MultiLineString
from shapely.ops import unary_union, polylabel

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
BASE = os.path.join(RAIZ, 'transcripciones', 'busqueda1914', 'lv1914_circuitos', 'base_larga.csv')
SHP_209 = os.path.join(RAIZ, 'geometria', 'catalogo_shp', 'sin_fecha_verificada', 'circuitos_y_auxiliares',
                       'caba_circuitos_a537d25927', 'caba_circuitos.shp')
DS1916 = os.path.join(RAIZ, 'mapas', 'mapa1916capcircuitos', 'dataset_1916_cap_circuitos.json')
CANTON_CSV = os.path.join(RAIZ, 'datos', 'canton_ciudad', 'cd_largo.csv')

SECCIONES = {1: 'Vélez Sársfield', 2: 'San Cristóbal Sud', 3: 'Santa Lucía', 4: 'San Juan Evangelista',
             5: 'San José de Flores', 6: 'San Carlos Sud', 7: 'San Carlos Norte', 8: 'San Cristóbal Norte',
             9: 'Balvanera Oeste', 10: 'Balvanera Sud', 11: 'Balvanera Norte', 12: 'Concepción', 13: 'Monserrat',
             14: 'San Nicolás', 15: 'San Bernardo', 16: 'Belgrano', 17: 'Palermo', 18: 'Las Heras', 19: 'Pilar',
             20: 'Socorro'}
PARTIDOS = ['PS', 'UCR', 'UC', 'PC']
ORDEN = {  # orden de lista en el cuadro (cabeza primero)
    'PS': ['Francisco Cúneo', 'Mario Bravo', 'Nicolás Repetto', 'Enrique Dickmann', 'Antonio De Tomaso',
           'Antonio Zaccagnini', 'Ángel M. Giménez'],
    'UCR': ['Joaquín Castellanos', 'Tomás de Veyga', 'Tomás Le Bretón', 'José M. Giuffra', 'Eliseo F. Canaveri',
            'Juan J. Serrato', 'Atilio Larco'],
    'UC': ['Francisco J. Beazley', 'Luis E. Zuberbühler', 'Ernesto Bosch', 'Carlos Ibarguren', 'José F. Uriburu',
           'Luis Baibiene', 'Juan Carlos Cruz'],
    'PC': ['Rosendo M. Fraga', 'Carlos Rodríguez Larreta', 'Luis J. Dellepiane', 'Joaquín M. Cullen',
           'Enrique Palacio', 'Horacio Beccar Varela', 'Mario Gorostarzu'],
}
# Acta oficial definitiva de la Junta Escrutadora (6-abr-1914, exp. 13-D-1914 + La Vanguardia 6-7 abr. p. 5),
# incluyendo las 19 urnas de las elecciones complementarias del 5-abr-1914.
ACTA_13D = {
    'PS': 44335,   # Nicolás Repetto (Bravo 43.784, De Tomaso 43.141, Cúneo 43.094, Giménez 41.792, Zaccagnini 41.351, Dickmann 41.141)
    'UCR': 38722,  # Joaquín Castellanos (De Veyga 36.672, Le Bretón 35.518, Canaveri 34.764, Serrato 34.422, Giuffra 34.345, Larco 33.156)
    'UC': 20222,   # Francisco J. Beazley (Ibarguren 17.568, Zuberbühler 17.475, Bosch 17.459, Uriburu 13.673, Cruz 13.328, Baibiene 12.689)
    'PC': 15193,   # Luis J. Dellepiane (R. Larreta 14.249, Fraga 13.460, Cullen 9.840, B. Varela 9.153, Palacio 8.951, Gorostarzu 8.443)
}

# Circuito 35 (Sec. 5.a): sus dos mesas (urnas 205 y 206) fueron anuladas el 22-mar y convocadas a
# complementarias el 5-abr-1914; la Junta escruto solo la urna 206 (La Vanguardia 6-7 abr. 1914, pp. 4 y 5).
CIRC_35_COMP = {
    'Francisco Cúneo': 35, 'Mario Bravo': 35, 'Nicolás Repetto': 35, 'Enrique Dickmann': 34,
    'Antonio De Tomaso': 35, 'Antonio Zaccagnini': 34, 'Ángel M. Giménez': 34,
    'Joaquín Castellanos': 35, 'Tomás de Veyga': 35, 'Tomás Le Bretón': 35, 'José M. Giuffra': 34,
    'Eliseo F. Canaveri': 34, 'Juan J. Serrato': 34, 'Atilio Larco': 34,
    'Francisco J. Beazley': 3, 'Luis E. Zuberbühler': 1, 'Ernesto Bosch': 1, 'Carlos Ibarguren': 0,
    'José F. Uriburu': 0, 'Luis Baibiene': 0, 'Juan Carlos Cruz': 0,
    'Rosendo M. Fraga': 13, 'Carlos Rodríguez Larreta': 13, 'Luis J. Dellepiane': 14, 'Joaquín M. Cullen': 11,
    'Enrique Palacio': 11, 'Horacio Beccar Varela': 11, 'Mario Gorostarzu': 11,
}

SEC1 = {'1 V. Sarsfield': ('Vélez Sársfield', list(range(1, 8))), '1 Mataderos': ('Mataderos', [8]),
        '1 Liniers': ('Liniers', [9]), '2 Riachuelo y V. Lugano': ('Riachuelo y V. Lugano', [10]),
        '3 N. Pompeya': ('Nueva Pompeya', [11, 12, 13])}


def c209(sec, cid):
    if sec == 1:
        return SEC1[cid][1]
    if cid == '38-39':
        return [48, 49]
    if cid == '40-43':
        return [50, 51, 52, 53]
    n = int(cid)
    if 4 <= n <= 127:
        return [n + 10]
    if n == 128:
        return [138, 139, 140]
    return [n + 12]


def main():
    # votos
    V = collections.defaultdict(dict)       # (sec, circ) -> cand -> votos
    T = collections.defaultdict(dict)       # sec -> cand -> total impreso de la sección
    CAP = {}
    INF = collections.defaultdict(list)     # (sec, circ) -> correcciones
    for r in csv.DictReader(open(BASE, encoding='utf-8-sig')):
        s, c, cand = r['seccion'], r['circuito'], r['candidato']
        v = int(r['votos']) if r['votos'] else None
        if s == 'Capital':
            CAP[cand] = v
            continue
        s = int(s)
        if c == 'Total':
            if s == 3 and r['fecha'].endswith('26'):
                continue
            if s == 18 and r['fecha'].endswith('04-01'):
                continue
            T[s][cand] = v
            continue
        if c.lower().startswith(('total', '28 urnas', 'mesas de otros')):
            continue
        V[(s, c)][cand] = v
        if r['criterio']:
            INF[(s, c)].append(f"{cand.split()[-1]} {r['leido']}→{r['votos']} ({r['criterio']})")

    # sección 5: circuito 35 (complementarias del 5-abr-1914, urna 206, única escrutada en el circuito)
    V[(5, '35')] = dict(CIRC_35_COMP)
    INF[(5, '35')].append('Elección complementaria del 5-abr-1914: urna 206 (única escrutada en el circuito 35; La Vanguardia 6-7 abr., pp. 4-5).')

    # sección 6: circuitos 40-43 no se publicaron en cuadro; quedan como total de sección menos 44-48
    circ6 = [k for k in V if k[0] == 6]
    V[(6, '40-43')] = {}
    for cand, t in T[6].items():
        V[(6, '40-43')][cand] = t - sum(V[k].get(cand) or 0 for k in circ6)
    INF[(6, '40-43')].append('Circuitos 40 a 43 sin cuadro en La Vanguardia: total de la sección 6.ª menos los circuitos 44 a 48.')

    canton = collections.defaultdict(dict)
    for r in csv.DictReader(open(CANTON_CSV, encoding='utf-8-sig')):
        if r['archivo'] == '(34) CF1914DIV.XLS' and r['unidad_num'].isdigit():
            v = r['valor'].strip()
            col = {'UNIÓN CÍVICA': 'UC', 'UCR': 'UCR', 'SOCIALISTA': 'PS', 'CONSTITUCIONAL': 'PC'}.get(r['columna'], r['columna'])
            canton[int(r['unidad_num'])][col] = int(v) if v.isdigit() else v

    # geometría y proyección idénticas a 1916
    sf = shapefile.Reader(SHP_209, encoding='latin1')
    G = {}
    for sr in sf.iterShapeRecords():
        c = int(sr.record['CIRC'])
        if c:
            G[c] = shape(sr.shape.__geo_interface__).buffer(0)
    todo = unary_union(list(G.values())).buffer(0)
    x0, y0, x1, y1 = todo.bounds
    W, pad = 780.0, 14.0
    esc = (W - 2 * pad) / (x1 - x0)
    H = round((y1 - y0) * esc + 2 * pad, 1)
    pt = lambda x, y: f'{pad + (x - x0) * esc:.1f},{pad + (y1 - y) * esc:.1f}'

    def path(g, tol=7.0):
        gs = g.simplify(tol, preserve_topology=True)
        out = []
        for p in (gs.geoms if isinstance(gs, MultiPolygon) else [gs]):
            if isinstance(p, Polygon):
                for ring in [p.exterior] + list(p.interiors):
                    cs = list(ring.coords)
                    if len(cs) >= 4:
                        out.append('M' + 'L'.join(pt(x, y) for x, y in cs) + 'Z')
        return ''.join(out)

    ds16 = json.load(open(DS1916, encoding='utf-8'))
    barrios16 = {tuple(u['c209']): u.get('barrios', []) for u in ds16['units']}

    units, usados = [], set()
    sec_g = collections.defaultdict(list)
    for (s, c), d in sorted(V.items(), key=lambda kv: (kv[0][0], c209(*kv[0])[0])):
        polys = c209(s, c)
        usados.update(polys)
        g = unary_union([G[p] for p in polys]).buffer(0)
        sec_g[s].append(g)
        cab = {p: max((d.get(n) or 0) for n in ORDEN[p]) for p in PARTIDOS}
        cola = {p: min((d.get(n) or 0) for n in ORDEN[p]) for p in PARTIDOS}
        tot = sum(cab.values())
        gan = max(PARTIDOS, key=lambda p: cab[p])
        empate = sorted(cab.values())[-1] == sorted(cab.values())[-2]
        rp = g.representative_point()
        nom = SEC1[c][0] if s == 1 else ('Circs. 38 y 39' if c == '38-39' else ('Circs. 40 a 43' if c == '40-43' else f'Circ. {c}'))
        b = barrios16.get(tuple(polys))
        if b is None:
            b = []
            for k, bb in barrios16.items():
                if set(k) <= set(polys):
                    b += [x for x in bb if x not in b]
        units.append(dict(id=f's{s:02d}_{c.replace(" ", "_").replace(".", "").lower()}', sec=s, sec_nom=SECCIONES[s], cid=c,
                          nom=nom, c209=polys, area_km2=round(g.area / 1e6, 3), d=path(g),
                          cx=round(pad + (rp.x - x0) * esc, 1), cy=round(pad + (y1 - rp.y) * esc, 1),
                          cands={n: d.get(n) for p in PARTIDOS for n in ORDEN[p]}, cab=cab, cola=cola, tot=tot,
                          gan='EMPATE' if empate else gan, barrios=b[:3], notas=INF.get((s, c), [])))
    faltan = sorted(set(range(1, 210)) - usados)
    # polígonos sin dato (circuito 35 de la 5.ª: sin columna en 1914)
    for p in faltan:
        g = G[p]
        rp = g.representative_point()
        cid = str(p - 10)
        units.append(dict(id=f'sin_{p}', sec=5, sec_nom=SECCIONES[5], cid=cid, nom=f'Circ. {cid}', c209=[p],
                          area_km2=round(g.area / 1e6, 3), d=path(g), cx=round(pad + (rp.x - x0) * esc, 1),
                          cy=round(pad + (y1 - rp.y) * esc, 1), cands=None, cab=None, cola=None, tot=None, gan=None,
                          barrios=barrios16.get((p,), []), notas=['Sin columna propia en el cuadro de la 5.ª de La Vanguardia (27-mar-1914).']))
        sec_g[5].append(g)

    secciones = {}
    for s in range(1, 21):
        sg = unary_union(sec_g[s]).buffer(1.0).buffer(-1.0)
        rp = sg.representative_point()
        tl = T[s]
        cabT = {p: max((tl.get(n) or 0) for n in ORDEN[p]) for p in PARTIDOS}
        secciones[str(s)] = dict(nom=SECCIONES[s], d=path(sg, 10.0), cx=round(pad + (rp.x - x0) * esc, 1),
                                 cy=round(pad + (y1 - rp.y) * esc, 1), canton=canton[s], lv=cabT)

    con = [u for u in units if u['cab']]
    wins = collections.Counter(u['gan'] for u in con)
    sumas = {p: sum(u['cab'][p] for u in con) for p in PARTIDOS}
    ciudad = dict(inscr_canton=sum(canton[s]['INSCRIPTOS'] for s in range(1, 21)),
                  vot_canton=sum(canton[s]['VOTANTES'] for s in range(1, 21)),
                  acta_13d=ACTA_13D,
                  canton={p: sum(canton[s][p] for s in range(1, 21)) for p in PARTIDOS},
                  lv_capital={p: max((CAP.get(n) or 0) for n in ORDEN[p]) for p in PARTIDOS},
                  lv_capital_cands=CAP, suma_circuitos=sumas,
                  suma_totales_seccion={p: sum(secciones[str(s)]['lv'][p] for s in range(1, 21)) for p in PARTIDOS})
    data = dict(W=W, H=H, contorno=ds16['contorno'], secciones=secciones, barrios=ds16['barrios'],
                barrios_bordes=ds16['barrios_bordes'], units=units, orden=ORDEN, ciudad=ciudad, wins=dict(wins))
    json.dump(data, open(os.path.join(AQUI, 'dataset_1914_cap_circuitos.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    ctrl = dict(unidades=len(units), con_votos=len(con), poligonos=len(usados) + len(faltan), sin_dato=faltan,
                ganadores=dict(wins), ciudad=ciudad,
                secciones={s: dict(canton=canton[s], lv_total=secciones[str(s)]['lv'],
                                   suma_circ={p: sum(u['cab'][p] for u in con if u['sec'] == s) for p in PARTIDOS})
                           for s in range(1, 21)})
    json.dump(ctrl, open(os.path.join(AQUI, 'CONTROL_1914_CAP_CIRCUITOS.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('unidades', len(units), 'con votos', len(con), 'sin dato', faltan, 'ganadores', dict(wins))
    print('suma cabezas', sumas)
    print('LV Capital', ciudad['lv_capital'], '| Cantón', ciudad['canton'])


if __name__ == '__main__':
    main()
