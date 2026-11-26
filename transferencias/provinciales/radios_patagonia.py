"""Localiza los flujos RxC ya ajustados en radios censales de 2022."""
from collections import defaultdict
from difflib import SequenceMatcher
import json
from pathlib import Path
import re
import unicodedata

import geopandas as gpd
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
TR = HERE.parent
ROOT = TR.parent
RAW = TR / "provinciales2023" / "fuentes"
OUT = HERE / "radios_patagonia"
AEA = "+proj=aea +lat_1=-28 +lat_2=-45 +lat_0=-35 +lon_0=-64 +datum=WGS84 +units=m"
DINE = ROOT / "datos_oficiales" / "2025" / "x"
CENSUS = ROOT / "analisis" / "uninominal" / "shp_radios"
INVENTORY = ROOT / "geometria" / "circuitos_serie" / "por_anio" / "2025" / "aproximada" / "shp"
SIGE = ROOT / "geometria" / "circuitos_busqueda" / "sige"
KEY = ["distrito_id", "seccion_id", "mesa_id", "mesa_tipo"]
CIR = ["seccion_id", "circuito"]
PAD = "mesa_electores"
FLOOR_METERS = 250
MAX_POINT_DISTANCE = 1500
SC_NAMES = {"Rio Gallegos": "Río Gallegos", "Rio Turbio": "Río Turbio",
            "Cañadon Seco": "Cañadón Seco", "El Chalten": "El Chaltén",
            "Puerto San Julian": "Puerto San Julián"}


def normalize(text):
    s = unicodedata.normalize("NFKD", str(text).upper()).encode("ascii", "ignore").decode()
    return re.sub(r"[^A-Z0-9]+", " ", s).strip()


def sec20(s):
    return 7 if int(s) == 17 else int(s)


def lookup_units(dist):
    if dist == 7:
        c = pd.read_csv(HERE / "patagonia_chubut_circuitos.csv", dtype={"circuito_id": str})
        c = c.rename(columns={"circuito_id": "circuito"})
    else:
        c = pd.read_csv(HERE / "patagonia_santacruz_circuitos.csv", dtype={"circuito": str})
        c = c[c.anio.eq(2025)].rename(columns={"seccion": "seccion_id"})
    c = c[CIR + ["unidad"]].drop_duplicates()
    assert not c.duplicated(CIR).any()
    return c.set_index(CIR).unidad


def geometries(dist):
    if dist == 7:
        g = gpd.read_file(INVENTORY / "circuitos_argentina.shp", where="dist = '07'")
        g["seccion_id"] = g.seccion.astype(int)
    else:
        g = gpd.read_file(SIGE / "distrito_20.circuitos_electorales_2026.geojson")
        g["seccion_id"] = g.indra_d.map(sec20)
    g["circuito"] = g.circuito.str.lstrip("0")
    g = g.to_crs(AEA)
    g.geometry = g.geometry.make_valid().buffer(0)
    g = g.dissolve(by=CIR)
    assert g.geometry.notna().all() and g.geometry.is_valid.all()
    return g


def seats(dist):
    d = pd.read_csv(RAW / "chubut_santacruz_dn2025_dine.csv", dtype={"circuito_id": str})
    d = d[d.distrito_id.eq(dist)].copy()
    d["circuito"] = d.circuito_id.str.lstrip("0")
    g = d.groupby(KEY + ["circuito"], as_index=False).agg({PAD: "first", "votos_cantidad": "sum"})
    g = g[g.votos_cantidad.gt(0)].drop(columns="votos_cantidad")
    cols = KEY + ["localvotacion_codigo", "localvotacion_nombre", "localvotacion_direccion", "localvotacion_localidad"]
    stops = pd.read_csv(DINE / "localesDeVotacionyMesas.csv", usecols=cols)
    g = g.merge(stops[stops.distrito_id.eq(dist)], on=KEY, validate="one_to_one")
    assert g[PAD].sum() == {7: 480_484, 20: 271_618}[dist]
    return g


def points_sige(dist):
    p = gpd.read_file(RAW / f"sige_locales_2025_{dist:02}.geojson").to_crs(AEA)
    p["seccion_id"] = p.secc.str.split("_").str[-1].map(sec20 if dist == 20 else int)
    p["circuito"] = p.circu.str.lstrip("0")
    p["desde"] = pd.to_numeric(p.desde, errors="coerce")
    p["hasta"] = pd.to_numeric(p.hasta, errors="coerce")
    return p


def geolocate(local, candidates, polygon, circuit):
    """Prioriza rango de mesa 2025 y exige código y cercanía espacial."""
    name = normalize(local.localvotacion_nombre.iloc[0])
    street = normalize(local.localvotacion_direccion.iloc[0])
    nums = set(re.findall(r"\b\d+\b", name))
    rank = []
    for row in candidates.itertuples():
        if row.geometry is None or row.geometry.is_empty or not row.geometry.is_valid:
            continue
        if polygon.distance(row.geometry) > MAX_POINT_DISTANCE:
            continue
        registered = normalize(row.descripcion)
        address = normalize(row.direccion)
        desks = local.mesa_id.between(row.desde, row.hasta).sum()
        exact = name == registered
        similarity = SequenceMatcher(None, name, registered).ratio()
        common_number = bool(nums & set(re.findall(r"\b\d+\b", registered)))
        street_match = street == address and bool(re.search(r"\d", street))
        same_circuit = row.circuito == circuit
        campus = "UNPA" in name.split() and "UNPA" in registered.split()
        if same_circuit and desks == len(local) and (similarity > .55 or common_number or street_match or campus):
            rank.append((4, int(desks), int(exact), similarity, row.geometry, "rango de mesas 2025"))
        elif same_circuit and (exact or (common_number and street_match)):
            rank.append((3, int(desks), int(exact), similarity, row.geometry, "nombre o domicilio"))
        elif desks == len(local) and (exact or (common_number and street_match)):
            rank.append((2, int(desks), int(exact), similarity, row.geometry, "rango 2025, circuito vecino"))
    if not rank:
        return None, "población"
    rank.sort(key=lambda x: x[:4], reverse=True)
    top = rank[0]
    if len(rank) > 1 and rank[1][:4] == top[:4] and not top[4].equals(rank[1][4]):
        return None, "población"
    return top[4], top[5]


def radios_and_points(dist):
    r = gpd.read_file(next(CENSUS.glob(f"{dist:02}_*.shp")), columns=["pid", "population", "county"]).to_crs(AEA)
    r.geometry = r.geometry.make_valid().buffer(0)
    assert r.pid.is_unique and not r.geometry.is_empty.any()
    return r, gpd.GeoDataFrame(geometry=r.geometry.representative_point(), crs=AEA)


def candidate_radios(r, points, shapes):
    # El punto interior identifica el circuito, como en el reparto por radio
    # del proyecto. Entre polígonos superpuestos se prefiere el menor.
    small_first = shapes.assign(area=shapes.area).reset_index()
    joined = gpd.sjoin(points, small_first, predicate="within")
    joined = joined.sort_values("area").loc[lambda x: ~x.index.duplicated()]
    matched = joined[joined.index.map(r.population.gt(0))]
    groups = {key: v.index.to_numpy() for key, v in matched.groupby(CIR)}
    for key, polygon in shapes.geometry.items():
        if key in groups:
            continue
        hits = r.sindex.query(polygon, predicate="intersects")
        if len(hits):
            idx = r.index[hits]
            best = r.geometry.loc[idx].intersection(polygon).area.idxmax()
        else:
            best = r.geometry.distance(polygon).idxmin()
        groups[key] = np.asarray([best])
    return groups, set(shapes.index) - set(matched.groupby(CIR).groups)


def svg_coordinates(g, left, top):
    def ring(coords):
        pairs = [f"{(x-left)/1000:.3f},{(top-y)/1000:.3f}" for x, y in coords]
        return "M" + "L".join(pairs[:-1]) + "Z"

    polygons = [g] if g.geom_type == "Polygon" else list(g.geoms)
    return "".join(ring(p.exterior.coords) + "".join(ring(h.coords) for h in p.interiors)
                   for p in polygons)


def svg_shape(geometry, left, top):
    g = geometry.simplify(12, preserve_topology=True)
    x0, y0, x1, y1 = g.bounds
    return [(x0-left)/1000, (top-y1)/1000, (x1-x0)/1000, (y1-y0)/1000], svg_coordinates(g, left, top)


def circuit_paths(shapes, units, areas, left, top):
    """Conserva las uniones efectivamente comparables y las zonas sin cómputo."""
    grouped = defaultdict(list)
    for section, code in shapes.index:
        unit = units.get((section, code), f"{section:02d} · {code}")
        grouped[unit].append((section, code))
    bounds = {}
    for unit, keys in grouped.items():
        group = shapes.loc[keys]
        label = areas.get(unit, unit)
        bbox, svg = svg_shape(group.geometry.union_all(), left, top)
        bounds[unit] = [label, bbox, svg, [f"{s:02d}/{c}" for s, c in keys]]
    return bounds


def project(dist, district_data):
    units = lookup_units(dist)
    a, b = district_data
    totals = b.sum(axis=1)
    active = seats(dist).join(units, on=CIR)
    active = active[active.unidad.isin(a.index)].copy()
    assert active.groupby("unidad")[PAD].sum().reindex(b.index).to_dict() == totals.to_dict()
    r, points = radios_and_points(dist)
    shapes = geometries(dist)
    assert set(active.groupby(CIR).groups) <= set(shapes.index)
    targets, fallback = candidate_radios(r, points, shapes[["geometry"]])
    candidates = dict(list(points_sige(dist).groupby("seccion_id")))
    areas = {}
    mass, schools = defaultdict(float), []
    mass_pop = defaultdict(float)
    for key, circuit in active.groupby(CIR):
        unit = circuit.unidad.iloc[0]
        if dist == 20:
            town = shapes.at[key, "cabecera"].title()
            town = SC_NAMES.get(town, town)
            if unit not in areas or "Ea." not in town:
                areas[unit] = f"{town} · {unit}"
        population_r = targets[key]
        weight = r.loc[population_r, "population"].to_numpy(dtype=float)
        if not weight.sum():
            weight = np.ones(len(population_r))
        points_r = points.geometry.loc[population_r]
        wpop = weight / weight.sum()
        for rid, amount in zip(population_r, wpop * circuit[PAD].sum(), strict=True):
            mass_pop[(int(rid), unit)] += amount
        for code, local in circuit.groupby("localvotacion_codigo"):
            by_section = candidates[key[0]]
            point, source = geolocate(local, by_section, shapes.at[key, "geometry"],
                                      key[1])
            pad = int(local[PAD].sum())
            if point is None:
                shares = wpop
            else:
                d = np.maximum(points_r.distance(point).to_numpy(), FLOOR_METERS)
                shares = weight / d**2
                shares /= shares.sum()
            schools.append(dict(unidad=unit, seccion=key[0], circuito=key[1], codigo=int(code),
                                local=local.localvotacion_nombre.iloc[0], padron=pad, fuente=source,
                                geometria=point))
            for rid, amount in zip(population_r, shares * pad, strict=True):
                mass[(int(rid), unit)] += amount

    n = len(r)
    weights = pd.DataFrame.from_records(
        [dict(radio_index=rid, radio=r.at[rid, "pid"], unidad=unit, reparto=float(value),
              reparto_poblacion=float(mass_pop[(rid, unit)])) for (rid, unit), value in mass.items()]
    )
    totals_assigned = weights.groupby("unidad")[["reparto", "reparto_poblacion"]].sum().reindex(b.index)
    np.testing.assert_allclose(totals_assigned.to_numpy(), np.c_[totals, totals], rtol=1e-12)
    weights["fraccion"] = weights.reparto / weights.unidad.map(totals)
    weights.to_csv(OUT / f"{dist:02}_reparto.csv", index=False, encoding="utf-8-sig")
    memberships = [dict() for _ in range(n)]
    for row in weights.itertuples():
        memberships[row.radio_index][row.unidad] = float(row.fraccion)
    r["padron_equivalente"] = weights.groupby("radio").reparto.sum().reindex(r.pid, fill_value=0).to_numpy()
    r["ambitos"] = [" / ".join(sorted(by_unit)) for by_unit in memberships]
    r[["pid", "county", "population", "padron_equivalente", "ambitos", "geometry"]].to_crs(4326).to_file(
        OUT / f"{dist:02}_radios.geojson", driver="GeoJSON")
    sch = gpd.GeoDataFrame(schools, geometry="geometria", crs=AEA)
    geo = sch[sch.geometria.notna()].copy()
    geo.to_crs(4326).to_file(OUT / f"{dist:02}_locales.geojson", driver="GeoJSON")
    sch.drop(columns="geometria").to_csv(OUT / f"{dist:02}_locales_control.csv", index=False, encoding="utf-8-sig")

    ll = points.to_crs(4326)
    left, bottom, right, top = r.total_bounds
    paths = []
    for i, row in enumerate(r.itertuples()):
        bbox, svg = svg_shape(row.geometry, left, top)
        paths.append([row.pid, row.population, row.padron_equivalente, memberships[i],
                      [round(ll.geometry[i].y, 5), round(ll.geometry[i].x, 5)],
                      bbox, svg])
    pins = [[p.local, p.unidad, p.padron, (p.geometria.x-left)/1000, (top-p.geometria.y)/1000]
            for p in geo.itertuples()]
    radio_totals = weights.groupby("radio")[["reparto", "reparto_poblacion"]].sum()
    movement = abs(radio_totals.reparto - radio_totals.reparto_poblacion).sum() / (2 * totals.sum())
    sites = geo[["codigo", "padron"]].groupby("codigo").padron.sum()
    control = dict(radios=n, radios_con_reparto=int(r.padron_equivalente.gt(0).sum()),
                   electores=int(totals.sum()), locales_georreferenciados=len(sites),
                   locales_en_base=int(sch.codigo.nunique()), padron_georreferenciado=int(sites.sum()),
                   proporcion_redistribuida_vs_poblacion=float(movement),
                   radios_sin_reparto_poblacion=int(r.loc[r.padron_equivalente.eq(0), "population"].sum()),
                   circuitos_respaldo_interseccion=[f"{s}-{c}" for s, c in sorted(fallback & set(active.groupby(CIR).groups))])
    circuits = circuit_paths(shapes, units, areas, left, top)
    assert set(a.index) <= circuits.keys()
    return dict(radios=paths, circuitos=circuits, locales=pins, control=control, areas=areas,
                viewbox=[0, 0, (right-left)/1000, (top-bottom)/1000])


def read_observed(identifier):
    path = HERE / "resultados" / identifier
    a = pd.read_csv(path / "origen_observado.csv", index_col=0)
    b = pd.read_csv(path / "destino_observado.csv", index_col=0)
    return a, b


def main():
    OUT.mkdir(exist_ok=True)
    ids = {20: "santacruz_gob2023_dn2025", 7: "chubut_gob2023_dn2025"}
    data = {}
    for d, key in ids.items():
        a, b = read_observed(key)
        data[key] = project(d, (a, b))
        print(key, data[key]["control"], flush=True)
    (OUT / "geometria.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")),
                                      encoding="utf-8")
    (OUT / "control.json").write_text(json.dumps({key: d["control"] for key, d in data.items()},
                                               ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
