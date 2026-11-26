"""Extiende a las otras 22 provincias el reparto por locales de CABA y PBA."""

from collections import defaultdict
from difflib import SequenceMatcher
import json
import re

import geopandas as gpd
import numpy as np
import pandas as pd
import shapely

from pba import DINE25, ROOT, serie


POINTS = DINE25.parent / "sige_locales"
CIRCUITS = ROOT / "geometria/circuitos_serie/por_anio"
DEPARTMENTS = ROOT / "geometria/Base deptos 1869-2022/Departamentos_2022_INDEC.shp"
SHAPES = ROOT / "analisis/uninominal/shp_radios"
ALIASES = {
    "04": {"017": "14084"},
    "06": {"002": "22126", "006": "22119", "008": "22084", "011": "22098",
           "013": "22021", "023": "22043"},
    "12": {"008": "46028", "009": "46077", "014": "46063", "015": "46070",
           "016": "46084", "018": "46091"},
    "13": {"018": "50014"},
    "14": {"004": "54070", "005": "54035", "009": "54077", "017": "54049"},
    "16": {"002": "62028", "003": "62077"},
    "17": {"008": "66056"},
    "19": {"001": "74056", "002": "74021", "003": "74035", "005": "74063", "009": "74042"},
    "23": {"007": "90042"},
}


def read_results():
    fields = ["distrito_id", "seccion_id", "circuito_id", "mesa_id", "cargo_nombre",
              "mesa_tipo", "padron_tipo", "agrupacion_id", "agrupacion_nombre", "votos_tipo",
              "votos_cantidad"]
    parts = []
    for chunk in pd.read_csv(DINE25 / "resultados2025.csv", usecols=fields, chunksize=750_000,
                             dtype=dict.fromkeys(["circuito_id", "distrito_id", "seccion_id", "mesa_id",
                                                  "agrupacion_id"], str)):
        mask = (chunk.distrito_id.astype(int) >= 3) & chunk.cargo_nombre.eq("DIPUTADO NACIONAL")
        parts.append(chunk[mask & chunk.mesa_tipo.eq("NATIVOS") & chunk.padron_tipo.eq("NORMAL")])
    result = pd.concat(parts, ignore_index=True).rename(columns={"distrito_id": "dist", "seccion_id": "sec"})
    result["dist"] = result.dist.str.zfill(2)
    result["sec"] = result.sec.str.zfill(3)
    result["cir"] = result.circuito_id.map(serie.cir)
    result["mesa_id"] = result.mesa_id.astype(int)
    result["lista"] = np.where(result.votos_tipo.eq("POSITIVO"), result.agrupacion_id.str.zfill(4), "_OTROS")
    if result.lista.isna().any():
        raise ValueError("Hay votos positivos de Diputados 2025 sin lista")
    return dict(list(result.groupby("dist")))


def read_circuits(year):
    path = CIRCUITS / str(year) / "aproximada/circuitos_argentina.geojson"
    groups = defaultdict(list)
    for feature in json.loads(path.read_text(encoding="utf8"))["features"]:
        p = feature["properties"]
        if p["codigo_distrito"] in ("01", "02") or not p.get("codigo_circuito") or not feature["geometry"]:
            continue
        key = (p["codigo_distrito"], str(p["codigo_seccion_fuente"]).zfill(3), serie.cir(p["codigo_circuito"]))
        geom = shapely.make_valid(shapely.geometry.shape(feature["geometry"]))
        if geom.area:
            groups[key].append(geom)
    return {key: geoms[0] if len(geoms) == 1 else shapely.union_all(geoms) for key, geoms in groups.items()}


def section_departments(district, rolls, departments, radios):
    by_name = {serie.norm(name.removeprefix("Departamento ")): code
               for code, name in departments.fna.items() if code in set(radios.county)}
    sections = rolls.groupby("sec").seccion_nombre.first()
    mapping = {sec: by_name.get(serie.norm(name)) for sec, name in sections.items()} | ALIASES.get(district, {})
    if not set(mapping.values()) <= set(radios.county):
        raise ValueError(f"{district}: secciones censales sin resolver: {mapping}")
    return mapping


def find_polygon(key, shapes, departments, mapping, parent=False):
    district, sec, circuit = key
    geom = shapes.get(key)
    if geom is None and parent:
        geom = shapes.get((district, sec, circuit.rstrip("ABCDEFGHIJKLMNOPQRSTUVWXYZ")))
    if geom is not None:
        department = departments[mapping[sec]]
        if department.covers(geom):
            return geom
        clipped = geom.intersection(department)
        if clipped.area > 0:
            return clipped
    return None


def school_text(value):
    text = re.sub(r"\bN\s*[°º�]", " ", str(value).upper())
    return serie.norm(re.sub(r"\b(ESC(?:UELA)?|PROV(?:INCIAL)?|N(?:RO|UMERO)?)\b", " ", text))


def school_number(name):
    match = re.match(r"(\d+|(?:eep|egb|ees|cep|ens|eet|eee|uep|uegp|tecnica)\d+)", name)
    return re.sub(r"^egb", "eep", match[0]) if match else None


def education_points(departments):
    schools = gpd.read_file(POINTS / "escuelas_mapa_educativo.geojson", columns=["fna", "nam", "cue", "pre"])
    schools = schools[schools.pre.eq("PRECISA") & schools.geometry.notna()].copy()
    tree = shapely.STRtree(departments.geometry.array)
    groups = defaultdict(list)
    for i, j in zip(*tree.query(schools.geometry.array, predicate="intersects")):
        row = schools.iloc[i]
        county = departments.index[j]
        if row.cue[:2] == county[:2]:
            name, alias = school_text(row.fna), school_text(row.nam)
            groups[county].append((name, alias, {school_number(name), school_number(alias)} - {None}, row.geometry))
    return groups


def match_school(local, candidates, polygons):
    if not polygons:
        return None
    name = school_text(local)
    number = school_number(name)
    if len(name) < 4:
        return None
    matches = {1: [], 2: []}
    for official, abbreviated, numbers, point in candidates:
        level = 2
        if name not in (official, abbreviated):
            if number is None or number not in numbers:
                continue
            level = 1
        if any(geom.distance(point) <= .015 for geom in polygons):
            matches[level].append(point)
    selected = matches[2] or matches[1]
    if selected and all(point.distance(selected[0]) < .0004 for point in selected):
        return selected[0]
    return None


def point_candidates(district, sections):
    points = gpd.read_file(POINTS / f"{district}.geojson")
    by_sec = defaultdict(list)
    by_name = {serie.norm(name): sec for sec, name in sections.items()}
    for row in points.itertuples():
        if row.geometry is None or row.geometry.is_empty or row.geometry.geom_type != "Point":
            continue
        sec = str(row.secc).rsplit("_", 1)[-1].zfill(3)
        if district == "20" and sec == "017":
            sec = "007"
        sec = by_name.get(serie.norm(row.seccion), sec)
        if sec not in sections or not str(row.desde).isdigit() or not str(row.hasta).isdigit():
            continue
        by_sec[sec].append((int(row.desde), int(row.hasta), school_text(row.descripcion),
                            serie.norm(row.direccion), serie.norm(row.localidad), serie.cir(row.circu), row.geometry))
    return by_sec


def match_point(group, candidates, department, polygons):
    names = group.iloc[0]
    name = school_text(names.localvotacion_nombre)
    address = serie.norm(names.localvotacion_direccion)
    locality = serie.norm(names.localvotacion_localidad)
    desks = set(group.mesa_id)
    circuits = set(group.cir)
    ranks = []
    for first, last, school, street, place, circuit, point in candidates:
        if not department.covers(point) and department.distance(point) > .025:
            continue
        same_circuit = circuit in circuits
        common = sum(first <= desk <= last for desk in desks)
        if not common and not (same_circuit and name == school and place == locality):
            continue
        similarity = SequenceMatcher(None, name, school).ratio()
        exact = bool(name) and name == school
        same_address = len(address) >= 6 and address == street and bool(re.search(r"\d", address))
        full_range = common == len(desks) and last - first + 1 == len(desks)
        close = any(poly.distance(point) <= .025 for poly in polygons)
        if full_range and (exact or same_address or (same_circuit and similarity >= .55)
                           or (close and similarity >= .72)):
            level = 3
        elif common and (exact or same_address) and (same_circuit or close):
            level = 2
        elif exact and place == locality and same_circuit and close:
            level = 1
        else:
            continue
        ranks.append(((level, common, same_circuit, exact, same_address, similarity), point))
    ranks.sort(key=lambda item: item[0], reverse=True)
    if not ranks or (len(ranks) > 1 and ranks[0][0] == ranks[1][0] and not ranks[0][1].equals(ranks[1][1])):
        return None
    return ranks[0][1]


def geo_2025(district, ballots, rolls, shapes, departments, mapping, schools):
    keys = ["sec", "mesa_id"]
    ballots = ballots.merge(rolls, on=keys, how="left", validate="many_to_one")
    if ballots.localvotacion_codigo.isna().any():
        raise ValueError(f"{district}: mesas de 2025 sin local en DINE")
    ballots["lugar"] = ballots.localvotacion_codigo + "|" + ballots.cir
    votes = ballots.pivot_table(index=["dist", "sec", "lugar"], columns="lista",
                                values="votos_cantidad", aggfunc="sum", fill_value=0)
    votes = votes[votes.sum(axis=1) > 0]
    candidates = point_candidates(district, rolls.groupby("sec").seccion_nombre.first())
    groups = ballots.drop_duplicates(keys).groupby(["sec", "localvotacion_codigo"])
    seats, sources = {}, {}
    actual = defaultdict(list)
    for (sec, local), group in groups:
        department = departments[mapping[sec]]
        geoms = {c: find_polygon((district, sec, c), shapes, departments, mapping) for c in group.cir.unique()}
        polygons = [geom for geom in geoms.values() if geom is not None]
        point = match_point(group, candidates[sec], department, polygons)
        source = "local_sigE"
        if point is None:
            point = match_school(group.localvotacion_nombre.iloc[0], schools[mapping[sec]], polygons)
            source = "local_mapa_educativo"
        for cir, desks in group.groupby("cir"):
            key = (district, sec, local + "|" + cir)
            if key not in votes.index:
                continue
            if point is not None:
                pos = point
                method = source
                actual[district, sec, cir].append((point.x, point.y, int(desks.mesa_electores.sum())))
            elif geoms[cir] is not None:
                pos = geoms[cir].representative_point()
                method = "punto_circuito_2025"
            else:
                pos = department.representative_point()
                method = "punto_departamento"
            seats[key] = [(pos.x, pos.y, 1)]
            sources[key] = method
    assert set(votes.index) == set(seats)
    return votes, seats, sources, actual


def geo_2023(votes, actual, historical, current, departments, mapping):
    shapes = {key: find_polygon(key, historical, departments, mapping, parent=True) for key in votes.index}
    keys = [key for key, geom in shapes.items() if geom is not None]
    tree = shapely.STRtree([shapes[key] for key in keys])
    seats = defaultdict(list)
    for (_, sec, _), locations in actual.items():
        for lon, lat, electors in locations:
            for index in tree.query(shapely.Point(lon, lat), predicate="intersects"):
                key = keys[index]
                if key[1] == sec:
                    seats[key].append((lon, lat, electors))
    sources = {}
    for key in votes.index:
        if seats[key]:
            sources[key] = "locales_2025_dentro_del_circuito_2023"
        elif shapes[key] is None and actual.get(key):
            seats[key] = actual[key]
            sources[key] = "locales_2025_del_mismo_codigo"
        else:
            geom = shapes[key]
            method = "punto_circuito_2023"
            if geom is None:
                geom = find_polygon(key, current, departments, mapping)
                method = "punto_circuito_2025"
            if geom is None:
                geom = departments[mapping[key[1]]]
                method = "punto_departamento"
            pos = geom.representative_point()
            seats[key] = [(pos.x, pos.y, 1)]
            sources[key] = method
    return seats, sources


def votes_2023(filename, election):
    rows, _ = pd.read_pickle(ROOT / f"transferencias/{filename}")
    rows = rows[~rows.distrito_id.isin(["01", "02"])].copy()
    candidates, aliases, _ = serie.candidates(election)
    parties = {name: next(code for alias, code in aliases.items() if alias in serie.norm(name))
               for name in rows.loc[rows.votos_tipo.eq("POSITIVO"), "agrupacion_id"].unique()}
    rows["lista"] = np.where(rows.votos_tipo.eq("POSITIVO"), rows.agrupacion_id.map(parties), "_OTROS")
    rows["sec"] = rows.seccion_id.astype(str).str.zfill(3)
    rows["cir"] = rows.circuito.map(serie.cir)
    votes = rows.pivot_table(index=["distrito_id", "sec", "cir"], columns="lista",
                             values="v", aggfunc="sum", fill_value=0)
    return candidates, {d: v for d, v in votes[votes.sum(axis=1) > 0].groupby(level=0)}


def labels_2025(ballots, district, mapping, palette):
    names = ballots.loc[ballots.lista != "_OTROS", ["lista", "agrupacion_nombre"]].drop_duplicates()
    details = {}
    for code, raw in names.itertuples(index=False, name=None):
        color = palette.get(mapping.get((district, code)), {})
        name = raw.removeprefix("ALIANZA ")
        canonical = color.get("n", "")
        if serie.norm(name) == serie.norm(canonical):
            name = canonical
        details[code] = {"n": name, "base": color.get("base", "#808080")}
    if len({party["n"] for party in details.values()}) != len(details):
        raise ValueError(f"{district}: listas 2025 con el mismo nombre")
    return details


def allocate(votes, seats, sources, radios, mapping):
    columns = [name for name in votes if not name.startswith("_")]
    matrix, error, _ = serie.allocate(votes, radios, radios.geometry.tolist(), list(radios.county),
                                      lambda key: mapping[key[1]], seats, {})
    matrix = pd.DataFrame(matrix, index=radios.pid, columns=votes.columns)[columns]
    expected = votes[columns].sum()
    if not np.allclose(matrix.sum(), expected, rtol=0, atol=1e-6):
        raise ValueError("El reparto por radio perdió votos")
    by_source = defaultdict(lambda: {"unidades": 0, "positivos": 0})
    for key, total in votes[columns].sum(axis=1).items():
        group = by_source[sources[key]]
        group["unidades"] += 1
        group["positivos"] += int(total)
    return matrix, {"positivos": int(expected.sum()), "error_max_departamento": error,
                    "por_lista": {code: int(n) for code, n in expected.items()},
                    "de_ubicacion": dict(by_source)}


def preparar():
    rolls = pd.read_csv(DINE25 / "localesDeVotacionyMesas.csv", dtype={"distrito_id": str, "seccion_id": str,
                        "localvotacion_codigo": str}).rename(columns={"seccion_id": "sec"})
    ballots = read_results()
    historical, current = read_circuits(2023), read_circuits(2025)
    departments = gpd.read_file(DEPARTMENTS, columns=["cde", "fna"], encoding="cp1252").set_index("cde")
    departments = departments[~departments.index.str.startswith(("02", "06"))].copy()
    departments.geometry = departments.geometry.make_valid()
    schools = education_points(departments)
    shapes = departments.geometry.to_dict()
    palette = json.loads((ROOT / "mapas/mapa2025/dataset_2025.json").read_text(encoding="utf8"))["candidates"]
    party_map = pd.read_csv(ROOT / "mapas/mapa2025/mapeo_listas_2025.csv", dtype=str).set_index(["distrito", "lista"]).codigo
    elections = [("23", "Presidencial 2023", *votes_2023("circ_2023p.pkl", "2023pres")),
                 ("23b", "Balotaje 2023", *votes_2023("circ_2023b.pkl", "2023bal"))]
    for district in sorted(ballots):
        radios = gpd.read_file(next(SHAPES.glob(f"{district}_*.shp")), columns=["pid", "county"])
        if not radios.pid.is_unique or radios.crs.to_epsg() != 4326:
            raise ValueError(f"{district}: radios incompatibles")
        registry = rolls[rolls.distrito_id.eq(district)].copy()
        mapping = section_departments(district, registry, departments, radios)
        votes, seats, sources, actual = geo_2025(district, ballots[district], registry, current, shapes, mapping, schools)
        matrix, audit = allocate(votes, seats, sources, radios, mapping)
        details = labels_2025(ballots[district], district, party_map, palette)
        output = [("25", "Diputados 2025", "Locales de octubre de 2025", details, matrix)]
        diagnostics = {"25": audit}
        by_election = {"25": {mapping[key[1]] for key in votes.index}}
        for key, label, candidates, totals in elections:
            votes = totals[district]
            by_election[key] = {mapping[k[1]] for k in votes.index}
            seats, sources = geo_2023(votes, actual, historical, current, shapes, mapping)
            matrix, diagnostics[key] = allocate(votes, seats, sources, radios, mapping)
            output.append((key, label, "Locales de 2025 como referencia", candidates, matrix))
        ids = {key: set(radios.loc[radios.county.isin(counties), "pid"]) for key, counties in by_election.items()}
        for key, covered in ids.items():
            diagnostics[key]["radios_con_cobertura"] = len(covered)
            diagnostics[key]["departamentos_sin_datos"] = {
                code: departments.at[code, "fna"] for code in sorted(set(radios.county) - by_election[key])
            }
        yield district, output, ids, diagnostics
