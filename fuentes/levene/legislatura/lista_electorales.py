"""Lista de entradas sobre actas, registros y escrutinios de elecciones en los índices de la Legislatura
(Cámara de Diputados 1853-1882 y Cámara de Senadores 1854-1882), desde el OCR de Tesseract en txt/.
Año: en Diputados, el último «AÑO 18xx» de la página o anteriores; en Senado, el N.º de legajo del índice
convertido con el anexo. Es lista de trabajo: cada entrada hay que verla en la imagen."""
import re, csv
from pathlib import Path
A = Path(__file__).resolve().parent
NUM2ANIO = {2:1854,3:1854,4:1855,7:1856,8:1857,11:1858,13:1859,14:1860,15:1861,18:1863,19:1864,20:1865,21:1866,22:1867,23:1868,24:1869,
            25:1870,26:1870,27:1871,28:1871,30:1872,31:1872,32:1873,33:1873,34:1874,35:1874,37:1875,38:1875,39:1876,40:1876,41:1876,
            42:1877,43:1877,45:1878,46:1878,47:1878,48:1879,49:1879,50:1880,53:1881,54:1881,56:1882,57:1882}
PAT = re.compile(r"(acta|registro|escrutin|resultado)s?.{0,40}elecc|elecc.{0,40}(acta|registro|escrutin)|electores de presiden|presidente y vice.{0,15}(de la )?(rep|naci)|diputados (al congreso|nacionales)", re.I)
filas = []
for tomo in ["Diputados_1853-1882", "Senado_V1", "Senado_V2"]:
    anio = None
    for f in sorted((A / "txt").glob(f"{tomo}_p*.txt")):
        pag = int(f.stem.rsplit("_p", 1)[1])
        lineas = f.read_text(encoding="utf-8", errors="replace").splitlines()
        for i, l in enumerate(lineas):
            m = re.search(r"A[ÑN]O (18\d\d)", l)
            if tomo.startswith("Dip") and m: anio = int(m.group(1))
            m = re.search(r"N\S{0,2}\s*(\d{1,2})\s*[-~=+]+\s*\S*\s*Leg", l)
            if tomo.startswith("Sen") and m and int(m.group(1)) in NUM2ANIO: anio = NUM2ANIO[int(m.group(1))]
            bloque = " ".join(x.strip() for x in lineas[i:i+3])
            if PAT.search(" ".join(x.strip() for x in lineas[i:i+2])) and not (filas and filas[-1]["pagina_pdf"] == pag and filas[-1]["linea"] >= i - 1):
                filas.append({"tomo": tomo, "anio": anio, "pagina_pdf": pag, "linea": i + 1, "texto": re.sub(r"\s+", " ", bloque)[:220]})
with open(A / "legislatura_electorales.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, list(filas[0])); w.writeheader(); w.writerows(filas)
print(len(filas))
for r in filas: print(r["tomo"][:3], r["anio"], r["pagina_pdf"], "|", r["texto"][:150])
