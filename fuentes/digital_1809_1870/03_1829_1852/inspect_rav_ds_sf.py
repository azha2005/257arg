import json, os, re, sys
sys.path.insert(0, r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852")
import tools, pymupdf

raw = r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852"

# 1. Render Diario 1844 election pages
ds_pdf = os.path.join(raw, "ia", "diariodesesione06reprgoog.pdf")
for p in [8, 9, 73, 122, 123, 127]:
    tools.render_page(ds_pdf, p, "ds1844", dpi=200)

# 2. Scan Ravignani T.IV pp. 1-260 (1828-1829 Convencion Santa Fe)
rav_pdf = os.path.join(raw, "ravignani", "asambleas-constituyentes-argentinas_t04_1937.1.pdf")
doc = pymupdf.open(rav_pdf)
print("=== RAVIGNANI T.IV (pp. 1-260) ===")
for i in range(min(260, len(doc))):
    t = doc[i].get_text("text") or ""
    if re.search(r"elecci[oó]n|escrutin|sufrag|votos|votaci[oó]n|diploma|poderes|comisi[oó]n\s+de\s+poderes", t, re.I):
        nums = re.findall(r"\b\d{2,4}\b", t)
        if nums or re.search(r"poderes|elecci[oó]n|escrutin", t, re.I):
            snip = re.sub(r"\s+", " ", t)[:180]
            print(f"  pdf_p.{i+1} (nums={len(nums)}): {snip}")
doc.close()

# 3. Check Santa Fe RO for any vote numbers
sf_pdf = os.path.join(raw, "ia", "santa_fe_ro_1815_1847.pdf")
doc_sf = pymupdf.open(sf_pdf)
print("\n=== SANTA FE RO VOTE NUMBERS CHECK ===")
for i, pg in enumerate(doc_sf):
    t = pg.get_text("text") or ""
    if re.search(r"\d+\s+votos|\d+\s+sufrag|votos.*\d+|escrutinio.*\d+", t, re.I):
        print(f"  sf_p.{i+1}:", re.sub(r"\s+", " ", t)[:200])
doc_sf.close()

# 4. Check ocr_index.json so far
idx_p = os.path.join(raw, "ocr_index.json")
if os.path.exists(idx_p):
    idx = json.load(open(idx_p, encoding="utf-8"))
    ok = [k for k, v in idx.items() if "error" not in v]
    print(f"\n=== OCR INDEX ({len(ok)} ok / {len(idx)} total) ===")
    for k in sorted(ok):
        for h in idx[k].get("hits", []):
            if h.get("strong_count", 0) > 0 or (h.get("kw_count", 0) >= 3 and h.get("num_count", 0) >= 4):
                print(f"  {k} p.{h['page']}: kw={h['kw_count']} st={h['strong_count']} num={h['num_count']} {h['strong']} | {h.get('snippet','')[:90]}")
