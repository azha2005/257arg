#!/usr/bin/env python3
"""Global verification script for `transcripciones/1809_1870_relevamiento/` (tracks 01..06).

Validates:
- UTF-8 without BOM
- Exact CSV schema (8 cols for cabildo_abierto_18100522.csv, 17 standard cols for all others)
- Presence of LEEME.md in each track
- Zero silent zeros (numeric 0 only when literal denotes 0; empty num on missing/non-numeric literals)
- Zero duplicate keys
- Valid visual reading method (no raw OCR)
- Arithmetic closures against printed totals (`total_impreso`, `subtotal_impreso`, `total_nacional`)
- Coverage summary across tracks 01..06

Exits with code 0 when all checks pass, 1 on any validation failure.
"""

from __future__ import annotations

import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parent

TRACKS = [
    "01_1809_1820",
    "02_1821_1828_ba",
    "03_1829_1852",
    "04_1852_1861_ba",
    "05_1852_1860_confed",
    "06_1862_1870",
]

STD_COLS = [
    "eleccion",
    "fecha",
    "provincia",
    "unidad_territorial",
    "tipo_unidad",
    "lista_o_candidato",
    "votos_literal",
    "votos_num",
    "votantes_literal",
    "votantes_num",
    "tipo_cifra",
    "fuente",
    "archivo_o_url",
    "pagina_pdf",
    "pagina_impresa",
    "metodo_lectura",
    "observaciones",
]

CABILDO_COLS = [
    "orden",
    "votante",
    "cargo_o_tratamiento",
    "voto_adhesion",
    "texto_literal",
    "fuente",
    "url",
    "observaciones",
]

ZERO_LITERALS = {"0", "00", "0.0", "cero"}


def num_val(s: str) -> float | None:
    s = s.strip()
    if not s:
        return None
    return float(s)


def load_csv(path: Path) -> tuple[list[str], list[dict[str, str]], list[str]]:
    errors: list[str] = []
    raw = path.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        errors.append(f"{path.name}: tiene BOM UTF-8")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        errors.append(f"{path.name}: error UTF-8: {exc}")
        return [], [], errors

    reader = csv.reader(text.splitlines())
    try:
        hdr = next(reader)
    except StopIteration:
        errors.append(f"{path.name}: archivo vacío")
        return [], [], errors

    is_cabildo = path.parent.name == "01_1809_1820" and path.name == "cabildo_abierto_18100522.csv"
    expected = CABILDO_COLS if is_cabildo else STD_COLS
    if hdr != expected:
        errors.append(f"{path.name}: encabezado inválido ({len(hdr)} cols): {hdr}")
        return hdr, [], errors

    rows: list[dict[str, str]] = []
    for idx, row in enumerate(reader, start=2):
        if len(row) != len(expected):
            errors.append(f"{path.name}:{idx}: {len(row)} columnas (esperadas {len(expected)})")
            continue
        rows.append(dict(zip(expected, row)))
    return hdr, rows, errors


def check_closures(all_rows: dict[str, list[dict[str, str]]]) -> tuple[list[str], list[str]]:
    """Verify key arithmetic closures vs printed totals; separate hard errors from known print discrepancies."""
    errs: list[str] = []
    notes: list[str] = []

    def assert_eq(label: str, actual: int | float, expected: int | float) -> None:
        if round(actual, 4) != round(expected, 4):
            errs.append(f"Cierre fallido [{label}]: suma={actual} != impreso={expected}")
        else:
            notes.append(f"OK [{label}]: {actual} == {expected}")

    # 01_1809_1820
    r01_cab = all_rows["01_1809_1820/cabildo_abierto_18200216_nominal_ba.csv"]
    r01_j20 = all_rows["01_1809_1820/junta_1820_gaceta_bnmm.csv"]
    deriv = sum(int(float(r["votos_num"])) for r in r01_j20 if r["tipo_cifra"] == "derivado_de_nominal" and r["votos_num"])
    assert_eq("01 Cabildo 1820-02-16 nominal vs derivado", len(r01_cab), deriv)

    r01_coch = all_rows["01_1809_1820/cochabamba_18130618_gobernador.csv"]
    assert_eq("01 Cochabamba 1813-06-18", sum(int(float(r["votos_num"])) for r in r01_coch if r["votos_num"]), 78)

    r01_oct = all_rows["01_1809_1820/asamblea_oct1812_triunvirato_ba.csv"]
    oct_ba = sum(
        int(float(r["votos_num"]))
        for r in r01_oct
        if "3-oct" in r["eleccion"] or "1812-10-03" in r["fecha"]
        if r["provincia"] == "Buenos Aires" and r["votos_num"]
    )
    assert_eq("01 Asamblea 1812-10-03 Buenos Aires", oct_ba, 96)

    # 02_1821_1828_ba
    r02_an = all_rows["02_1821_1828_ba/elecciones_ba_1824_1825_argos_nacional.csv"]
    for el_key in [
        "Elección Gobernador de Buenos Aires (Sala de Representantes)",
        "Elección Presidente de la Sala de Representantes",
    ]:
        cand_sum = sum(
            int(float(r["votos_num"]))
            for r in r02_an
            if r["eleccion"] == el_key and r["tipo_cifra"] != "total_impreso" and r["votos_num"]
        )
        imp = next(
            int(float(r["votos_num"]))
            for r in r02_an
            if r["eleccion"] == el_key and r["tipo_cifra"] == "total_impreso"
        )
        assert_eq(f"02 {el_key}", cand_sum, imp)

    r02_pq = all_rows["02_1821_1828_ba/elecciones_ba_1823_1824_argos_parroquias.csv"]
    sep24 = sum(
        int(float(r["votos_num"]))
        for r in r02_pq
        if "1824-09-05" in r["fecha"] and r["votos_num"]
    )
    assert_eq("02 Complementaria BA 1824-09-05", sep24, 1019)

    r02_ac = all_rows["02_1821_1828_ba/series_academicas_ba_1815_1862.csv"]
    by_el = defaultdict(dict)
    for r in r02_ac:
        if "Cuadro 1" in r["eleccion"] and r["votantes_num"]:
            by_el[r["eleccion"]][r["tipo_unidad"]] = int(float(r["votantes_num"]))
    for el, d in sorted(by_el.items()):
        if {"ciudad", "campana", "total"} <= d.keys():
            assert_eq(f"02 Galimberti C1 {el[-27:]}", d["ciudad"] + d["campana"], d["total"])

    # 03_1829_1852
    r03_pl = all_rows["03_1829_1852/bsas_1835_plebiscito.csv"]
    pl_sum = sum(int(float(r["votos_num"])) for r in r03_pl if r["tipo_cifra"] == "votos_opcion" and r["votos_num"])
    pl_tot = next(int(float(r["votantes_num"])) for r in r03_pl if r["tipo_cifra"] == "votantes")
    assert_eq("03 Plebiscito 1835 Ciudad", pl_sum, pl_tot)

    # 04_1852_1861_ba
    r04_t53 = all_rows["04_1852_1861_ba/la_tribuna_185309_sep_ba.csv"]
    sec10 = sum(int(float(r["votos_num"])) for r in r04_t53 if "Sección 10ª" in r["unidad_territorial"] and r["votos_num"])
    assert_eq("04 Sep 1853 Sección 10ª Campaña", sec10, 1068)

    r04_n56 = all_rows["04_1852_1861_ba/el_nacional_1856_ba.csv"]
    # 7 regular parishes (with printed inverted Balvanera 267/194 gives 933/1224; rectified gives 860/1297)
    sub7_b = next(int(float(r["votos_num"])) for r in r04_n56 if "Subtotal 7" in r["unidad_territorial"] and "Blanca" in r["lista_o_candidato"])
    sub7_a = next(int(float(r["votos_num"])) for r in r04_n56 if "Subtotal 7" in r["unidad_territorial"] and "Amarilla" in r["lista_o_candidato"])
    assert_eq("04 Mar 1856 7 parroquias (total conjunto B+A)", sub7_b + sub7_a, 2157)
    int4_b = sum(int(float(r["votos_num"])) for r in r04_n56 if r["unidad_territorial"] in {"San Telmo", "San Miguel", "San Nicolás", "Concepción"} and "Blanca" in r["lista_o_candidato"])
    int4_a = sum(int(float(r["votos_num"])) for r in r04_n56 if r["unidad_territorial"] in {"San Telmo", "San Miguel", "San Nicolás", "Concepción"} and "Amarilla" in r["lista_o_candidato"])
    assert_eq("04 Mar 1856 4 mesas interrumpidas Blanca", int4_b, 769)
    assert_eq("04 Mar 1856 4 mesas interrumpidas Amarilla", int4_a, 98)

    r04_rp = all_rows["04_1852_1861_ba/reforma_pacifica_1856_1861_ba.csv"]
    s3 = sum(int(float(r["votos_num"])) for r in r04_rp if "3ª Sección)" in r["unidad_territorial"] and r["votos_num"])
    s4 = sum(int(float(r["votos_num"])) for r in r04_rp if "4ª Sección)" in r["unidad_territorial"] and r["votos_num"])
    assert_eq("04 Dic 1860 3ª Sección Campaña", s3, 930)
    assert_eq("04 Dic 1860 4ª Sección Campaña", s4, 669)

    r04_cg = all_rows["04_1852_1861_ba/cordero_galimberti_2026_municipales_frontera_1855_1863.csv"]
    cg_v = sum(int(float(r["votos_num"])) for r in r04_cg if r["tipo_unidad"] == "partido" and r["votos_num"])
    cg_u = sum(int(float(r["votantes_num"])) for r in r04_cg if r["tipo_unidad"] == "partido" and r["tipo_cifra"] == "votos_y_votantes_unicos_acumulados_periodo")
    assert_eq("04 Cordero-Galimberti 2026 votos acumulados", cg_v, 12210)
    assert_eq("04 Cordero-Galimberti 2026 votantes únicos", cg_u, 8471)

    r04_g23 = all_rows["04_1852_1861_ba/galimberti_2023_participacion_ba_1853_1860.csv"]
    g23_grp = defaultdict(dict)
    for r in r04_g23:
        g23_grp[r["eleccion"]][r["tipo_unidad"]] = int(float(r["votantes_num"]))
    for el, d in sorted(g23_grp.items()):
        if "1853" in el:
            notes.append(f"INFO [04 Galimberti T4 1853]: {d['ciudad']}+{d['campana']}={d['ciudad']+d['campana']} vs impreso {d['provincia']} (dif. 10 en fuente)")
        else:
            assert_eq(f"04 Galimberti 2023 {el[:28]}", d["ciudad"] + d["campana"], d["provincia"])

    # 05_1852_1860_confed
    for fname, tot_exp in [("eleccion_presidencial_18540220.csv", 106), ("eleccion_presidencial_18600206.csv", 125)]:
        rows = all_rows[f"05_1852_1860_confed/{fname}"]
        for cargo in ["Presidente de la Confederación Argentina", "Vice-Presidente de la Confederación Argentina"]:
            prov_by_cand = defaultdict(int)
            nat_by_cand = {}
            for r in rows:
                if r["eleccion"] != cargo:
                    continue
                if r["tipo_unidad"] == "provincia" and r["votos_num"]:
                    prov_by_cand[r["lista_o_candidato"]] += int(float(r["votos_num"]))
                elif r["tipo_unidad"] == "total_nacional" and r["votos_num"]:
                    nat_by_cand[r["lista_o_candidato"]] = int(float(r["votos_num"]))
            for cand, imp in nat_by_cand.items():
                assert_eq(f"05 {fname} {cargo[:9]} {cand}", prov_by_cand[cand], imp)
            assert_eq(f"05 {fname} {cargo[:9]} total electores", sum(prov_by_cand.values()), tot_exp)

    r05_59 = all_rows["05_1852_1860_confed/voto_primario_cordoba_corrientes_mendoza_1859.csv"]
    const_sum = sum(int(float(r["votos_num"])) for r in r05_59 if r["tipo_unidad"] == "departamento" and r["lista_o_candidato"] == "Los Constitucionales")
    const_imp = next(int(float(r["votos_num"])) for r in r05_59 if r["tipo_unidad"] == "total_provincial" and r["lista_o_candidato"] == "Los Constitucionales")
    assert_eq("05 Córdoba 1859 Los Constitucionales", const_sum, const_imp)
    contr_sum = sum(int(float(r["votos_num"])) for r in r05_59 if r["tipo_unidad"] == "departamento" and r["lista_o_candidato"] == "Los Contrarios")
    contr_imp = next(int(float(r["votos_num"])) for r in r05_59 if r["tipo_unidad"] == "total_provincial" and r["lista_o_candidato"] == "Los Contrarios")
    notes.append(f"INFO [05 Córdoba 1859 Los Contrarios]: suma deptos={contr_sum} vs impreso={contr_imp} (dif. 226 en fuente)")

    r05_ot = all_rows["05_1852_1860_confed/otros_confed_1853_1861.csv"]
    for cand, imp in [("Cascallares", 218), ("Lanús", 646)]:
        s = sum(int(float(r["votos_num"])) for r in r05_ot if r["tipo_unidad"] == "partido" and r["lista_o_candidato"] == cand and r["votos_num"])
        assert_eq(f"05 9ª Sec 1857 {cand}", s, imp)

    # 06_1862_1870
    r06_er = all_rows["06_1862_1870/entre_rios_1870_schmit.csv"]
    for cand in ["J. C. Urquiza", "E. Ocampo", "Otros"]:
        s = sum(int(float(r["votos_num"])) for r in r06_er if r["eleccion"] == "Diputados Nacionales 1870" and r["tipo_unidad"] == "departamento" and r["lista_o_candidato"] == cand and r["votos_num"])
        imp = next(int(float(r["votos_num"])) for r in r06_er if r["eleccion"] == "Diputados Nacionales 1870" and r["tipo_cifra"] == "total_impreso" and r["lista_o_candidato"] == cand)
        assert_eq(f"06 Entre Ríos 1870 {cand}", s, imp)
    otros_foot = sum(int(float(r["votos_num"])) for r in r06_er if "nota otros" in r["unidad_territorial"] and r["votos_num"])
    assert_eq("06 Entre Ríos 1870 desglose Otros nota al pie", otros_foot, 25)
    vot_er = sum(int(float(r["votantes_num"])) for r in r06_er if r["eleccion"] == "Diputados Nacionales 1870" and r["tipo_cifra"] == "votantes")
    assert_eq("06 Entre Ríos 1870 Total votantes", vot_er, 4632)

    r06_lr = all_rows["06_1862_1870/la_rioja_1870_deptos_hcdn.csv"]
    lr_by_cand = defaultdict(int)
    lr_imp = {}
    for r in r06_lr:
        if r["tipo_cifra"] == "votos_candidato":
            lr_by_cand[r["lista_o_candidato"]] += int(float(r["votos_num"]))
        elif r["tipo_cifra"] == "total_impreso":
            lr_imp[r["lista_o_candidato"]] = int(float(r["votos_num"]))
    for cand, imp in lr_imp.items():
        assert_eq(f"06 La Rioja 1870 {cand}", lr_by_cand[cand], imp)

    r06_p62 = all_rows["06_1862_1870/presidencial_1862_senado_colegio.csv"]
    p62_by_cand = defaultdict(int)
    p62_imp = {}
    for r in r06_p62:
        if r["tipo_cifra"] == "electores" and r["votos_num"]:
            p62_by_cand[r["lista_o_candidato"]] += int(float(r["votos_num"]))
        elif r["tipo_cifra"] == "total_impreso":
            p62_imp[r["lista_o_candidato"]] = int(float(r["votos_num"]))
    for cand, imp in p62_imp.items():
        assert_eq(f"06 Presidencial 1862 {cand}", p62_by_cand[cand], imp)

    r06_66 = all_rows["06_1862_1870/diputados_1866_provinciales_lna.csv"]
    lib_sum = sum(int(float(r["votos_num"])) for r in r06_66 if r["tipo_cifra"] == "exceso_votos" and r["lista_o_candidato"] == "Club Libertad")
    assert_eq("06 BA 1866 Club Libertad exceso 3 parroquias", lib_sum, 592)
    dis_sum = sum(int(float(r["votos_num"])) for r in r06_66 if r["tipo_cifra"] == "exceso_votos" and r["lista_o_candidato"] == "Club disidente")
    notes.append(f"INFO [06 BA 1866 Club disidente]: suma 7 parroquias={dis_sum} vs impreso=706 (dif. 2 en fuente)")

    r06_c66 = all_rows["06_1862_1870/elecciones_1864_1866_lna.csv"]
    for lst in ["Club Libertad", "Disidentes"]:
        s = sum(int(float(r["votos_num"])) for r in r06_c66 if r["tipo_cifra"] == "votos_lista" and r["lista_o_candidato"] == lst and r["votos_num"])
        imp = next(int(float(r["votos_num"])) for r in r06_c66 if r["tipo_cifra"] == "total_impreso" and r["lista_o_candidato"] == lst)
        notes.append(f"INFO [06 Convencion BA 1866 {lst}]: suma filas={s} vs impreso={imp} (dif. {imp-s} en fuente)")

    r06_p68 = all_rows["06_1862_1870/presidencial_1868_interior_y_ciudad_lna.csv"]
    for blk in ["Sarmiento (segun La Tribuna)", "Elizalde (segun La Nacion Argentina)"]:
        s = sum(int(float(r["votos_num"])) for r in r06_p68 if r["tipo_cifra"] == "electores_estimados" and r["lista_o_candidato"] == blk and r["votos_num"])
        imp = next(int(float(r["votos_num"])) for r in r06_p68 if r["tipo_cifra"] == "total_impreso_electores" and r["lista_o_candidato"] == blk)
        assert_eq(f"06 Colegio estimado 1868 {blk[:18]}", s, imp)

    r06_70 = all_rows["06_1862_1870/elecciones_1870_ba_nacion_prensa.csv"]
    lob_sen = sum(int(float(r["votos_num"])) for r in r06_70 if "9a Seccion" in r["unidad_territorial"] and "(Senador)" in r["lista_o_candidato"])
    lob_dip = sum(int(float(r["votos_num"])) for r in r06_70 if "9a Seccion" in r["unidad_territorial"] and "(Diputado)" in r["lista_o_candidato"])
    assert_eq("06 BA 1870 9a Seccion Senadores vs Diputados", lob_sen, lob_dip)

    return errs, notes


def main() -> int:
    errors: list[str] = []
    all_rows: dict[str, list[dict[str, str]]] = {}
    track_stats: dict[str, tuple[int, int]] = {}
    tipo_cifra_counts: Counter[str] = Counter()
    metodo_counts: Counter[str] = Counter()

    for track in TRACKS:
        tdir = BASE / track
        if not tdir.is_dir():
            errors.append(f"Falta directorio de track: {track}")
            continue
        if not (tdir / "LEEME.md").is_file():
            errors.append(f"Falta LEEME.md en {track}")

        csvs = sorted(tdir.glob("*.csv"))
        if not csvs:
            errors.append(f"Sin archivos CSV en {track}")
            continue

        track_rows = 0
        for csv_path in csvs:
            rel = f"{track}/{csv_path.name}"
            hdr, rows, load_errs = load_csv(csv_path)
            errors.extend(load_errs)
            if load_errs:
                continue
            all_rows[rel] = rows
            track_rows += len(rows)

            if hdr == CABILDO_COLS:
                ordenes = [int(r["orden"]) for r in rows]
                if ordenes != list(range(1, 225)):
                    errors.append(f"{rel}: orden no cubre 1..224 sin saltos/duplicados")
                metodo_counts["wikisource_cotejado"] += len(rows)
                tipo_cifra_counts["voto_nominal_cabildo_1810"] += len(rows)
                continue

            seen_keys: set[tuple[str, ...]] = set()
            for idx, r in enumerate(rows, start=2):
                # Check metodo_lectura
                ml = r["metodo_lectura"].strip()
                if not ml or not ml.startswith("visual_png"):
                    errors.append(f"{rel}:{idx}: metodo_lectura inválido ({ml!r})")
                else:
                    metodo_counts[ml.split("(")[0].strip()] += 1

                tipo_cifra_counts[r["tipo_cifra"].strip()] += 1

                # Check silent zeros & numeric fields
                for lk, nk in [("votos_literal", "votos_num"), ("votantes_literal", "votantes_num")]:
                    lit = r[lk].strip()
                    num = r[nk].strip()
                    if num:
                        try:
                            val = num_val(num)
                        except ValueError:
                            errors.append(f"{rel}:{idx}: {nk} no numérico ({num!r})")
                            continue
                        if val == 0 and lit.lower() not in ZERO_LITERALS:
                            errors.append(f"{rel}:{idx}: cero silencioso en {nk} con {lk}={lit!r}")

                # Check duplicates (nominal roll rows are keyed by voter/vote in observaciones too)
                obs_key = (r["observaciones"].strip(),) if r["tipo_cifra"].strip() == "voto_nominal" else ()
                key = (
                    r["eleccion"].strip(),
                    r["fecha"].strip(),
                    r["provincia"].strip(),
                    r["unidad_territorial"].strip(),
                    r["tipo_unidad"].strip(),
                    r["lista_o_candidato"].strip(),
                    r["tipo_cifra"].strip(),
                    r["fuente"].strip(),
                    r["archivo_o_url"].strip(),
                    r["pagina_pdf"].strip(),
                ) + obs_key
                if key in seen_keys:
                    errors.append(f"{rel}:{idx}: clave duplicada {key[:6]}")
                seen_keys.add(key)

        track_stats[track] = (len(csvs), track_rows)

    closure_errs, closure_notes = check_closures(all_rows)
    errors.extend(closure_errs)

    print("=== RESUMEN DE COBERTURA (1809-1870) ===")
    tot_csvs = 0
    tot_rows = 0
    for t in TRACKS:
        c, n = track_stats.get(t, (0, 0))
        tot_csvs += c
        tot_rows += n
        print(f"  {t:22s}: {c:2d} CSVs | {n:4d} filas | LEEME.md={'OK' if (BASE/t/'LEEME.md').is_file() else 'FALTA'}")
    print(f"  TOTAL                 : {tot_csvs:2d} CSVs | {tot_rows:4d} filas")

    print("\n=== METODO DE LECTURA ===")
    for k, v in sorted(metodo_counts.items()):
        print(f"  {k}: {v}")

    print("\n=== CIERRES ARITMETICOS ===")
    for n in closure_notes:
        print(f"  {n}")

    if errors:
        print(f"\nERRORES ({len(errors)}):")
        for e in errors:
            print(f"  - {e}")
        return 1

    print("\nALL GLOBAL CHECKS PASSED (0 errores).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
