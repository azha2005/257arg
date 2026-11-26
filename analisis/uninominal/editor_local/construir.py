"""Prepara el editor sin conexión a partir del paquete QGIS (Python de Mosaic)."""

import argparse
import hashlib
import json
import math
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile

import geopandas as gpd
import numpy as np
import shapely

from locales import preparar_locales


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SOURCE = ROOT / "outputs/redistritacion_argentina/argentina_uninominal_qgis.zip"
OUTPUT = ROOT / "outputs/editor_uninominal"
BASE = {"D23": "Unión por la Patria", "R23": "LLA + Juntos por el Cambio",
        "D23b": "Sergio Massa", "R23b": "Javier Milei"}
GEOMETRY = {"radios": "radios_2022", "circuitos": "circuitos_2025"}
DEPARTMENTS = ROOT / "geometria/Base deptos 1869-2022/Departamentos_2022_INDEC.shp"
ARTIFACTS = ["index.html", "estilo.css", "app.js", "mapa.js", "plan.js", "lean.js", "reparto.js", "export.js", "LEEME.md", "portada.png"]   # portada.png: de portada.py
FRAME_SOUTH = -56  # grados: más al sur queda fuera del encuadre inicial
BORDER_GAP = 2e-4  # grados (unos 20 m): distancia máxima entre piezas vecinas de distinta jurisdicción
BORDER_SHARED = 3e-4  # grados (unos 30 m): borde común mínimo entre esas piezas
FONT_FILES =[f"epilogue-{weight}.woff2" for weight in (400, 600, 700)] + ["Epilogue-OFL.txt"]
DRAW_GRID = 1  # metro Mercator: las coordenadas del editor se redondean a enteros
NEAR_EDGE_GAP = DRAW_GRID / 4
NEAR_EDGE_MIN = 8 * DRAW_GRID


def write_js(path, receiver, payload):
    content = json.dumps(payload, ensure_ascii=True, separators=(",", ":"), allow_nan=False)
    path.write_text(f"{receiver}({content});\n", encoding="utf-8")


def write_palette(path):
    source = ROOT / "mapas/mapa2025/dataset_2025.json"
    candidates = json.loads(source.read_text(encoding="utf-8"))["candidates"]
    colors = {
        "25": {party["n"]: party["base"] for party in candidates.values()},
        "23": {"Unión por la Patria": "#009ce4", "La Libertad Avanza": "#6c4c98",
               "Juntos por el Cambio": "#fcbc00", "Hacemos por Nuestro País": "#283084",
               "Frente de Izquierda": "#e3242b", "LLA + Juntos por el Cambio": "#6c4c98"},
        "23b": {"Sergio Massa": "#009ce4", "Javier Milei": "#6c4c98"},
    }
    write_js(path, "recibirColores", colors)


def elections(frame, labels):
    deputy = [name for name in frame if name.startswith("v25_")]
    first = [name for name in frame if name.startswith("v23_")] or ["D23", "R23"]
    groups = [("25", "Diputados 2025", deputy),
              ("23", "Presidencial 2023" if first[0].startswith("v") else "Presidencial 2023 (bloques)", first),
              ("23b", "Balotaje 2023", ["D23b", "R23b"])]
    fields = []
    spec = []
    for key, title, columns in groups:
        names = [BASE[field] if field in BASE else labels[field].split(" · ", 1)[-1] for field in columns]
        spec.append({"id": key, "nombre": title, "desde": len(fields), "partidos": names})
        fields.extend(columns)
    return fields, spec


def local_slivers(projected, owners):
    """Asocia residuos de hasta cuatro celdas con una pieza mayor de la misma unidad."""
    area = shapely.area(projected)
    small = np.flatnonzero(area <= 4 * DRAW_GRID ** 2)
    if not small.size:
        return np.empty((0, 2), dtype=int)
    first, other = shapely.STRtree(projected).query(
        projected[small], predicate="dwithin", distance=DRAW_GRID,
    )
    sliver = small[first]
    keep = (owners[sliver] == owners[other]) & (area[other] > 4 * DRAW_GRID ** 2)
    sliver, other = sliver[keep], other[keep]
    if not sliver.size:
        return np.empty((0, 2), dtype=int)
    gap = shapely.distance(projected[sliver], projected[other])
    order = np.lexsort((other, -area[other], gap, sliver))
    source, target = sliver[order], other[order]
    first = np.r_[True, np.diff(source) != 0]
    return np.column_stack((source[first], target[first]))


def near_edges(projected, exact, residual):
    """Recupera bordes paralelos separados por menos que la precisión del dibujo."""
    first, second = shapely.STRtree(projected).query(
        projected, predicate="dwithin", distance=NEAR_EDGE_GAP,
    )
    size = len(projected)
    found = exact[:, 0] * size + exact[:, 1]
    keep = (first < second) & ~np.isin(first * size + second, found)
    keep &= ~(np.isin(first, residual) | np.isin(second, residual))
    first, second = first[keep], second[keep]
    a, b = shapely.boundary(projected[first]), shapely.boundary(projected[second])
    keep = shared_border(a, b, NEAR_EDGE_GAP, NEAR_EDGE_MIN / 2, .95) >= NEAR_EDGE_MIN
    first, second = first[keep], second[keep]
    keep = shared_border(b[keep], a[keep], NEAR_EDGE_GAP, NEAR_EDGE_MIN / 2, .95) >= NEAR_EDGE_MIN
    return np.column_stack((first[keep], second[keep]))


def neighbors(geometries, projected):
    """Primer polígono por unidad, seguido por los polígonos adicionales."""
    parts, owners = shapely.get_parts(geometries.array, return_index=True)
    first_part = np.r_[True, np.diff(owners) != 0]
    assert first_part.sum() == len(geometries)
    order = np.r_[np.flatnonzero(first_part), np.flatnonzero(~first_part)]
    arr = parts[order]
    positions = shapely.get_parts(projected.array)[order]
    slivers = local_slivers(positions, owners[order])
    first, second = shapely.STRtree(arr).query(arr, predicate="intersects")
    keep = first < second
    first, second = first[keep], second[keep]
    boundary = shapely.boundary(arr)
    shared = shapely.length(shapely.intersection(boundary[first], boundary[second]))
    keep = shared > 1e-8
    without_edge = ~keep
    # Algunas capas electorales reconstruidas se superponen. La intersección de
    # los interiores también da continuidad, incluso si sus líneas no coinciden.
    keep[without_edge] = shapely.relate_pattern(arr[first[without_edge]], arr[second[without_edge]], "2********")
    # Un residuo queda como hoja de su propia unidad: no conecta polígonos de
    # otras unidades ni convierte un perímetro cerrado en exterior.
    residual = slivers[:, 0]
    real_contact = ~(np.isin(first, residual) | np.isin(second, residual))
    connected = keep & real_contact
    exact = np.column_stack((first[connected], second[connected]))
    approximate = near_edges(positions, exact, residual)
    edges = np.vstack((exact, approximate, slivers)).ravel().tolist()
    shared[~real_contact] = 0
    covered = np.bincount(first, weights=shared, minlength=len(arr))
    covered += np.bincount(second, weights=shared, minlength=len(arr))
    exterior = shapely.length(boundary) - covered
    exterior[residual] = 0
    return edges, owners[~first_part].tolist(), arr, order, exterior


def border_edges(pieces):
    """Vecinos entre jurisdicciones con un tramo de frontera común, admitiendo diferencias de trazado."""
    codes = np.concatenate([np.full(len(arr), int(code)) for code, arr in pieces])
    local = np.concatenate([np.arange(len(arr)) for _, arr in pieces])
    arr = np.concatenate([arr for _, arr in pieces])
    first, second = shapely.STRtree(arr).query(arr, predicate="dwithin", distance=BORDER_GAP)
    keep = codes[first] < codes[second]
    first, second = first[keep], second[keep]
    a, b = shapely.boundary(arr[first]), shapely.boundary(arr[second])
    keep = shared_border(a, b) > BORDER_SHARED
    contacts = shapely.length(shapely.intersection(a[keep], b[keep])).tolist()
    first, second = first[keep], second[keep]
    pairs = []
    for a, b in zip(first.tolist(), second.tolist()):
        pairs += [f"{codes[a]:02d}", int(local[a]), f"{codes[b]:02d}", int(local[b])]
    return pairs, contacts


def piece_locations(pieces, projected, order, extra, left, top):
    positions = shapely.get_parts(projected.geometry.array)[order]
    centers = shapely.get_coordinates(shapely.point_on_surface(positions))
    points = np.rint((centers - [left, top]) * [1, -1]).astype(np.int64)
    areas = gpd.GeoSeries(pieces, crs=4326).to_crs(6933).area.to_numpy()
    locations = np.column_stack((points, np.maximum(1, np.rint(areas)).astype(np.int64))).ravel().tolist()
    indexes = sorted(set(extra)) + list(range(len(projected), len(positions)))
    bounds = shapely.bounds(positions[indexes])
    boxes = np.column_stack((bounds[:, 0] - left, top - bounds[:, 3], bounds[:, 2] - left, top - bounds[:, 1]))
    boxes = [[i, *box] for i, box in zip(indexes, np.rint(boxes).astype(np.int64).tolist())]
    return locations, boxes


def shared_border(first, second, gap=BORDER_GAP, step=BORDER_GAP / 2, alignment=.75):
    near = shapely.intersection(first, shapely.buffer(second, gap))
    lines, pairs = shapely.get_parts(near, return_index=True)
    line = shapely.get_type_id(lines) == 1  # LineString
    coords, indexes = shapely.get_coordinates(shapely.segmentize(lines[line], step), return_index=True)
    adjacent = indexes[:-1] == indexes[1:]
    start, end = coords[:-1][adjacent], coords[1:][adjacent]
    pair = pairs[line][indexes[:-1][adjacent]]
    other = second[pair]
    nearest_start = shapely.get_point(shapely.shortest_line(shapely.points(start), other), 1)
    nearest_end = shapely.get_point(shapely.shortest_line(shapely.points(end), other), 1)
    delta = end - start
    length = np.linalg.norm(delta, axis=1)
    projected = shapely.get_coordinates(nearest_end) - shapely.get_coordinates(nearest_start)
    # Un búfer redondo también alcanza los lados de una esquina. Si ambos extremos se proyectan
    # sobre el mismo punto, o en dirección transversal, ese tramo no aporta frontera común.
    along = np.einsum("ij,ij->i", projected, delta)
    keep = (length > 0) & (along >= alignment * length ** 2)
    return np.bincount(pair[keep], weights=length[keep], minlength=len(first))


def rings(geom, left, top):
    result = []
    for part in shapely.get_parts(geom):
        for ring in (part.exterior, *part.interiors):
            coords = np.asarray(ring.coords)
            points = np.rint((coords - [left, top]) * [1, -1]).astype("int32")
            keep = np.r_[True, (np.diff(points, axis=0) != 0).any(axis=1)]
            points = points[keep]
            if len(points) >= 4:
                result.append(points[:-1].reshape(-1).tolist())
    return result


def department_names():
    """Código INDEC 2022 -> nombre completo («Partido de …», «Comuna 2», «Departamento …»)."""
    table = gpd.read_file(DEPARTMENTS, ignore_geometry=True, encoding="cp1252")
    return dict(zip(table.cde.astype(str), table.fna.astype(str)))


def circuit_departments(radios):
    """Cada circuito va al departamento donde vive la mayor parte de su población, según sus radios."""
    weights = radios.groupby(["circ", "county"]).population.sum().reset_index()
    weights = weights.sort_values("population", ascending=False).drop_duplicates("circ")
    return dict(zip(weights.circ.astype(str), weights.county.astype(str)))


def island_pieces(pieces, islands):
    part, island = islands.query(pieces, predicate="intersects")
    covered = shapely.area(shapely.intersection(pieces[part], islands.geometries[island]))
    return np.unique(part[covered > .5 * shapely.area(pieces[part])]).tolist()


def build_layer(frame, name, mode, code, seats, labels, output, names, islands, dept_of=None):
    frame = frame.sort_values("pid", ignore_index=True)
    frame["pid"] = frame.pid.astype(str)
    fields, definitions = elections(frame, labels)
    value = frame[fields].fillna(0).to_numpy(dtype=np.int32).tolist()
    covered = frame.pos25.notna().to_list() if mode == "circuitos" else [None] * len(frame)
    projected = frame.to_crs(3857)
    # La Antártida y las islas del Atlántico Sur (Tierra del Fuego) llevan el
    # Mercator hasta el polo: el encuadre, la grilla y la escala se calculan sin
    # ellas. Las unidades se conservan y se dibujan fuera del recuadro inicial.
    framing = frame.geometry.bounds.miny >= FRAME_SOUTH
    if not framing.any():
        framing[:] = True
    left, bottom, right, top = projected[framing].total_bounds
    stride = 2 if max(right - left, top - bottom) < 140_000 else 4
    # Simplificación por cobertura: los vecinos conservan los mismos vértices en el borde común,
    # así el exportador puede disolver los distritos cancelando los tramos repetidos.
    # Con 4 veces la tolerancia queda un número de vértices parecido al de la simplificación anterior.
    reduced = gpd.GeoSeries(shapely.coverage_simplify(projected.geometry.array, 4 * stride), crs=projected.crs)
    units = []
    for ix, row in enumerate(frame.itertuples()):
        shape = rings(reduced.iloc[ix], left, top) or rings(projected.geometry.iloc[ix], left, top)
        if not shape:
            raise ValueError(f"{code}/{mode}: unidad {row.pid} sin geometría dibujable")
        dept = str(row.county) if mode == "radios" else dept_of.get(row.pid, f"s{row.county}")
        units.append([row.pid, row.circ if mode == "radios" else row.pid, int(row.population),
                      int(row.distrito), value[ix], shape, covered[ix], dept])
    signature = hashlib.sha256(json.dumps(
        [[unit[0], unit[1], unit[2], unit[3], unit[4], unit[6]] for unit in units],
        separators=(",", ":"),
    ).encode()).hexdigest()[:16]
    lat = float(frame[framing].total_bounds[[1, 3]].mean())
    edges, additional_parts, pieces, order, exterior = neighbors(frame.geometry, projected.geometry)
    locations, boxes = piece_locations(pieces, projected, order, additional_parts, left, top)
    blob = {"id": code, "modo": mode, "nombre": name, "bancas": seats, "version": signature,
            "origen": [round(left, 2), round(top, 2)],
            "ancho": math.ceil(right - left), "alto": math.ceil(top - bottom),
            "escala": math.cos(math.radians(lat)), "elecciones": definitions,
            "unidades": units, "vecinos": edges, "partesExtra": additional_parts,
            "lugaresPartes": locations, "cajasPartes": boxes,
            "exteriorPartes": [[int(i), float(exterior[i])] for i in np.flatnonzero(exterior > 1e-8)],
            "partesInsulares": island_pieces(pieces, islands),
            "deptos": {dept: names.get(dept, f"Sección {dept[1:]}" if dept.startswith("s") else f"Departamento {dept}")
                       for dept in sorted({unit[7] for unit in units})}}
    filename = f"{code}-{mode}.js"
    write_js(output / filename, "recibirBase", blob)
    return len(units), sum(unit[2] for unit in units), pieces


def build_data(archive_path, data_path):
    data_path.mkdir(parents=True, exist_ok=True)
    island_file = ROOT / "geometria/cartografia_argentina/ign_actual/isla.zip"
    island_shapes = gpd.read_file(f"zip://{island_file.as_posix()}", columns=[]).to_crs(4326)
    island_polygons = shapely.get_parts(island_shapes.geometry.make_valid().array)
    islands = shapely.STRtree(island_polygons[shapely.get_type_id(island_polygons) == 3])
    with ZipFile(archive_path) as archive, TemporaryDirectory() as scratch:
        control = json.loads(archive.read("CONTROL.json"))
        index = []
        pieces = {mode: [] for mode in GEOMETRY}
        names = department_names()
        for entry in sorted(name for name in archive.namelist() if name.endswith(".gpkg")):
            code = Path(entry).stem.split("_", 1)[0]
            info = control["jurisdicciones"][code]
            name = "Ciudad de Buenos Aires" if code == "01" else info["provincia"]
            count = info["bancas"]
            path = Path(archive.extract(entry, scratch))
            data = {}
            dept_of = None
            for mode, layer in GEOMETRY.items():
                frame = gpd.read_file(path, layer=layer)
                if mode == "radios":
                    dept_of = circuit_departments(frame)
                    missing = set(frame.county.astype(str)) - names.keys()
                    if missing:
                        raise ValueError(f"{code}: departamentos sin nombre en el INDEC 2022: {sorted(missing)}")
                units, pop, parts = build_layer(frame, name, mode, code, count, control["campos"], data_path,
                                                names, islands, dept_of)
                key = "poblacion_radios" if mode == "radios" else "poblacion_circuitos_estimada"
                if units != info[mode] or pop != info[key]:
                    raise ValueError(f"{code}/{mode}: recuento o población inesperados")
                data[mode] = units
                if mode == "radios":
                    data["poblacion"] = pop
                pieces[mode].append((code, parts))
            path.unlink()
            index.append({"id": code, "nombre": name, "bancas": count, **data})
            print(code, name, count, data, flush=True)
    if len(index) != 24 or sum(entry["bancas"] for entry in index) != 257:
        raise ValueError("El reparto no corresponde a las 24 jurisdicciones y los 257 distritos")
    write_js(data_path / "catalogo.js", "recibirCatalogo", index)
    for mode, parts in pieces.items():
        pairs, contacts = border_edges(parts)
        write_js(data_path / f"fronteras-{mode}.js", "recibirFronteras",
                 {"modo": mode, "pares": pairs, "contactos": contacts})
        print(f"fronteras {mode}: {len(pairs) // 4:,} pares entre jurisdicciones", flush=True)


def package(output, data_only, skip_data):
    output.mkdir(parents=True, exist_ok=True)
    if not skip_data:
        build_data(SOURCE, output / "datos")
    if data_only:
        return
    for name in ARTIFACTS:
        shutil.copy2(HERE / name, output / name)
    assets = output / "assets"
    assets.mkdir(exist_ok=True)
    for name in FONT_FILES:
        shutil.copy2(ROOT / "mapas/mapa2003alt/assets" / name, assets / name)
    write_palette(output / "datos/colores.js")
    preparar_locales(output / "datos", write_js)
    if len(list((output / "datos").glob("*.js"))) != 76:
        raise ValueError("Faltan archivos de datos para empaquetar el editor")
    stamp = hashlib.sha256()
    for path in sorted((output / "datos").glob("*.js")) + [output / name for name in ARTIFACTS]:
        stamp.update(path.read_bytes())
    page = output / "index.html"
    page.write_text(page.read_text(encoding="utf-8").replace("?v=dev", f"?v={stamp.hexdigest()[:10]}"),
                    encoding="utf-8")
    files = [output / name for name in ARTIFACTS + ["control_pba.json", "control_locales.json"]]
    files += [assets / name for name in FONT_FILES] + sorted((output / "datos").glob("*.js"))
    with ZipFile(output.parent / "editor_uninominal.zip", "w", ZIP_DEFLATED, compresslevel=5) as zipfile:
        for path in files:
            zipfile.write(path, Path("editor_uninominal") / path.relative_to(output))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--salida", type=Path, default=OUTPUT)
    flags = parser.add_mutually_exclusive_group()
    flags.add_argument("--solo-datos", action="store_true")
    flags.add_argument("--con-datos-existentes", action="store_true")
    args = parser.parse_args()
    package(args.salida.resolve(), args.solo_datos, args.con_datos_existentes)
