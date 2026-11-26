import os
import sys
import fitz
import pytesseract
from PIL import Image

RAW = r"e:/dataeleccproyecto/fuentes/digital_1809_1870/03_1829_1852"
PNG_DIR = os.path.join(RAW, "png")
os.makedirs(PNG_DIR, exist_ok=True)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def render(rel_pdf, page_1based, out_name, dpi=180):
    pdf_path = os.path.join(RAW, "bnmm", rel_pdf)
    if not os.path.exists(pdf_path):
        print(f"MISSING: {pdf_path}")
        return None
    doc = fitz.open(pdf_path)
    idx = page_1based - 1
    if idx >= len(doc):
        print(f"OUT OF RANGE: {rel_pdf} p.{page_1based} (len={len(doc)})")
        return None
    pix = doc[idx].get_pixmap(dpi=dpi)
    out_path = os.path.join(PNG_DIR, out_name)
    pix.save(out_path)
    print(f"RENDERED: {out_name} ({pix.width}x{pix.height})")
    return out_path

# 1. Render known compact leads
targets = [
    ("1831_lucero_mm/BNA_S001186263_18310511N0482.pdf", 3, "luc1831_0511_p3.png"),
    ("1832_lucero_mm/BNA_S001186263_18320505N0763.pdf", 3, "luc1832_0505_p3.png"),
    ("1829_british_packet/BNA_S001219212_18290801N0154.pdf", 1, "bp1829_0801_p1.png"),
    ("1852_progreso_aj/BNA_S001186807_18520628N067.pdf", 2, "prog1852_0628_p2.png"),
    ("1852_progreso_aj/BNA_S001186807_18520630N068.pdf", 2, "prog1852_0630_p2.png"),
    ("1852_prensa_nacional/BNA_S000005416_18520628N27.pdf", 2, "pn1852_0628_p2.png"),
    ("1852_prensa_nacional/BNA_S000005416_18520629N28.pdf", 2, "pn1852_0629_p2.png"),
    ("1852_federal/BNA_S001422114_18520628N14.pdf", 2, "fed1852_0628_p2.png"),
]
for rel, p, name in targets:
    out = render(rel, p, name, dpi=180)
    if out:
        txt = pytesseract.image_to_string(Image.open(out), lang="eng")
        kws = [w for w in ["elecc", "escrut", "voto", "sufrag", "parroq", "secc", "mesa", "campa"] if w in txt.lower()]
        print(f"  OCR keywords in {name}: {kws}")

# 2. Quick check of El Nacional 1835 Apr 1-6 (0001..0005) p.2-3 for plebiscite numbers
nac35_dir = os.path.join(RAW, "bnmm", "1835_nacional35_am")
for fn in sorted(os.listdir(nac35_dir)):
    if fn.startswith("BNA_S001186488_1835040"):
        doc = fitz.open(os.path.join(nac35_dir, fn))
        for p in range(len(doc)):
            pix = doc[p].get_pixmap(dpi=120)
            img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
            txt = pytesseract.image_to_string(img, lang="eng").lower()
            if any(w in txt for w in ["9316", "9,316", "9.316", "plebiscit", "sufrag", "parroq", "escrut"]):
                print(f"NAC35 HIT: {fn} p.{p+1}")
                if "9316" in txt or "9,316" in txt or "9.316" in txt or "parroq" in txt or "escrut" in txt:
                    render(f"1835_nacional35_am/{fn}", p+1, f"nac1835_{fn[-13:-4]}_p{p+1}.png", dpi=180)
