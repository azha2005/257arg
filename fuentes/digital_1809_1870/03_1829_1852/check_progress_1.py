import json, os, re, sys, io
sys.path.insert(0, r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852")
import tools, pymupdf, pytesseract
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
raw = r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852"

# 1. Nueva Epoca 1852-06-21 p.1
tools.render_page(os.path.join(raw, "bnmm", "1852_nueva_epoca", "BNA_S001359017_18520621N90.pdf"), 1, "ne1852_0621", dpi=200)

# 2. Ravignani T.IV pp. 68-115 check for any election/vote counts
rav_pdf = os.path.join(raw, "ravignani", "asambleas-constituyentes-argentinas_t04_1937.1.pdf")
doc = pymupdf.open(rav_pdf)
print("=== RAVIGNANI T.IV pp. 68-115 ===")
for p in range(68, 116):
    t = doc[p-1].get_text("text") or ""
    if re.search(r"elecci|voto|sufrag|poderes|diputado|ley", t, re.I):
        nums = re.findall(r"\b\d{2,4}\b", t)
        print(f"p.{p} (nums={len(nums)}):", re.sub(r"\s+", " ", t)[:200])
doc.close()

# 3. Check ocr_index.json for all hits (even kw>=1) in 1829_british_packet, corrientes_ro, 1852_*
idx = json.load(open(os.path.join(raw, "ocr_index.json"), encoding="utf-8"))
print("\n=== OCR INDEX SUMMARY BY FOLDER ===")
by_f = {}
for k, v in idx.items():
    f = k.split("/")[1]
    by_f.setdefault(f, []).append((k, v))
for f in sorted(by_f):
    items = by_f[f]
    err_n = sum(1 for _, v in items if "error" in v)
    hit_items = [(k, v["hits"]) for k, v in items if v.get("hits")]
    print(f"{f}: {len(items)} pdfs ({err_n} err), {len(hit_items)} with hits")
    for k, hs in hit_items:
        for h in hs:
            if h["strong_count"] > 0 or h["kw_count"] >= 2:
                print(f"   {os.path.basename(k)} p.{h['page']}: kw={h['kw_count']} st={h['strong_count']} num={h['num_count']} {h['kws']} | {h.get('snippet','')[:100]}")
