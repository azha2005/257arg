"""Recorta de las hojas del índice las filas citadas en SIGNATURAS y arma recortes/hallazgos.png."""
import re, pytesseract
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
A = Path(__file__).resolve().parent
# (grupo, tomo, página PDF, número de expediente a buscar, filas extra hacia abajo, leyenda)
ITEMS = [
 ("PRESIDENCIALES", "1868B", 41, "967", 13, "1868 · leg. 12-16, exp. 967/0 a 969/1 · actas y registros de las elecciones de electores (442 fs.)"),
 ("", "1880-1881", 22, "363", 1, "1880 · leg. 7, exp. 363/0 · comicio de Azul, actas para Pres. y Vice (30 fs.)"),
 ("", "1880-1881", 24, "390", 1, "1880 · leg. 7, exp. 390/0 · Maipú, acta del escrutinio de electores (3 fs.)"),
 ("", "1880-1881", 100, "1757", 1, "1880-1883 · leg. 23, exp. 1757/0 · varios partidos remiten las actas de 1880 y 1883 (500 fs.)"),
 ("", "1886", 23, "409", 1, "1886 · leg. 5, exp. 409/0 · elecciones de Presidente y Vice (127 fs.)"),
 ("", "1892A", 22, "268", 1, "1892 · leg. 4, exp. 268/0 · ley y registros para la elección de Pres. y Vice (2 fs.)"),
 ("", "1892A", 30, "417", 1, "1892 · leg. 6, exp. 417/2 · junta de elecciones nac., electores de Pres. y Vice (30 fs.)"),
 ("DIPUTADOS NACIONALES", "1872-1873", 63, "3/0", 1, "1873 · leg. 1, exp. 3/0 · escrutinio de las elecciones de Dip. al Congreso (4 fs.)"),
 ("", "1874-1875", 32, "531", 1, "1874 · leg. 11, exp. 531/0 · Cám. Dip. de la Nación, elecciones del 1.º de febrero (17 fs.)"),
 ("", "1880-1881", 8, "119", 1, "1880 · leg. 3, exp. 119/0 · antecedentes de elecciones de dip. nacionales (307 fs.)"),
 ("", "1890A", 50, "655", 1, "1890 · leg. 8, exp. 655/0 · escrutinio de diputados al Congreso (3 fs.)"),
 ("", "1894", 30, "457", 1, "1894 · leg. 5, exp. 457/0 · remisión de registros de elecciones dip. nacionales (3 fs.)"),
 ("", "1900", 51, "811", 1, "1900 · leg. 7, exp. 811/0 · telegramas de las elecciones de dip. al Congreso (221 fs.)"),
 ("", "1900", 56, "879", 2, "1900 · leg. 8, exp. 879/0 y 880/0 · partes de las elecciones del 25 de marzo (70 y 75 fs.)"),
 ("1874: LO QUE HAY", "1874-1875", 16, "272", 1, "1874 · leg. 5, exp. 272/0 · Cám. Sen., acta de insaculación para la elección de Pres. y Vice (7 fs.)"),
 ("", "1874-1875", 23, "392", 2, "1874 · leg. 7, exp. 392/0 y 393/0 · notas y carpetas del mes de abril (5 y 31 fs.)"),
 ("", "1874-1875", 23, "394", 2, "1874 · leg. 7-8, exp. 394/0 y 395/0 · elecciones de diputados y senadores provinciales (200 y 280 fs.)"),
 ("", "1874-1875", 31, "516", 1, "1874 · leg. 11, exp. 516/0 · Colegio electoral, organización definitiva (26 fs.)"),
]
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
try:
    F = ImageFont.truetype("arial.ttf", 22); FB = ImageFont.truetype("arialbd.ttf", 30)
except OSError:
    F = FB = ImageFont.load_default()
W = 940
piezas = []
for grupo, tomo, pag, tok, extra, ley in ITEMS:
    im = Image.open(A / "img" / f"{tomo}_p{pag:03d}.jpg").convert("L")
    if im.width != W:
        im = im.resize((W, round(im.height * W / im.width)))
    d = pytesseract.image_to_data(im, config="--psm 6", output_type=pytesseract.Output.DICT)
    ys = [d["top"][i] for i, t in enumerate(d["text"])
          if tok in t.replace(" ", "") and d["left"][i] < W * 0.45 and d["top"][i] > 150]
    if ys:
        y0 = max(0, min(ys) - 45); y1 = min(im.height, min(ys) + 70 * extra + 70)
        ok = ""
    else:
        y0, y1, ok = 150, im.height, " (fila no localizada: hoja entera)"
    piezas.append((grupo, ley + f"  [{tomo}, pág. PDF {pag}]" + ok, im.crop((0, y0, W, y1))))
    print(tomo, pag, tok, "ok" if ys else "NO")
H = sum((50 if g else 0) + 34 + p.height + 16 for g, _, p in piezas) + 20
out = Image.new("RGB", (W + 40, H), "white"); dr = ImageDraw.Draw(out); y = 10
for g, ley, p in piezas:
    if g:
        dr.text((20, y + 10), g, fill=(140, 20, 20), font=FB); y += 50
    dr.text((20, y + 4), ley, fill=(20, 20, 20), font=F); y += 34
    out.paste(p, (20, y)); dr.rectangle((19, y - 1, 20 + W, y + p.height), outline=(180, 180, 180)); y += p.height + 16
out.save(A / "recortes" / "hallazgos.png"); print(out.size)
