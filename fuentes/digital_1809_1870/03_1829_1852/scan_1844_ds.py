import os, re, io, pymupdf, pytesseract
from PIL import Image
import concurrent.futures

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
raw = r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852"
pdf_p = os.path.join(raw, "ia", "diariodesesione06reprgoog.pdf")

doc = pymupdf.open(pdf_p)
n = len(doc)
doc.close()
print("1844 Diario pages:", n, flush=True)

def scan_pg(i):
    d = pymupdf.open(pdf_p)
    pg = d[i]
    pix = pg.get_pixmap(matrix=pymupdf.Matrix(130/72.0, 130/72.0), colorspace=pymupdf.csGRAY, alpha=False)
    img = Image.open(io.BytesIO(pix.tobytes("png")))
    t = pytesseract.image_to_string(img, lang="eng", config="--psm 3")
    d.close()
    if re.search(r"elecci|escrutin|sufrag|parroquia|secci[oó]n|voto|electo", t, re.I):
        nums = re.findall(r"\b\d{2,4}\b", t)
        return (i+1, len(nums), re.sub(r"\s+", " ", t)[:200])
    return None

with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
    for res in ex.map(scan_pg, range(n)):
        if res:
            print(f"  p.{res[0]} (nums={res[1]}): {res[2]}", flush=True)
