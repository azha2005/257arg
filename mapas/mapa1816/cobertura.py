"""Cobertura limpia del HGIS de las Indias (1808) agrupado en pueblos.

Las jurisdicciones del HGIS no comparten bordes exactos: se pisan (hasta 67 km² entre Patagonia y Tierra Magallánica) y
dejan rendijas a lo largo de los ríos (Paraguay tenía 81 huecos internos, Banda Oriental 67, Misiones 29; el contorno
total, 3.541). Dibujadas, salen como líneas blancas cortadas. Acá se arma una cobertura sin solapes ni rendijas:

1. precisión de 1 m y fuera las astillas de menos de 1 km² (islotes de verdad más grandes se conservan);
2. solapes: cada pedazo pisado queda en el pueblo más chico (así un enclave no se lo come su vecino);
3. huecos internos de un pueblo de menos de MAX_HUECO km²: al pueblo;
4. rendijas entre pueblos (cierre morfológico de D metros): cada pedazo que toca dos o más pueblos va al que comparte más
   borde con él. Lo que toca uno solo es una bahía de la costa y no se rellena; los lagos grandes (Mar Chiquita, Poopó)
   tampoco, por superficie.

No se mueve ningún límite más allá de esas rendijas; los límites siguen siendo los de 1808.
"""
import hashlib
import pickle
from pathlib import Path

import shapely
from shapely.ops import polygonize, unary_union

MIN_PARTE = 1e6          # m²
MAX_HUECO = 100e6        # m²
D = 2500                 # m, radio del cierre para encontrar rendijas


def _partes(g):
    return [p for p in getattr(g, 'geoms', [g]) if p.geom_type == 'Polygon' and not p.is_empty]


def _poligonal(g):
    g = shapely.make_valid(g)
    ps = [p for p in _partes(g)] + [p for x in getattr(g, 'geoms', []) if x.geom_type == 'MultiPolygon' for p in x.geoms]
    return unary_union(ps) if ps else shapely.Polygon()


def limpiar(G):
    us = sorted(G, key=lambda u: G[u].area)                      # de más chico a más grande
    g = {}
    for u in us:
        x = shapely.set_precision(shapely.make_valid(G[u]), 1.0)
        ps = _partes(_poligonal(x))
        grande = [p for p in ps if p.area >= MIN_PARTE] or ps[:1]
        g[u] = unary_union(grande)
    # 2. solapes al más chico
    tomado = shapely.Polygon()
    for u in us:
        x = _poligonal(g[u].difference(tomado))
        g[u] = x
        tomado = tomado.union(x)
    # 3. huecos internos chicos
    for u in us:
        otros = unary_union([g[v] for v in us if v != u and g[v].intersects(g[u].envelope)])
        nuevo = []
        for p in _partes(g[u]):
            lleno = shapely.Polygon(p.exterior, [h for h in p.interiors if shapely.Polygon(h).area > MAX_HUECO])
            nuevo.append(_poligonal(lleno.difference(otros)))
        g[u] = _poligonal(unary_union(nuevo))
    # 4. rendijas entre pueblos
    T = unary_union(list(g.values()))
    C = T.buffer(D, join_style='mitre').buffer(-D, join_style='mitre')
    rend = _poligonal(C.difference(T))
    tree = shapely.STRtree([g[u] for u in us])
    agregado = {u: [] for u in us}
    for p in _partes(rend):
        if p.area > MAX_HUECO:
            continue
        borde = p.boundary
        cand = []
        for i in tree.query(p.buffer(5)):
            u = us[i]
            L = borde.intersection(g[u].buffer(5)).length
            if L > 0:
                cand.append((L, u))
        if len(cand) >= 2:
            agregado[max(cand)[1]].append(p)
    for u in us:
        if agregado[u]:
            g[u] = _poligonal(unary_union([g[u]] + agregado[u]))
    # solapes que pudo dejar el paso 4 (rendijas vecinas asignadas a pueblos distintos se tocan, no se pisan)
    tomado = shapely.Polygon()
    for u in us:
        g[u] = _poligonal(g[u].difference(tomado))
        tomado = tomado.union(g[u])
    # 5. nodado común: todos los bordes en una sola red, caras asignadas a su pueblo; las caras sueltas chicas (rendijas
    #    cerradas que quedaron) van al vecino con más borde compartido. Así la cobertura es válida para coverage_simplify.
    caras = list(polygonize(unary_union([g[u].boundary for u in us])))
    tree = shapely.STRtree([g[u] for u in us])
    asig = {u: [] for u in us}
    for f in caras:
        hit = [us[i] for i in tree.query(f.representative_point(), predicate='within')]
        if hit:
            asig[min(hit, key=lambda u: g[u].area)].append(f)
            continue
        if f.area > MAX_HUECO:
            continue
        cand = [(f.boundary.intersection(g[us[i]].boundary).length, us[i]) for i in tree.query(f, predicate='touches')]
        cand = [c for c in cand if c[0] > 0]
        if cand:
            asig[max(cand)[1]].append(f)
    return {u: _poligonal(unary_union(v)) for u, v in asig.items()}


def cargar(G, fuentes, cache):
    """limpiar(G) con caché por hash de este archivo y de las fuentes."""
    h = hashlib.sha256(Path(__file__).read_bytes())
    for f in fuentes:
        h.update(Path(f).read_bytes())
    clave = h.hexdigest()
    cache = Path(cache)
    if cache.exists():
        k, g = pickle.loads(cache.read_bytes())
        if k == clave:
            return g
    g = limpiar(G)
    cache.write_bytes(pickle.dumps((clave, g)))
    return g


def informe(G):
    us = list(G)
    huecos = sum(len(p.interiors) for u in us for p in _partes(G[u]))
    T = unary_union(list(G.values()))
    ht = sum(len(p.interiors) for p in _partes(T))
    sol = 0.0
    tree = shapely.STRtree([G[u] for u in us])
    for i, u in enumerate(us):
        for j in tree.query(G[u]):
            if j > i:
                sol += G[u].intersection(G[us[j]]).area
    return dict(huecos_internos=huecos, huecos_contorno=ht, solape_km2=round(sol / 1e6, 3),
                cobertura_valida=bool(shapely.coverage_is_valid(list(G.values()))))
