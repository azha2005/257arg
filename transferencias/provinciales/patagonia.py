"""Gobernador 2023 → diputados nacionales 2025 en Santa Cruz y Chubut."""
import argparse
import json
from pathlib import Path
import re
import sys
from zipfile import ZipFile

import pandas as pd

HERE = Path(__file__).resolve().parent
TR = HERE.parent
ROOT = TR.parent
RAW = TR / "provinciales2023" / "fuentes"
sys.path.insert(0, str(TR))
from estimar import RATIO
from provinciales2023.preparar import norm

SC23 = "santacruz_gob2023_dine.csv"
DN25 = "chubut_santacruz_dn2025_dine.csv"
LOC25 = "chubut_santacruz_locales2025_dine.csv"
CH23 = "chubut_2023.json"
CH_SOURCE = "https://datosoficiales.juschubut.gov.ar/data.json"
SC_SOURCE = "https://datos.gob.ar/dataset/dine-resultados-provisionales-elecciones-2023"
DN_SOURCE = "https://datos.mininterior.gob.ar/dataset/elecciones_legislativas_2025"

SPECIAL = ["Blanco y nulo", "No votó"]
KEY = ["distrito_id", "seccion_id", "mesa_id", "mesa_tipo"]
CIRCUIT = ["seccion_id", "circuito_id"]
VOTE_FIELDS = KEY + CIRCUIT[1:] + [
    "seccion_nombre", "mesa_electores", "cargo_nombre", "agrupacion_id",
    "agrupacion_nombre", "votos_tipo", "votos_cantidad",
]

SC_LEMAS = {
    704: "Por Santa Cruz", 702: "Unión por la Patria", 701: "Cambia Santa Cruz",
    703: "FIT-U", 13: "MAS",
}
SC_SUBLEMAS = {
    "SANTA CRUZ PUEDE": "Claudio Vidal", "ENCUENTRO POR SANTA CRUZ": "Daniel Gardonio",
    "CAMBIANDO SANTA CRUZ": "José María Carambia", "CONSENSO PRO SANTA CRUZ": "Mario Markic",
    "SOMOS SANTA CRUZ": "Sergio Acevedo", "MILEI": "Rubén Ferrara",
    "CONSTRUYAMOS JUNTOS": "Pablo Grasso", "NACE UNA ESPERANZA": "Javier Belloni",
    "UNIDOS POR SANTA CRUZ": "Guillermo Polke", "JUNTOS POR SANTA CRUZ": "Roxana Reyes",
    "EL CAMBIO VERDADERO": "Mirey Zeidán", "FIT-U": "Juan Manuel Valentín",
    "MOVIMIENTO AL SOCIALISMO": "Daniel Nauto",
}
CH_TICKET = {
    "TORRES": "Torres · Juntos por el Cambio", "LUQUE": "Luque · Arriba Chubut",
    "TREFFINGER": "Treffinger · PLICH", "SAAVEDRA": "Saavedra · FIT-U",
    "PETERSEN": "Petersen · GEN",
}
DN_LABELS = {
    7: {83: "La Libertad Avanza", 80: "Unidos Podemos", 86: "Despierta Chubut",
        85: "Fuerza del Trabajo Chubutense", 81: "FIT-U", 79: "Partido Libertario",
        84: "Partido Independiente del Chubut", 2: "GEN"},
    20: {132: "Fuerza Santacruceña", 83: "La Libertad Avanza", 136: "Por Santa Cruz",
         119: "PRO", 135: "FIT-U", 350: "Coalición Cívica", 134: "Proyecto Alternativo", 99: "MAS"},
}

# Locales de 2025 cuyo circuito completo se suma a un total de localidad de 2023.
CH_LOCAL = {
    "ALDEA ESCOLAR": "TREVELIN",
    "LOS CIPRESES": "TREVELIN", "LAGO ROSARIO": "TREVELIN",
    "EL BOQUETE NAHUELPAN": "ESQUEL", "RIO PERCY": "ESQUEL",
    "PLAYA UNION": "RAWSON",
    "CERRO RADAL": "LAGO PUELO", "EL TURBIO": "LAGO PUELO",
    "LAS GOLONDRINAS": "LAGO PUELO", "PARAJE ENTRE RIOS": "LAGO PUELO",
    "EL ESCORIAL": "LAGUNITA SALADA", "EL MIRASOL": "LAS PLUMAS",
    "ATILIO VIGLIONE": "COM RUR DR ATILIO VIGLIONE",
    "DIQUE FLORENTINO AMEGHINO": "DIQUE F AMEGHINO",
    "ALTO RIO SENGUER": "RIO SENGUER", "RICARDO ROJAS": "DR RICARDO ROJAS",
    "LOS ALERCES": "PQUE NACIONAL LOS ALERCES",
}
CH_LOCAL = {norm(k): norm(v) for k, v in CH_LOCAL.items()}


def extract():
    """Reconstruye los recortes DINE desde las descargas originales del proyecto."""
    data = ROOT / "datos_oficiales"
    with ZipFile(data / "2023_paso" / "2023-PROVISORIOS_PASO.zip") as z:
        votes = next(n for n in z.namelist() if n.endswith("/ResultadosElectorales.csv"))
        with z.open(votes) as stream:
            chunks = pd.read_csv(stream, usecols=VOTE_FIELDS + ["lista_nombre"],
                                 dtype=str, chunksize=500_000)
            sc = pd.concat([c[c.distrito_id.eq("20") & c.cargo_nombre.eq("GOBERNADOR/A")]
                            for c in chunks])
    sc.to_csv(RAW / SC23, index=False, encoding="utf-8-sig")
    base = data / "2025" / "x"
    chunks = pd.read_csv(base / "resultados2025.csv", usecols=VOTE_FIELDS + ["estado_final"],
                         dtype=str, chunksize=500_000)
    dn = pd.concat([c[c.distrito_id.str.zfill(2).isin(["07", "20"])
                      & c.cargo_nombre.str.match("DIPUTAD.*NACIONAL")] for c in chunks])
    dn.to_csv(RAW / DN25, index=False, encoding="utf-8-sig")
    local = pd.read_csv(base / "localesDeVotacionyMesas.csv", usecols=KEY + ["localvotacion_localidad"])
    local[local.distrito_id.eq(7)].to_csv(RAW / LOC25, index=False, encoding="utf-8-sig")


def read_votes(name):
    data = pd.read_csv(RAW / name, dtype={"circuito_id": str})
    data["circuito_id"] = data.circuito_id.str.lstrip("0")
    return data


def circuit_counts(data, labels):
    """Padrón solo de mesas informadas y voto por partido en circuitos completos."""
    mesa_key = KEY + ["circuito_id"]
    data = data.copy()
    assert not data[mesa_key + ["mesa_electores"]].drop_duplicates().duplicated(mesa_key).any()
    positive = data.votos_tipo.eq("POSITIVO")
    assert set(data.loc[~positive, "votos_tipo"]) <= {
        "EN BLANCO", "NULO", "RECURRIDO", "IMPUGNADO", "COMANDO"
    }
    data["opcion"] = labels.where(positive, SPECIAL[0])
    assert data.opcion.notna().all()
    mesas = data.groupby(mesa_key).agg(votos=("votos_cantidad", "sum"),
                                      padron=("mesa_electores", "first"))
    informadas = mesas[mesas.votos.gt(0)]
    assert (informadas.votos <= informadas.padron).all()
    electores = informadas.padron.groupby(level=CIRCUIT).sum()
    out = data.pivot_table(index=CIRCUIT, columns="opcion", values="votos_cantidad",
                           aggfunc="sum", fill_value=0).reindex(electores.index)
    out[SPECIAL[1]] = electores - out.sum(axis=1)
    assert (out.ge(0)).all().all()
    return out


def chubut_localidades():
    info = json.loads((RAW / CH23).read_bytes())
    assert info["Metadata"]["Election_Type"] == "Escrutinio Definitivo"

    def extract_local(section):
        table = next(t for t in section["Tables"] if t["Title"] == "Listado Gobernador")
        votes = {}
        for label, count, *_ in table["Data"]:
            if label.startswith("Votos "):
                name = label
            else:
                candidate = re.search(r"<b>(\w+),", label)[1]
                name = CH_TICKET[candidate]
            votes[name] = int(count)
        voters = sum(votes.values())
        votes[SPECIAL[0]] = votes.pop("Votos Blanco") + votes.pop("Votos Nulos")
        electorate = next(int(w["Value"]) for w in section["Widgets"] if w["Type"] == "voto")
        votes[SPECIAL[1]] = electorate - voters
        return votes

    locations = info["Main"]["Localidades"]
    counts = pd.DataFrame.from_dict({x["Title_Header"]: extract_local(x)
                                    for x in locations.values() if isinstance(x, dict)}, orient="index")
    provincial = extract_local(info["Main"]["Generales"])
    assert len(counts) == 48 and counts.sum().to_dict() == provincial
    assert counts.sum().sum() == 474_242
    return counts


def chubut_units(origin, dest, rows):
    """Traduce el circuito nacional a ámbito provincial usando los locales de 2025."""
    locales = pd.read_csv(RAW / LOC25)
    rows = rows[KEY + ["circuito_id", "seccion_nombre"]].drop_duplicates()
    rows = rows.merge(locales[KEY + ["localvotacion_localidad"]], on=KEY,
                      how="left", validate="one_to_one")
    assert rows.localvotacion_localidad.notna().all()
    rows["clave"] = rows.localvotacion_localidad.map(norm).replace(CH_LOCAL)
    names = {norm(s): s for s in origin.index}
    rows["unidad"] = rows.clave.map(names)
    assert rows.unidad.notna().all()
    cross = rows[CIRCUIT + ["seccion_nombre", "localvotacion_localidad", "unidad"]].drop_duplicates()
    units = cross.drop_duplicates(CIRCUIT + ["unidad"]).set_index(CIRCUIT).unidad
    assert units.index.is_unique
    cross.to_csv(HERE / "patagonia_chubut_circuitos.csv", index=False, encoding="utf-8-sig")
    return dest.groupby(units).sum()


def santa_cruz_units(frame, year):
    """Usa las claves DINE y reúne circuitos rurales con pocos electores."""
    units = []
    cross = []
    for section, circuit in frame.index:
        unit = f"{section:02d} · {circuit}"
        if circuit in {"4", "4A"} and section == 1:
            unit = "01 · 4 + 4A"
        if circuit in {"12", "12A", "12B"} and section in {2, 4}:
            unit = "12 + 12A + 12B · Bajo Caracoles / Lago Posadas"
        units.append(unit)
        cross.append(dict(anio=year, seccion=section, circuito=circuit, unidad=unit))
    result = frame.groupby(units).sum()
    assert result.sum().equals(frame.sum())
    return result, cross


def pair(origin, dest, cfg, electorate):
    idx = origin.index.intersection(dest.index).sort_values()
    a, b = origin.loc[idx], dest.loc[idx]
    ratio = b.sum(axis=1) / a.sum(axis=1)
    keep = ratio.div(ratio.median()).between(*RATIO)
    omitted = [f"Solo origen: {n}" for n in origin.index.difference(dest.index)]
    omitted += [f"Solo destino: {n}" for n in dest.index.difference(origin.index)]
    omitted += [f"Padrón fuera del intervalo de crecimiento relativo: {n}"
                for n in idx[~keep]]
    a, b = a.loc[keep], b.loc[keep]
    a = a[[c for c in a.columns if c not in SPECIAL] + SPECIAL]
    b = b[[c for c in b.columns if c not in SPECIAL] + SPECIAL]
    assert (a.sum() > 0).all() and (b.sum() > 0).all()
    reached = float(a.values.sum() / electorate[0])
    cfg = dict(cfg, serie="2023", destino="Diputados nacionales 26/10/2025",
               base="padrón de las unidades comparables", fuente_destino=DN_SOURCE,
               cobertura_provincial=reached, cobertura_origen=reached,
               cobertura_destino=float(b.values.sum() / electorate[1]),
               padron_total_origen=electorate[0], padron_total_destino=electorate[1],
               filtro_razon_crecimiento=list(RATIO), crecimiento_padron_mediano=float(ratio.median()),
               pendientes=omitted, foco_lado="origen")
    return a, b, cfg


def bases():
    dn = read_votes(DN25)
    raw_santa = read_votes(SC23)
    result = {}
    for dist, prefix in [(7, "chubut"), (20, "santacruz")]:
        rows = dn[dn.distrito_id.eq(dist)]
        dest = circuit_counts(rows, rows.agrupacion_id.map(DN_LABELS[dist]))
        padron_dest = int(rows.drop_duplicates(KEY).mesa_electores.sum())
        assert int(dest.values.sum()) == {7: 480_484, 20: 271_618}[dist]
        if dist == 7:
            a = chubut_localidades()
            b = chubut_units(a, dest, rows)
            assert b.sum().equals(dest.sum())
            specs = [("", a, "Gobernador 30/07/2023", ["Torres · Juntos por el Cambio", "Treffinger · PLICH"])]
            cfg = dict(nombre="Chubut", nivel="localidades y grupos de circuitos", fuente=CH_SOURCE,
                       nota="Gobernador: definitivo por localidad. Diputados: provisorio DINE, circuitos reunidos a las localidades de 2023. Paso de Indios quedó afuera porque sus mesas de 2025 figuran sin escrutar.")
            padron_origen = 474_242
        else:
            a, cross_a = santa_cruz_units(circuit_counts(raw_santa, raw_santa.agrupacion_id.map(SC_LEMAS)), 2023)
            sub, _ = santa_cruz_units(circuit_counts(raw_santa, raw_santa.lista_nombre.map(SC_SUBLEMAS)), 2023)
            b, cross_b = santa_cruz_units(dest, 2025)
            assert a.values.sum() == sub.values.sum() == 262_220
            pd.DataFrame(cross_a + cross_b).to_csv(HERE / "patagonia_santacruz_circuitos.csv",
                                                  index=False, encoding="utf-8-sig")
            specs = [("", a, "Gobernador 13/08/2023 · lemas", ["Por Santa Cruz", "Unión por la Patria"]),
                     ("_sublemas", sub, "Gobernador 13/08/2023 · candidaturas", ["Claudio Vidal", "Pablo Grasso"])]
            cfg = dict(nombre="Santa Cruz", nivel="circuitos y uniones", fuente=SC_SOURCE,
                       nota="Provisorios DINE. La elección provincial de gobernador se hizo el mismo día que las PASO nacionales. Santa Cruz Puede fue el sublema de Claudio Vidal dentro de Por Santa Cruz.")
            padron_origen = 265_608

        for suffix, a, label, focus in specs:
            name = f"{prefix}_gob2023_dn2025{suffix}"
            result[name] = pair(a, b, dict(cfg, id=name, origen=label, foco=focus),
                                (padron_origen, padron_dest))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extraer", action="store_true", help="regenerar recortes desde los originales DINE")
    if parser.parse_args().extraer:
        extract()
    for key, (a, b, cfg) in bases().items():
        print(key, len(a), cfg["cobertura_origen"], cfg["cobertura_destino"], cfg["pendientes"])
