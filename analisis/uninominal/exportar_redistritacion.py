"""Exporta las bases de los 257 distritos para dibujo manual (Python de Mosaic)."""

import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile

import geopandas as gpd
import pandas as pd
from shapely import get_parts, make_valid, union_all


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = ["D23", "R23", "D23b", "R23b", "D25", "R25"]
NOMBRES = {
    "population": "Población",
    "e25": "Padrón 2025 de la base",
    "D23": "Presidente 2023 · Unión por la Patria",
    "R23": "Presidente 2023 · LLA + Juntos por el Cambio",
    "D23b": "Balotaje 2023 · Massa",
    "R23b": "Balotaje 2023 · Milei",
    "D25": "Diputados 2025 · Bloque Fuerza Patria",
    "R25": "Diputados 2025 · Bloque La Libertad Avanza",
    "pos25": "Diputados 2025 · Total positivo observado",
}


def norm_code(values):
    return values.fillna("").astype(str).str.strip().str.upper().str.lstrip("0").replace("", "0")


def votos_circuito():
    """Resultados 2025 por fuerza, con el agrupamiento del atlas del proyecto."""
    votes, _ = pd.read_pickle(ROOT / "transferencias/circ_2025.pkl")
    votes = votes[votes.votos_tipo.str.upper() == "POSITIVO"].copy()
    votes["pid"] = (votes.distrito_id + "-" + norm_code(votes.seccion_id)
                    + "-" + norm_code(votes.circuito))
    mapping = pd.read_csv(ROOT / "mapas/mapa2025/mapeo_listas_2025.csv", dtype=str)
    votes = votes.merge(
        mapping[["distrito", "lista", "codigo"]],
        left_on=["distrito_id", "agrupacion_id"],
        right_on=["distrito", "lista"],
        validate="many_to_one", how="left",
    )
    unmapped = votes.codigo.isna()
    votes.loc[unmapped, "codigo"] = (
        "lista_" + votes.distrito_id[unmapped] + "_" + votes.agrupacion_id[unmapped]
    )
    table = votes.pivot_table(index="pid", columns="codigo", values="v", aggfunc="sum", fill_value=0)
    table = table.add_prefix("v25_")
    table["pos25"] = table.sum(axis=1)
    return table


def geometry_for_export(geom):
    valid = make_valid(geom)
    if valid.geom_type in ("Polygon", "MultiPolygon"):
        return valid
    return union_all([part for part in get_parts(valid) if part.geom_type in ("Polygon", "MultiPolygon")])


def checked_layer(frame, target, layer):
    if not frame.pid.is_unique or frame.pid.isna().any():
        raise ValueError(f"{target.stem}/{layer}: ID ausente o duplicado")
    if frame.geometry.isna().any() or frame.geometry.is_empty.any():
        raise ValueError(f"{target.stem}/{layer}: geometría vacía")
    invalid = ~frame.geometry.is_valid
    if invalid.any():
        frame.loc[invalid, "geometry"] = frame.geometry[invalid].map(geometry_for_export)
    if not frame.geometry.is_valid.all() or frame.geometry.is_empty.any():
        raise ValueError(f"{target.stem}/{layer}: geometría inválida")
    frame.to_file(target, layer=layer, engine="pyogrio", promote_to_multi=True)
    result = gpd.read_file(target, layer=layer).set_index("pid").sort_index()
    expected = frame.set_index("pid").sort_index()
    pd.testing.assert_frame_equal(pd.DataFrame(result.drop(columns="geometry")),
                                  pd.DataFrame(expected.drop(columns="geometry")), check_dtype=False)
    if result.crs != expected.crs or not result.geom_equals_exact(expected, tolerance=0).all():
        # Se promueven los polígonos simples a multipolígonos al guardar.
        if result.crs != expected.crs or not result.geom_equals(expected).all():
            raise ValueError(f"{target.stem}/{layer}: cambió la geometría al guardar")
    return int(invalid.sum())


def write_overlay(frame, file):
    layer = frame[["pid", "distrito", "population", "e25", *BASE, "geometry"]].copy()
    layer["name"] = layer.pid
    layer.to_file(file, driver="GeoJSON", RFC7946="YES", coordinate_precision=8)
    reloaded = gpd.read_file(file)
    if set(reloaded.pid) != set(frame.pid) or len(reloaded) != len(frame):
        raise ValueError(f"El GeoJSON {file.name} perdió unidades")


def export(output):
    seats = pd.read_csv(HERE / "reparto.csv", dtype={"distrito": str})
    original = pd.read_pickle(HERE / "radios_partidos.pkl")
    part_names = {
        f"v{year}_{code}": f"{'Presidente 2023' if year == '23' else 'Diputados 2025'} · {info['n']}"
        for year, parties in original["partidos"].items() for code, info in parties.items()
    }
    radio_votes = original["radios"].drop(columns="dist").set_index("pid")
    radio_votes = radio_votes.rename(columns=lambda key: "v" + key.replace("|", "_"))
    circuit_votes = votos_circuito()
    for field in circuit_votes.filter(like="v25_lista_"):
        _, _, code, list_id = field.split("_")
        part_names[field] = f"Diputados 2025 · Lista {list_id} (distrito {code}, sin agrupar)"
    control = {}
    output.mkdir(parents=True, exist_ok=True)

    with TemporaryDirectory(dir=output) as tmp:
        staging = Path(tmp)
        for row in seats.itertuples(index=False):
            code = row.distrito
            count = row.c257_sin_garantia
            src, = (HERE / "shp").glob(f"{code}_*.shp")
            circuit = gpd.read_file(src)
            data = circuit_votes.reindex(circuit.pid)
            active = [column for column in data if data[column].sum() or column == "pos25"]
            circuit = circuit.join(data[active].set_axis(circuit.index).astype("Int32"))
            circuit["distrito"] = 0

            radio = gpd.read_file(HERE / "shp_radios" / src.name)
            data = radio_votes.loc[radio.pid]
            active = [column for column in data if data[column].sum()]
            radio = radio.join(data[active].set_axis(radio.index))
            assignment = pd.read_csv(HERE / "plan_radios_circ" / f"{code}.csv", dtype={"pid": str})
            radio = radio.merge(assignment, on="pid", how="left", validate="one_to_one")
            if (len(assignment) != len(radio)
                    or set(radio.distrito) != set(range(1, count + 1))):
                raise ValueError(f"{code}: asignación de radios incompleta")
            if radio.population.sum() != row.censo2022 or not radio.circ.isin(circuit.pid).all():
                raise ValueError(f"{code}: población o vínculo radio-circuito inesperado")
            radio["distrito"] = radio.distrito.astype("int32")

            target = staging / f"{src.stem}.gpkg"
            fixed = {
                "radios": checked_layer(radio, target, "radios_2022"),
                "circuitos": checked_layer(circuit, target, "circuitos_2025"),
            }
            if code == "01":
                write_overlay(radio, output / "caba_radios_2022_overlay.geojson")
                write_overlay(circuit, output / "caba_circuitos_2025_overlay.geojson")
            totals = radio.groupby("distrito").population.sum()
            control[code] = {
                "provincia": row.provincia,
                "bancas": count,
                "radios": len(radio),
                "circuitos": len(circuit),
                "poblacion_radios": int(totals.sum()),
                "poblacion_circuitos_estimada": int(circuit.population.sum()),
                "desvio_maximo_radio_pct": float((totals / totals.mean() - 1).abs().max() * 100),
                "circuitos_sin_positivos_en_base": int(circuit.pos25.isna().sum()),
                "positivos_2025_circuitos_mapeados": int(circuit.pos25.sum()),
                "positivos_2025_sin_geometria": int(circuit_votes.loc[
                    circuit_votes.index.str.startswith(code + "-") & ~circuit_votes.index.isin(circuit.pid),
                    "pos25",
                ].sum()),
                "geometrias_reparadas": fixed,
                "diferencia_radio_menos_circuito_dos_bloques": {
                    field: int(radio[field].sum() - circuit[field].sum()) for field in BASE
                },
            }
            print(code, row.provincia, len(radio), len(circuit), flush=True)

        details = {"jurisdicciones": control, "campos": NOMBRES | part_names}
        summary = output / "CONTROL.json"
        summary.write_text(json.dumps(details, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        guide = HERE / "LEEME_REDISTRITACION.md"
        with ZipFile(staging / "argentina_uninominal_qgis.zip", "w", ZIP_DEFLATED) as archive:
            archive.write(guide, "LEEME.md")
            archive.write(summary, "CONTROL.json")
            for file in sorted(staging.glob("*.gpkg")):
                archive.write(file, f"provincias/{file.name}")
        (staging / "argentina_uninominal_qgis.zip").replace(output / "argentina_uninominal_qgis.zip")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--salida", type=Path, default=ROOT / "outputs/redistritacion_argentina")
    export(parser.parse_args().salida.resolve())
