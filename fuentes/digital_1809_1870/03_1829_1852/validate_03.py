import csv
import os
import re

OUT_DIR = r"e:/dataeleccproyecto/transcripciones/1809_1870_relevamiento/03_1829_1852"
EXPECTED_HEADER = [
    "eleccion", "fecha", "provincia", "unidad_territorial", "tipo_unidad",
    "lista_o_candidato", "votos_literal", "votos_num", "votantes_literal",
    "votantes_num", "tipo_cifra", "fuente", "archivo_o_url", "pagina_pdf",
    "pagina_impresa", "metodo_lectura", "observaciones"
]
MISSING_TOKENS = {"", "-", "*", "s/d", "blanco", "no hubo", "ilegible"}

def parse_lit_int(lit):
    s = lit.strip().rstrip("*")
    if not s or s.lower() in MISSING_TOKENS:
        return None
    # Thousands separator '.' or ',' in historical Spanish digits (no decimals in vote counts)
    if re.fullmatch(r"\d{1,3}([.,]\d{3})+", s) or re.fullmatch(r"\d+", s):
        return int(s.replace(".", "").replace(",", ""))
    return "COMPLEX"

def main():
    csv_files = sorted(f for f in os.listdir(OUT_DIR) if f.endswith(".csv"))
    print(f"Found {len(csv_files)} CSV files in {OUT_DIR}:")
    total_rows = 0
    errors = []

    for fn in csv_files:
        path = os.path.join(OUT_DIR, fn)
        with open(path, "rb") as bf:
            raw = bf.read()
        if raw.startswith(b"\xef\xbb\xbf"):
            errors.append(f"{fn}: has UTF-8 BOM")
        text = raw.decode("utf-8")
        rows = list(csv.reader(text.splitlines()))
        if not rows:
            errors.append(f"{fn}: empty file")
            continue
        header = rows[0]
        if header != EXPECTED_HEADER:
            errors.append(f"{fn}: header mismatch: {header}")
        data = rows[1:]
        total_rows += len(data)
        print(f"  - {fn}: {len(data)} rows")

        for idx, r in enumerate(data, start=2):
            if len(r) != 17:
                errors.append(f"{fn}:{idx}: expected 17 cols, got {len(r)}")
                continue
            d = dict(zip(EXPECTED_HEADER, r))
            if d["metodo_lectura"] != "visual_png":
                errors.append(f"{fn}:{idx}: metodo_lectura={d['metodo_lectura']!r}")
            for lit_col, num_col in [("votos_literal", "votos_num"), ("votantes_literal", "votantes_num")]:
                lit = d[lit_col].strip()
                num = d[num_col].strip()
                if lit.lower() in MISSING_TOKENS and num != "":
                    errors.append(f"{fn}:{idx}: {lit_col}={lit!r} must leave {num_col} empty, got {num!r}")
                parsed = parse_lit_int(lit)
                if isinstance(parsed, int):
                    if num != str(parsed):
                        errors.append(f"{fn}:{idx}: {lit_col}={lit!r} -> expected {parsed}, got {num!r}")
                elif parsed is None and num != "":
                    errors.append(f"{fn}:{idx}: {lit_col}={lit!r} -> expected empty {num_col}, got {num!r}")

    # Specific closure & consistency checks
    def load_dicts(fn):
        with open(os.path.join(OUT_DIR, fn), encoding="utf-8") as f:
            return list(csv.DictReader(f))

    if "bsas_1835_plebiscito.csv" in csv_files:
        r35 = load_dicts("bsas_1835_plebiscito.csv")
        v_sum = sum(int(r["votos_num"]) for r in r35 if r["votos_num"])
        tot_v = int(r35[2]["votantes_num"])
        if v_sum != tot_v:
            errors.append(f"bsas_1835_plebiscito.csv: {v_sum} != {tot_v}")

    if "bsas_1842_noviembre_ciudad.csv" in csv_files:
        r42 = load_dicts("bsas_1842_noviembre_ciudad.csv")
        vals = [(r["lista_o_candidato"], int(r["votos_num"])) for r in r42]
        print(f"  Check 1842: {len(r42)} candidates, range {min(v for _, v in vals)}..{max(v for _, v in vals)}")
        for name, expected in [("D. Romualdo Gaete", 5264), ("D. Celestino Vidal", 5264)]:
            got = dict(vals).get(name)
            if got != expected:
                errors.append(f"bsas_1842_noviembre_ciudad.csv: {name} expected {expected}, got {got}")

    if "bsas_1852_abril_ciudad.csv" in csv_files:
        r52 = load_dicts("bsas_1852_abril_ciudad.csv")
        print(f"  Check 1852-04: {len(r52)} candidates, max={r52[0]['votos_num']}, min={r52[-1]['votos_num']}")

    if "bsas_1852_mayo_complementaria.csv" in csv_files:
        r52m = load_dicts("bsas_1852_mayo_complementaria.csv")
        print(f"  Check 1852-05: {len(r52m)} candidates, max={r52m[0]['votos_num']}, min={r52m[-1]['votos_num']}")

    if "academicos_campana_1830_1844.csv" in csv_files:
        rac = load_dicts("academicos_campana_1830_1844.csv")
        fs_rows = [r for r in rac if r["eleccion"].startswith("Eleccion rural (Frontera sur") and r["unidad_territorial"] != "Total frontera sur"]
        fs_tot = [r for r in rac if r["unidad_territorial"] == "Total frontera sur"]
        if fs_rows and fs_tot:
            s = sum(int(r["votantes_num"]) for r in fs_rows)
            if s != int(fs_tot[0]["votantes_num"]):
                errors.append(f"academicos 1838 frontera sur sum {s} != {fs_tot[0]['votantes_num']}")
        s12_sub = [r for r in rac if r["eleccion"].startswith("Eleccion rural (12a Seccion") and r["votos_num"] and r["unidad_territorial"] not in ("Sub-total escrutinio oficial", "Total general (con s/d = 25,3%)")]
        sub_row = [r for r in rac if r["unidad_territorial"] == "Sub-total escrutinio oficial"]
        if s12_sub and sub_row:
            s = sum(int(r["votos_num"]) for r in s12_sub)
            if s != int(sub_row[0]["votos_num"]):
                errors.append(f"academicos 1842 12a seccion subtotal {s} != {sub_row[0]['votos_num']}")

    print(f"TOTAL ROWS: {total_rows}")
    if errors:
        print("ERRORS:")
        for e in errors:
            print("  !", e)
        raise SystemExit(1)
    else:
        print("ALL VALIDATION CHECKS PASSED!")

if __name__ == "__main__":
    main()
