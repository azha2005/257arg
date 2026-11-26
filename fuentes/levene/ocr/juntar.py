"""Junta tsv/*.tsv en indice_completo.csv y filtra los expedientes electorales en electorales.csv.

Electoral = tema 04 o asunto con palabras de elecciones. Las filas de continuación (sin expediente)
heredan el expediente de la fila anterior. Columna «hoja» = tomo_pNNN (página del PDF).
"""
import csv, re, unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent
COLS = ["ficha", "anio", "legajo", "expediente", "fojas", "tema", "lugar", "asunto"]
CLAVE = re.compile(r"elec|elector|comici|escrut|registro c[ií]vico|registro electoral|mesa|sufrag|voto|votac|"
                   r"padr[oó]n|empadron|inscrip|diputad|senador|convencion|colegio electoral|junta (calificadora|receptora|escrutadora)|"
                   r"acta y reg|actas y reg|insacul", re.I)


def sin_tildes(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def main():
    filas = []
    for f in sorted((AQUI / "tsv").glob("*.tsv")):
        tomo, pag = f.stem.rsplit("_p", 1)
        previo = None
        for l in f.read_text(encoding="utf-8").splitlines():
            if l.startswith("#") or not l.strip():
                continue
            c = (l.split("\t") + [""] * 8)[:8]
            if len(l.split("\t")) > 8:  # tabuladores dentro del asunto
                c = l.split("\t")[:7] + [" ".join(l.split("\t")[7:])]
            d = dict(zip(COLS, [x.strip() for x in c]))
            if not d["expediente"] and previo:
                for k in ("anio", "legajo", "expediente", "fojas", "tema", "asunto"):
                    d[k] = d[k] or previo[k]
                d["continuacion"] = "1"
            else:
                d["continuacion"] = ""
                previo = d
            d["tomo"], d["pagina_pdf"] = tomo, int(pag)
            filas.append(d)
    out = ["tomo", "pagina_pdf"] + COLS + ["continuacion"]
    with open(AQUI / "indice_completo.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, out); w.writeheader(); w.writerows(filas)
    elec = [d for d in filas if not d["continuacion"] and
            (re.fullmatch(r"0?4", d["tema"].strip()) or CLAVE.search(sin_tildes(d["asunto"])))]
    with open(AQUI / "electorales.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, out); w.writeheader(); w.writerows(elec)
    print(f"{len(filas)} filas, {len(elec)} electorales")


if __name__ == "__main__":
    main()
