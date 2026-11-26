import concurrent.futures, io, json, os, re, sys
import pymupdf, pytesseract
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
BASE = r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852"

# 1. British Packet 1829 English scan
bp_dir = os.path.join(BASE, "bnmm", "1829_british_packet")
BP_PAT = re.compile(r"election|elector|votes?|poll|return|representatives?|parish|country\s+districts?|campaign|escrutinio|sufrag", re.I)
print("=== BRITISH PACKET 1829 ===")
for fn in sorted(os.listdir(bp_dir)):
    if not fn.endswith(".pdf"): continue
    d = pymupdf.open(os.path.join(bp_dir, fn))
    for i, pg in enumerate(d):
        w = pg.rect.width
        scale = min(2200.0/w, 160/72.0)
        pix = pg.get_pixmap(matrix=pymupdf.Matrix(scale, scale), colorspace=pymupdf.csGRAY, alpha=False)
        txt = pytesseract.image_to_string(Image.open(io.BytesIO(pix.tobytes("png"))), lang="eng", config="--psm 3")
        m = BP_PAT.findall(txt)
        if m:
            nums = len(re.findall(r"\b\d{2,4}\b", txt))
            snip = re.sub(r"\s+", " ", txt)[:160]
            print(f"  {fn} p.{i+1} (kw={len(m)}, num={nums}): {sorted(set(x.lower() for x in m))[:8]} | {snip}")
    d.close()

# 2. Ravignani T.IV pp. 1-255 exact check for vote counts
rav_pdf = os.path.join(BASE, "ravignani", "asambleas-constituyentes-argentinas_t04_1937.1.pdf")
doc = pymupdf.open(rav_pdf)
print("\n=== RAVIGNANI T.IV 1828-29 VOTE COUNTS CHECK (pp.1-255) ===")
for p in range(1, 256):
    t = doc[p-1].get_text("text") or ""
    if re.search(r"\b\d+\s+votos|\b\d+\s+sufrag|unanimidad|pluralidad|elecci[oó]n\s+de\s+diputado", t, re.I):
        print(f"  p.{p}:", re.sub(r"\s+", " ", t)[:180])
doc.close()

# 3. Scan 1852 June + Nov windows
PAT52 = re.compile(r"escrutinio|elecci[oó]n|elecciones|sufragio|votantes|votos|mesa\s+electoral|junta\s+de\s+representantes|diputados\s+electos|representantes\s+electos", re.I)
print("\n=== 1852 JUN / NOV SCAN ===")
jobs = []
for sub in ["1852_progreso_aj", "1852_nacional52_mj", "1852_progreso_nov", "1852_nacional52_nov"]:
    sd = os.path.join(BASE, "bnmm", sub)
    for fn in sorted(os.listdir(sd)):
        if not fn.endswith(".pdf"): continue
        if sub in ("1852_progreso_aj", "1852_nacional52_mj"):
            m = re.search(r"_(\d{8})N", fn)
            if not m or m.group(1) < "18520520":
                continue
        jobs.append((sub, fn, os.path.join(sd, fn)))

def _scan52(item):
    sub, fn, p = item
    d = pymupdf.open(p)
    hits = []
    for i, pg in enumerate(d):
        w = pg.rect.width
        scale = min(2400.0/w, 150/72.0)
        pix = pg.get_pixmap(matrix=pymupdf.Matrix(scale, scale), colorspace=pymupdf.csGRAY, alpha=False)
        txt = pytesseract.image_to_string(Image.open(io.BytesIO(pix.tobytes("png"))), lang="eng", config="--psm 3")
        m = PAT52.findall(txt)
        if len(m) >= 2 or any(x.lower() in ("escrutinio", "sufragio", "votantes", "mesa electoral") for x in m):
            nums = len(re.findall(r"\b\d{2,4}\b", txt))
            snip2 = re.sub(r"\s+", " ", txt)[:160]
            hits.append((i+1, len(m), nums, sorted(set(x.lower() for x in m)), snip2))
    d.close()
    return sub, fn, hits

with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
    for sub, fn, hits in ex.map(_scan52, jobs):
        if hits:
            print(f"  {sub}/{fn}: {hits}", flush=True)
