import json, os, sys
sys.path.insert(0, r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852")
import tools

raw = r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852"

# 1. Render Corrientes RO hits
cor = os.path.join(raw, "bnmm", "corrientes_ro")
for fn, pgs, pref in [
    ("BNA_S001211097_18360101N12.pdf", [22, 23, 24], "cor1836"),
    ("BNA_S001211097_18370101N13.pdf", [17, 18, 34, 35], "cor1837"),
    ("BNA_S001211097_18380101N14.pdf", [26, 27], "cor1838"),
]:
    for pg in pgs:
        tools.render_page(os.path.join(cor, fn), pg, pref, dpi=72) # native 1337x2021!

# 2. Check 1852_progreso_aj errors in ocr_index.json
idx = json.load(open(os.path.join(raw, "ocr_index.json"), encoding="utf-8"))
for k, v in sorted(idx.items()):
    if "1852_progreso_aj" in k and "error" in v:
        print("ERR:", k, v["error"][:120])
