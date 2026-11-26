import os, sys
sys.path.insert(0, r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852")
import tools

raw = r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852\bnmm"

targets = [
    ("1835_gm_mm/BNA_S001196977_18350407N3550A.pdf", [1, 2], "gm1835_0407A"),
    ("1835_gm_mm/BNA_S001196977_18350330N3543.pdf", [2], "gm1835_0330"),
    ("1835_gm_mm/BNA_S001196977_18350331N3544.pdf", [2], "gm1835_0331"),
    ("1835_gm_mm/BNA_S001196977_18350401N3545.pdf", [2], "gm1835_0401"),
    ("1852_progreso_aj/BNA_S001186807_18520414N009.pdf", [2], "prog1852_0414"),
    ("1852_progreso_aj/BNA_S001186807_18520415N010.pdf", [2], "prog1852_0415"),
    ("1852_progreso_aj/BNA_S001186807_18520512N032.pdf", [3], "prog1852_0512"),
    ("1852_nueva_epoca/BNA_S001359017_18520605N78.pdf", [1], "ne1852_0605"),
    ("1852_nueva_epoca/BNA_S001359017_18520622N91.pdf", [2], "ne1852_0622"),
    ("1829_lucero/BNA_S001186263_18290917N0009.pdf", [2], "luc1829_0917n"),
    ("1829_lucero/BNA_S001186263_18290919N0011.pdf", [1], "luc1829_0919"),
]
for rel, pgs, pref in targets:
    p = os.path.join(raw, rel)
    if os.path.exists(p):
        for pg in pgs:
            out = tools.render_page(p, pg, pref, dpi=180)
            print("Rendered:", out)
    else:
        print("MISSING:", p)
