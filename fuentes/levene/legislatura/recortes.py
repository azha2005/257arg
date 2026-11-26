"""Recortes de las entradas de los índices de la Legislatura citadas en el pedido al AHPBA.

Cada recorte junta la línea del legajo (si está en el libro) y la entrada, con un rótulo arriba.
Salida: recortes/NN_<año>_<cámara>.png. Uso: python recortes.py
"""
import re, subprocess, unicodedata
from pathlib import Path
import pytesseract
from PIL import Image, ImageDraw, ImageFont

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
AQUI = Path(__file__).resolve().parent
OUT, TMP = AQUI / "recortes", AQUI / "img" / "r150"
PDF = {"D": "Diputados_1853-1882.pdf", "S1": "Senado_V1.pdf", "S2": "Senado_V2.pdf"}
NOM = {"D": "Índice de la Cámara de Diputados 1853-1882", "S1": "Índice de la Cámara de Senadores, vol. V, 1.ª parte",
       "S2": "Índice de la Cámara de Senadores, vol. V, 2.ª parte"}

# (archivo, título, [(libro, pág. PDF, inicio, fin)]); fin = n.º de líneas o regex (excluida) o None (hasta el final)
ITEMS = [
    ("01_1853_diputados", "Año 1853, C. 48 - A. 5 - Legajo 70: N.º 136, 136 1/3, 139 2/3",
     [("D", 13, r"Legajo 70", 1), ("D", 13, r"COMISION DE PET", None), ("D", 14, r"Octubre 30", r"^Nov")]),
    ("02_1855_diputados", "Año 1855, C. 48 - A. 5 - Legajo 74: N.º 93, 94 y 95",
     [("D", 33, r"Legajo 74", 1), ("D", 33, r"Junio 10", r"Proyectos sobre")]),
    ("03_1858_diputados", "Año 1858, C. 50 - A. 1 - Legajo 81: N.º 69",
     [("D", 53, r"Legaio 81|Legajo 81", 1), ("D", 53, r"Marzo 28", r"Abril")]),
    ("04_1859_senado", "Año 1859, C. 50 - A. 4 - N.º 13 (anexo: 50-3-13), legajos 1 a 4: N.º 41",
     [("S1", 30, r"A[RNÑ]O 1\d", 2), ("S1", 32, r"Abril 14", r"relacionada")]),
    ("05_1860_diputados", "Año 1860, C. 50 - A. 1 - Legajo 84: N.º 51, 52 y 54",
     [("D", 62, r"Legajo 84", 1), ("D", 65, r"Acta de las elecciones", r"COMISION ESPECIAL")]),
    ("06_1860_senado", "Año 1860, C. 50 - A. 4 - N.º 14, legajos 1 a 4: N.º 12",
     [("S1", 34, r"Legajos|N. ?14 ", 1), ("S1", 34, r"Acta de las elecciones", r"Junio")]),
    ("07_1861_diputados", "Año 1861, C. 50 - A. 1 - Legajo 85: N.º 43 y 44",
     [("D", 66, r"Legajo 85", 1), ("D", 69, r"Elecciones practicadas en la", r"cuatro diputados")]),
    ("08_1861_senado", "Año 1861, C. 50 - A. 4 - N.º 15, legajos 1 a 4: N.º 17 y 18",
     [("S1", 37, r"A[RNÑ]O 1\d", 2), ("S1", 38, r"ELECCIONES|E L E C", r"PENS|P E N S")]),
    ("09_1862_diputados", "Año 1862, C. 50 - A. 1 - Legajo 86: N.º 15",
     [("D", 71, r"Legajo 86", 1), ("D", 72, r"Colegio de Electores", 3)]),
    ("10_1868_senado", "Año 1868, C. 50 - A. 4 - N.º 23, legajos 1 a 4: N.º 87 y 88",
     [("S1", 61, r"Legaj|egaj|N.? ?23", 1), ("S1", 66, r"Nota .{1,3}presidente de la C", r"Informe de los")]),
    ("11_1874_senado", "Año 1874, C. 50 - A. 4 - N.º 35, legajos 3 y 4: N.º 149",
     [("S2", 6, r"NOTAS VARIAS", r"Tavila|Invitaci|150")]),
    ("12_1881_senado", "Año 1881, C. 52 - A. 1 - N.º 54 (antes 50-5-54), legajos 3 y 4: N.º 123",
     [("S2", 67, r"Legaj", 1), ("S2", 71, r"Febrero 7", 4)]),
]


def sin_tildes(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def pagina(libro, p):
    TMP.mkdir(parents=True, exist_ok=True)
    f = TMP / f"{libro}_{p:03d}.png"
    if not f.exists():
        subprocess.run(["pdftoppm", "-f", str(p), "-l", str(p), "-r", "150", "-gray", "-png", "-singlefile",
                        str(AQUI / PDF[libro]), str(f.with_suffix(""))], check=True)
    return Image.open(f).convert("RGB")


def lineas(img):
    d = pytesseract.image_to_data(img, lang="eng", config="--psm 4", output_type=pytesseract.Output.DICT)
    L = {}
    for i, t in enumerate(d["text"]):
        if not t.strip():
            continue
        k = (d["block_num"][i], d["par_num"][i], d["line_num"][i])
        x, y, w, h = d["left"][i], d["top"][i], d["width"][i], d["height"][i]
        a = L.setdefault(k, {"t": [], "x0": x, "y0": y, "x1": x + w, "y1": y + h})
        a["t"].append(t); a["x0"] = min(a["x0"], x); a["y0"] = min(a["y0"], y)
        a["x1"] = max(a["x1"], x + w); a["y1"] = max(a["y1"], y + h)
    out = sorted(L.values(), key=lambda a: a["y0"])
    for a in out:
        a["t"] = sin_tildes(" ".join(a["t"]))
    return [a for a in out if a["y1"] - a["y0"] < 80]


def recorte(libro, p, ini, fin):
    img = pagina(libro, p)
    L = lineas(img)
    i = next((k for k, a in enumerate(L) if re.search(ini, a["t"], re.I)), None)
    if i is None:
        print(f"  NO encontré «{ini}» en {libro} p{p}")
        return None
    if fin is None:
        j = len(L)
    elif isinstance(fin, int):
        j = i + fin
    else:
        j = next((k for k in range(i + 1, len(L)) if re.search(fin, L[k]["t"], re.I)), len(L))
    y0, y1 = L[i]["y0"] - 12, L[j - 1]["y1"] + 12
    W = img.width
    return img.crop((int(W * 0.06), max(0, y0), int(W * 0.94), min(img.height, y1)))


def main():
    OUT.mkdir(exist_ok=True)
    try:
        fuente = ImageFont.truetype("arial.ttf", 24); chica = ImageFont.truetype("arial.ttf", 18)
    except OSError:
        fuente = chica = ImageFont.load_default()
    for nombre, titulo, piezas in ITEMS:
        partes = []
        for libro, p, ini, fin in piezas:
            r = recorte(libro, p, ini, fin)
            if r is not None:
                partes.append((f"{NOM[libro]}, pág. PDF {p}", r))
        W = max(r.width for _, r in partes)
        H = 50 + sum(r.height + 34 for _, r in partes)
        lam = Image.new("RGB", (W, H), "white")
        d = ImageDraw.Draw(lam)
        d.text((14, 12), titulo, fill=(150, 0, 0), font=fuente)
        y = 50
        for rot, r in partes:
            d.text((14, y + 6), rot, fill=(90, 90, 90), font=chica)
            y += 34
            lam.paste(r, (0, y))
            d.rectangle((1, y, W - 2, y + r.height - 1), outline=(200, 40, 40), width=2)
            y += r.height
        lam.save(OUT / f"{nombre}.png", optimize=True)
        print(nombre, lam.size)


if __name__ == "__main__":
    main()
