"""Recortes a 200 dpi de las filas de expedientes de electores de presidente (Ministerio de Gobierno).

Cada lámina lleva la fila de títulos de columnas de la hoja y la fila (o filas) del expediente.
Salida: recortes/electores_NN.png. Uso: python recortes_electores.py
"""
import subprocess
from pathlib import Path
import pytesseract
from PIL import Image, ImageDraw, ImageFont

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
A = Path(__file__).resolve().parent
TMP = A / "img" / "r200"
PDF = {"1868B": Path(r"C:\Users\JC\Downloads\C. 2c - 1868 - MG.pdf"),
       "1880-1881": A.parent / "indices" / "MG_1880-1881.pdf",
       "1886": A.parent / "indices" / "MG_1886.pdf",
       "1892A": A.parent / "indices" / "MG_1892A.pdf",
       "1872-1873": A.parent / "indices" / "MG_1872-1873.pdf",
       "1874-1875": Path(r"C:\Users\JC\Downloads\C.5 - 1874-75 - MG.pdf"),
       "1890A": A.parent / "indices" / "MG_1890A.pdf",
       "1894": A.parent / "indices" / "MG_1894.pdf",
       "1900": A.parent / "indices" / "MG_1900.pdf"}
# (tomo, página PDF, expediente a buscar, filas, título)
ITEMS = [
    ("1868B", 41, "967/0", 99, "1868, legajos 12 a 16, expedientes 967/0 a 969/1: remisión de actas y registros de las elecciones de electores (442 fs.)"),
    ("1880-1881", 100, "1757/0", 1, "1880, legajo 23, expediente 1757/0: varios partidos remiten las actas de las elecciones de 1880 y 1883 (500 fs.)"),
    ("1880-1881", 22, "363/0", 1, "1880, legajo 7, expediente 363/0: el presidente del comicio de Azul eleva las actas de la elección de presidente y vice (30 fs.)"),
    ("1880-1881", 24, "390/0", 1, "1880, legajo 7, expediente 390/0: el juez de paz de Maipú adjunta el acta del escrutinio de electores (3 fs.)"),
    ("1886", 23, "409/0", 1, "1886, legajo 5, expediente 409/0: sobre elecciones de presidente y vicepresidente de la República (127 fs.)"),
    ("1892A", 30, "417/2", 1, "1892, legajo 6, expediente 417/2: junta de elecciones nacionales, elección de electores de presidente y vice (30 fs.)"),
    ("1872-1873", 63, "3/0", 1, "1873, legajo 1, expediente 3/0: escrutinio de las elecciones de diputados al Congreso (4 fs.)"),
    ("1874-1875", 32, "531/0", 1, "1874, legajo 11, expediente 531/0: Cámara de Diputados de la Nación, elecciones del 1.º de febrero de 1874 (17 fs.)"),
    ("1880-1881", 8, "119/0", 1, "1880, legajo 3, expediente 119/0: antecedentes de las elecciones de diputados nacionales (307 fs.)"),
    ("1890A", 50, "655/0", 1, "1890, legajo 8, expediente 655/0: junta electoral, escrutinio de las elecciones de diputados al Congreso (3 fs.)"),
    ("1894", 30, "457/0", 1, "1894, legajo 5, expediente 457/0: junta electoral, remisión de registros de elecciones de diputados nacionales (3 fs.)"),
    ("1900", 56, "879/0", 2, "1900, legajo 8, expedientes 879/0 y 880/0: partes de las elecciones del 25 de marzo (70 y 75 fs.)"),
    ("1874-1875", 23, "392/0", 2, "1874, legajo 7, expedientes 392/0 y 393/0: notas y carpetas del mes de abril (5 y 31 fs.)"),
    ("1874-1875", 31, "516/0", 1, "1874, legajo 11, expediente 516/0: Colegio electoral, organización (26 fs.)"),
]

# palabra del asunto para las filas que el OCR no lee por número
FIJO = {("1892A", 30): 2445, ("1880-1881", 8): 1511}
CLAVE = {"531/0": r"Naci.n\W*", "392/0": r"Notas"}


def pagina(tomo, p):
    TMP.mkdir(parents=True, exist_ok=True)
    f = TMP / f"{tomo}_{p:03d}.png"
    if not f.exists():
        subprocess.run(["pdftoppm", "-f", str(p), "-l", str(p), "-r", "200", "-gray", "-png", "-singlefile",
                        str(PDF[tomo]), str(f.with_suffix(""))], check=True)
    return Image.open(f).convert("RGB")


def main():
    try:
        F = ImageFont.truetype("arial.ttf", 26); FC = ImageFont.truetype("arial.ttf", 20)
    except OSError:
        F = FC = ImageFont.load_default()
    for n, (tomo, p, tok, filas, tit) in enumerate(ITEMS, 1):
        im = pagina(tomo, p)
        W, H = im.size
        d = pytesseract.image_to_data(im, config="--psm 6", output_type=pytesseract.Output.DICT)
        txt = [(t.replace(" ", ""), d["left"][i], d["top"][i], d["height"][i]) for i, t in enumerate(d["text"]) if t.strip()]
        norm = lambda t: t.lower().replace("o", "0").replace("l", "1").replace("i", "1")
        fila = [y for t, x, y, h in txt if norm(t).startswith(tok) and x < W * 0.5 and y > H * 0.08]
        if (tomo, p) in FIJO:  # fila que el OCR confunde con otra: posición vista a mano
            fila = [FIJO[(tomo, p)]]
        if not fila:
            import re
            num = tok.split("/")[0]
            fila = [y for t, x, y, h in txt if re.match(num + r"(/|$|\W)", norm(t)) and W * 0.1 < x < W * 0.5 and y > H * 0.08]
        if not fila:
            fila = [y for t, x, y, h in txt if num in t and x < W * 0.5 and y > H * 0.08]
        if not fila and tok in CLAVE:
            fila = [y for t, x, y, h in txt if re.fullmatch(CLAVE[tok], t) and x > W * 0.35]
        cab = [y for t, x, y, h in txt if t.upper().startswith(("LEGAJO", "EXPED", "ASUNTO", "FOJAS"))]
        alto = int(H / 38)  # alto aproximado de una fila
        piezas = []
        if cab and fila and min(cab) < min(fila):
            yc = min(cab)
            piezas.append(im.crop((0, max(0, yc - alto // 2), W, yc + alto)))
        if fila:
            y = min(fila)
            piezas.append(im.crop((0, max(0, y - alto // 2), W, min(H, y + alto * filas + alto // 2) if filas < 99 else H)))
            nota = ""
        else:
            piezas.append(im)
            nota = " (fila no localizada: hoja entera)"
        print(tomo, p, tok, "ok" if fila else "NO", "cab" if cab else "sin cab")
        alto_t = 90 + sum(x.height + 12 for x in piezas)
        Wt = max(W, int(F.getlength(tit)) + 40)
        lam = Image.new("RGB", (Wt, alto_t), "white")
        dr = ImageDraw.Draw(lam)
        dr.text((16, 12), "Ministerio de Gobierno (AHPBA), índice " + tomo + ", pág. PDF " + str(p) + nota, fill=(90, 90, 90), font=FC)
        dr.text((16, 44), tit, fill=(150, 0, 0), font=F)
        y = 90
        for x in piezas:
            lam.paste(x, (0, y))
            dr.rectangle((1, y, W - 2, y + x.height - 1), outline=(200, 40, 40), width=3)
            y += x.height + 12
        lam.save(A / "recortes" / f"mg_{n:02d}.png", optimize=True)


if __name__ == "__main__":
    main()
