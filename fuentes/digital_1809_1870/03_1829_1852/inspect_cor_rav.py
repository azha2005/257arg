import json, os, re, sys, io, concurrent.futures
import pymupdf, pytesseract
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
raw = r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852"

# 1. Check Corrientes RO in ocr_index and render sample pages
cor_dir = os.path.join(raw, "bnmm", "corrientes_ro")
for fn in sorted(os.listdir(cor_dir)):
    d = pymupdf.open(os.path.join(cor_dir, fn))
    print(f"Corrientes {fn}: {len(d)} pp")
    # check page size
    print("  rect0:", d[0].rect, "rect10:", d[min(10, len(d)-1)].rect)
    d.close()

# 2. Check Ravignani T.IV exact pages for Convencion Santa Fe 1828-1829 (pages 1-260)
rav_pdf = os.path.join(raw, "ravignani", "asambleas-constituyentes-argentinas_t04_1937.1.pdf")
doc = pymupdf.open(rav_pdf)
print("\n=== RAVIGNANI T.IV ACTAS DE PODERES / ELECCIONES (pp. 1-255) ===")
hits_rav = []
for i in range(min(255, len(doc))):
    t = doc[i].get_text("text") or ""
    if re.search(r"poderes|diploma|comisi[oó]n\s+de\s+poderes|elecci[oó]n|votos|escrutinio|sufrag", t, re.I):
        nums = re.findall(r"\b\d+\s+(?:votos|sufrag)|(?:votos|sufrag)[^\n.]{0,30}\d+", t, re.I)
        if nums or re.search(r"poderes|diploma|escrutinio", t, re.I):
            hits_rav.append((i+1, len(nums), re.sub(r"\s+", " ", t)[:160]))
for h in hits_rav[:40]:
    print(" ", h)
doc.close()
