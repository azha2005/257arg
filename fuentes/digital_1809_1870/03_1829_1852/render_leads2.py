import os, sys
sys.path.insert(0, r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852")
import tools

raw = r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852\bnmm"
jobs = [
    ("1852_progreso_aj/BNA_S001186807_18520426N019.pdf", 2, "prog_18520426"),
    ("1852_progreso_aj/BNA_S001186807_18520429N022.pdf", 3, "prog_18520429"),
    ("1852_progreso_aj/BNA_S001186807_18520514N034.pdf", 2, "prog_18520514"),
    ("1852_progreso_aj/BNA_S001186807_18520517N036.pdf", 3, "prog_18520517"),
    ("1852_progreso_aj/BNA_S001186807_18520519N038.pdf", 2, "prog_18520519"),
    ("1835_gm_mm/BNA_S001196977_18350326N3540.pdf", 2, "gm1835_0326"),
    ("1835_gm_mm/BNA_S001196977_18350420N3569.pdf", 3, "gm1835_0420"),
    ("1835_nacional35_am/BNA_S001186488_18350407N0006.pdf", 3, "nac1835_0407"),
    ("1829_gaceta_mercantil/BNA_S001196977_18290829N1695.pdf", 2, "gm1829_0829"),
    ("1829_gaceta_mercantil/BNA_S001196977_18290907N1702.pdf", 2, "gm1829_0907"),
]
for rel, pg, pref in jobs:
    tools.render_page(os.path.join(raw, rel), pg, pref, dpi=180)
print("Done rendering leads2.")
