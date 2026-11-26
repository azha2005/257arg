import os, re, sys
sys.path.insert(0, r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852")
import tools, pymupdf

raw = r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852"

# Render Lanteri 2008 pp. 6-9
for p in [6, 7, 8, 9]:
    tools.render_page(os.path.join(raw, "academicos", "lanteri_2008_prohistoria.pdf"), p, "lanteri2008", dpi=200)

# Render Santilli 2008 pp. 10-16
for p in [10, 11, 12, 13, 14, 16]:
    tools.render_page(os.path.join(raw, "academicos", "santilli_2008_prohistoria.pdf"), p, "santilli2008", dpi=200)

# Render Garavaglia 2005 pp. 6, 7, 17, 22 (we already have 11,12,13,16,18)
for p in [6, 7, 17, 22]:
    tools.render_page(os.path.join(raw, "academicos", "garavaglia_2005_areco_scielo2.pdf"), p, "garav2005", dpi=200)

# Check Santa Fe RO text on pages with election keywords
doc_sf = pymupdf.open(os.path.join(raw, "ia", "santa_fe_ro_1815_1847.pdf"))
print("=== SANTA FE RO DETAIL ===")
for p in [62, 73, 77, 78, 94, 113, 114, 116, 151, 167, 168, 176, 178, 180, 192, 193, 209, 232, 260, 261]:
    t = doc_sf[p-1].get_text("text") or ""
    if re.search(r"voto|sufrag|pluralidad|unanimidad|elecci", t, re.I):
        print(f"--- SF p.{p} ---")
        print(t[:800])
doc_sf.close()
