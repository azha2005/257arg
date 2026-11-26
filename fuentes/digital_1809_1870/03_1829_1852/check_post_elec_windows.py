import concurrent.futures, io, os, re, sys
sys.path.insert(0, r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852")
import tools, pymupdf, pytesseract
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
BASE = r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852"

# 1. Crop 1842-11-30 city escrutinio at 240 DPI
tools.render_page(
    os.path.join(BASE, "bnmm", "1842_gm_nov", "BNA_S001196977_18421130N5759.pdf"),
    2, "gm1842_1130_crop", dpi=240, crops={"col1_bot": (0.04, 0.45, 0.40, 0.76)}
)

# 2. Check specific key post-election dates in Lucero 1830-33, Nacional 1835-36, GM 1835/44/50 nov
PAT = re.compile(r"escrutinio|elecci[oó]n|elecciones|sufragio|votantes|votos|parroquia|secci[oó]n|campa[nñ]a|representantes", re.I)

targets = []
bnmm = os.path.join(BASE, "bnmm")
check_windows = [
    ("1830_lucero_mm", "18300425", "18300520"),
    ("1830_lucero_nov", "18301120", "18301130"),
    ("1831_lucero_mm", "18310424", "18310515"),
    ("1831_lucero_nov", "18311120", "18311130"),
    ("1832_lucero_mm", "18320422", "18320515"),
    ("1832_lucero_nov", "18321120", "18321130"),
    ("1833_lucero_mm", "18330428", "18330525"),
    ("1835_gm_nov", "18351120", "18351130"),
    ("1835_nacional35_nov", "18351120", "18351130"),
    ("1836_nacional35_mm", "18360420", "18360515"),
    ("1844_gm_nov", "18441122", "18441130"),
    ("1850_gm_nov", "18501122", "18501130"),
]
for sub, d0, d1 in check_windows:
    sd = os.path.join(bnmm, sub)
    if not os.path.exists(sd): continue
    for fn in sorted(os.listdir(sd)):
        m = re.search(r"_(\d{8})N", fn)
        if m and d0 <= m.group(1) <= d1:
            targets.append((sub, fn, os.path.join(sd, fn)))

print(f"Checking {len(targets)} targeted post-election issues...", flush=True)

def _check(item):
    sub, fn, p = item
    d = pymupdf.open(p)
    hits = []
    for i, pg in enumerate(d):
        w = pg.rect.width
        scale = min(2200.0/w, 150/72.0)
        pix = pg.get_pixmap(matrix=pymupdf.Matrix(scale, scale), colorspace=pymupdf.csGRAY, alpha=False)
        txt = pytesseract.image_to_string(Image.open(io.BytesIO(pix.tobytes("png"))), lang="eng", config="--psm 3")
        m = PAT.findall(txt)
        nums = len(re.findall(r"\b\d{2,4}\b", txt))
        if len(m) >= 3 or any(x.lower() in ("escrutinio", "votantes") for x in m):
            hits.append((i+1, len(m), nums, sorted(set(x.lower() for x in m))[:8], re.sub(r"\s+", " ", txt)[:150]))
    d.close()
    return sub, fn, hits

with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
    for sub, fn, hits in ex.map(_check, targets):
        for h in hits:
            if h[1] >= 4 or "escrutinio" in h[3] or "votantes" in h[3]:
                print(f"  [HIT] {sub}/{fn} p.{h[0]}: kw={h[1]} num={h[2]} {h[3]} | {h[4]}", flush=True)
print("Done.", flush=True)
