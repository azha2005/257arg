"""Votantes de la campaña de Buenos Aires, 1815-1860, por partido (Galimberti, cuadros 1, 7 y 8).

Dieciséis elecciones con el número de votantes de cada mesa de campaña; sin listas. Un selector de año cambia el mapa. Las celdas
que el cuadro une («Lobos, Monte y Navarro») se pintan juntas, rayadas; los rangos de la sección XII («Dolores a Lobería») se
resuelven con el orden de las filas del propio cuadro. Pedido del usuario (26-nov-2026).

    "C:/Users/JC/Desktop/Escritorio 26/mosaic_python-main/.venv/Scripts/python.exe" mapas/mapaBA1815_1860/build_ba1815_1860.py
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

CSV = ROOT / 'transcripciones/1809_1870_relevamiento/02_1821_1828_ba/series_academicas_ba_1815_1862.csv'
FILAS = geo.leer_csv(CSV)
RUR = [r for r in FILAS if r['eleccion'].startswith('Votantes rurales')]
C1 = {(r['fecha'], r['unidad_territorial']): int(r['votantes_num']) for r in FILAS if 'Cuadro 1)' in r['eleccion'] and r['votantes_num']}
ANIOS = sorted({r['fecha'] for r in RUR})
# Orden de las filas de la sección XII en el cuadro 8 (para resolver «X a Y»)
ORDEN_XII = ['Monsalvo', 'Tandil', 'Dolores', 'Pila', 'Azul', 'Tapalqué', 'Tuyú', 'Vecino', 'Lobería', 'Las Flores', 'Tordillo', 'Mar Chiquita', 'Ajó']

ba, ciu = geo.buenos_aires()
# Frontera de cada elección: la línea del mapa escolar de avance de la frontera más cercana anterior a la fecha (1779: fuertes de
# 1779-1781; 1818: la costa de Chascomús y Dolores; 1822; 1825; 1826; 1833: la campaña de Rosas de 1833-34, desde 1835).
FRONTERA = {'1815': '1779', '1821': '1818', '1823': '1822', '1825': '1825', '1828': '1826', '1830': '1826', '1833': '1826'}


def miembros(celda):
    """Partidos de época de una celda: lista de nombres."""
    s = celda
    if s.startswith('Sección') and '(' in s:
        s = s[s.index('(') + 1:s.rindex(')')]
    s = s.replace('XIII-XIV', 'Patagones, Bahía Blanca')
    sin = re.findall(r'sin (\w+)', s)
    s = re.sub(r',?\s*sin \w+', '', s)
    m = re.fullmatch(r'(.+?) a (.+)', s.strip())
    if m and ',' not in s:
        a, b = m.group(1).strip(), m.group(2).strip()
        out = ORDEN_XII[ORDEN_XII.index(a):ORDEN_XII.index(b) + 1]
    else:
        out = [p.strip() for p in re.split(r',|\by\b', s) if p.strip()]
    return [p for p in out if p not in sin]


DATOS = {}       # año -> {partido_1869: dict(celda, votantes|None, estado, unificada)}
SIN_POL = {}
for a in ANIOS:
    filas = [r for r in RUR if r['fecha'] == a and r['tipo_cifra'] == 'votantes']
    propios = {geo.partido_1869(r['unidad_territorial'], ba)[0] for r in filas if len(miembros(r['unidad_territorial'])) == 1}
    d = {}
    for r in filas:
        ms = miembros(r['unidad_territorial'])
        uni = len(ms) > 1
        obs = r['observaciones']
        est = 'sin_eleccion' if 'Sin elecciones' in obs or 'S/E' in obs else ('sin_dato' if not r['votantes_num'] else 'ok')
        for m in ms:
            shp, _c = geo.partido_1869(m, ba)
            if shp is None:
                SIN_POL.setdefault(a, []).append(m)
                continue
            if uni and shp in propios:   # tiene fila propia ese año
                continue
            if shp in d:
                continue
            d[shp] = dict(celda=r['unidad_territorial'], v=int(r['votantes_num']) if r['votantes_num'] else None, estado=est, unificada=uni,
                          nota=obs, miembros=ms)
    tot = [int(r['votantes_num']) for r in RUR if r['fecha'] == a and r['tipo_cifra'] == 'total_impreso']
    suma = sum(int(r['votantes_num']) for r in filas if r['votantes_num'])
    assert tot and tot[0] == suma, (a, tot, suma)
    DATOS[a] = d

pat = ph.Patrones()
CORT = [100, 200, 300, 400, 600, 1000]
COL = ph.rampa('#2e6b3f', 7, .3)
UNI = {c: pat.rayado('h_uni_' + c[1:], c, 'rgba(255,255,255,.55)', 7, 1.4) for c in COL}
NOEL = pat.rayado('h_noel', ph.GRIS2, '#ffffff', 6, 1.4)
pat.defs.append('<pattern id="k_front" patternUnits="objectBoundingBox" width="1" height="1"><rect width="16" height="14" fill="#fff"/>'
                '<path d="M1 7h5M9 7h5" stroke="#3a3a3a" stroke-width="2.2"/></pattern>')
KFRONT = 'url(#k_front)'
U = [dict(n='Ciudad', k='ciudad', p='Ciudad', geom=ciu)] + [dict(n=geo.bonito(p), k='partido de 1869', p='Campaña', geom=ba[p], shp=p) for p in sorted(ba)]
CAND = {'CAM': dict(n='Campaña', sub='Votantes de las mesas rurales', base='#2e6b3f', logo=''),
        'CIU': dict(n='Ciudad', sub='Votantes de la ciudad', base='#7b1e3a', logo='')}
serie = [(a, C1.get((a, 'Campaña de Buenos Aires')), C1.get((a, 'Ciudad de Buenos Aires'))) for a in ANIOS]
mx = max(c for _a, c, _ in serie)
MODES = []
for a in ANIOS:
    d = DATOS[a]
    units = []
    for u in U:
        if u['k'] == 'ciudad':
            cv = C1.get((a, 'Ciudad de Buenos Aires'))
            units.append(dict(fill=ph.coropleta(cv, CORT, COL) if cv else ph.BEIGE, metrics=[['Votantes de la ciudad', ph.fmt(cv) if cv else 's/d']],
                              note='Votantes de la ciudad, Galimberti, cuadro 1 (no hay detalle por parroquia en esta serie). Misma escala que los partidos.'))
            continue
        x = d.get(u['shp'])
        if not x:
            units.append(dict(fill=ph.GRIS, note=f'Sin fila en el cuadro de {a}: partido creado después, fuera de la frontera, o unido a otro bajo otro nombre.'))
            continue
        cel = f"Celda del cuadro: «{x['celda']}»." + (' Celda unificada: la cifra es de todos sus partidos juntos.' if x['unificada'] else '')
        if x['estado'] == 'sin_eleccion':
            units.append(dict(fill=NOEL, note=cel + ' Sin elecciones.'))
        elif x['v'] is None:
            units.append(dict(fill=ph.BEIGE, note=cel + ' Sin datos en el cuadro.'))
        else:
            c = ph.coropleta(x['v'], CORT, COL)
            units.append(dict(fill=UNI[c] if x['unificada'] else c, metrics=[['Votantes', ph.fmt(x['v'])]], note=cel + ' ' + x['nota'] + '.'))
    cam, cv = C1.get((a, 'Campaña de Buenos Aires')), C1.get((a, 'Ciudad de Buenos Aires'))
    NAT = ph.national([('CAM', cam), ('CIU', cv)], metrics=[['Campaña', ph.fmt(cam)], ['Ciudad', ph.fmt(cv)]])
    PROV = {p: dict(fill='#888', lines=[['CAM', cam, NAT['cands'][0]['pct']], ['CIU', cv, None]], metrics=NAT['metrics'], note='Galimberti, cuadro 1.')
            for p in ('Ciudad', 'Campaña')}
    side = dict(title='Votantes, 1815-1860', sub='campaña (barra) y ciudad · cuadro 1', rh=21, bx=135, bw=230,
                rows=[[('#2e6b3f' if aa == a else '#a9c4b0'), f'{aa}' + (' ◀' if aa == a else ''), f'{ph.fmt(c)} · {ph.fmt(ci)}', c / mx] for aa, c, ci in serie])
    cuadro = 7 if int(a) <= 1830 else 8
    nota = (f'Votantes de la campaña de Buenos Aires en las elecciones de representantes de {a}: Galimberti, cuadro {cuadro} (por partido) y '
            'cuadro 1 (ciudad y campaña). Sin listas: el color es el número de votantes, con la misma escala en todos los años. Rayado: celda '
            'que el cuadro da unificada para varios partidos (la cifra es de todos juntos). Beige: sin datos; gris rayado: sin elecciones; '
            'gris liso: partido de 1869 sin fila ese año. Las filas suman exacto el total impreso de la campaña. Geometría: partidos del '
            'censo de 1869 (Rodríguez y De Grande, CEUR-CONICET); los nombres de época (Guardia de Luján, Fortín de Areco...) van a su '
            'partido de 1869 por comun/alias_partidos_bsas.csv.')
    fl = FRONTERA.get(a, '1833')
    MODES.append(dict(id=f'y{a}', tile=a, opcion=a, year=a, subtitle=f'Campaña {ph.fmt(cam)} · ciudad {ph.fmt(cv)}', note=nota + f' Frontera: línea de {fl} del mapa escolar de avance de la frontera, georreferenciado (aproximada); lo de afuera, aclarado.', units=units, national=NAT, prov=PROV,
                      legend=dict(title='Votantes por partido o celda', bars=False, stops=[[c, l] for c, l in zip(COL, ['-100', '100', '200', '300', '400', '600', '+1.000'])],
                                  keys=[[UNI[COL[3]], 'Rayado: celda unificada (varios partidos)'], [NOEL, 'Sin elecciones'], [ph.BEIGE, 'Sin datos'],
                                        [ph.GRIS, 'Sin fila ese año'], [KFRONT, f'Frontera de {fl} (aproximada)', True]]),
                      pie1='Votantes: campaña y ciudad', pie2='(cuadro 1)', side=side))
# Las claves de rayado unificado se muestran con cualquier tono usado
for m in MODES:
    usados = [u['fill'] for u in m['units'] if 'h_uni' in str(u.get('fill'))]
    if usados:
        m['legend']['keys'][0][0] = usados[0]
    else:
        m['legend']['keys'] = m['legend']['keys'][1:]

PROV_BA = unary_union([ciu] + list(ba.values())).buffer(0)
LINEAS = []
for fl in sorted(set(FRONTERA.get(a, '1833') for a in ANIOS)):
    t, _p = geo.frontera_bsas(fl)
    modos_fl = [f'y{a}' for a in ANIOS if FRONTERA.get(a, '1833') == fl]
    fuera = PROV_BA.difference(t).difference(ba['Patagones']).buffer(0)
    li = geo.linea_frontera(t, fuera, PROV_BA)
    LINEAS.append(('velo', fuera, 'fill:rgba(255,255,255,.55);fill-rule:evenodd;stroke:none;pointer-events:none', modos_fl))
    LINEAS.append(('front', li, 'fill:none;stroke:#3a3a3a;stroke-width:2.2px;stroke-dasharray:9 6;pointer-events:none', modos_fl))
caja = unary_union([u['geom'] for u in U if u['k'] == 'ciudad' or any(u.get('shp') in DATOS[a] for a in ANIOS)
                    and u.get('shp') not in ('Patagones', 'Bahia Blanca')])
REC = [dict(label='Alrededores de la ciudad', bbox=(-58.80, -34.85, -58.30, -34.40), f=[1460, 128, 440, 400], so=2.2)]
res = ph.construir(HERE, 'atlas_ba1815_1860', titulo_pagina='Votantes de la campaña de Buenos Aires, 1815-1860', title='Votantes de la campaña de Buenos Aires,',
                   year=ANIOS[0], unidades=U, modos=MODES, cand=CAND, encuadre=caja, contorno=unary_union([ciu] + list(ba.values())),
                   recuadros=REC, patrones=pat, selector='Año', buscar='Buscar partido…', todas='Toda la provincia', lineas=LINEAS)
control = dict(fuente=str(CSV.relative_to(ROOT)), anios=ANIOS, partidos_con_fila={a: len(d) for a, d in DATOS.items()},
               sin_poligono_1869=SIN_POL, serie_cuadro1=serie, poster=dict(res, estados=None))
(HERE / 'CONTROL_ba1815_1860.json').write_text(json.dumps(control, ensure_ascii=False, indent=1), encoding='utf-8')
print(json.dumps(control, ensure_ascii=False)[:2000])
