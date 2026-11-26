import os, sys
sys.path.insert(0, r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852")
import tools, pymupdf

raw = r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852\bnmm"

# 1. Render last 3 pages (index) of each Corrientes RO PDF
cor = os.path.join(raw, "corrientes_ro")
for fn in sorted(os.listdir(cor)):
    p = os.path.join(cor, fn)
    d = pymupdf.open(p)
    n = len(d)
    d.close()
    yr = fn.split("_")[2][:4]
    for pg in range(max(1, n-2), n+1):
        tools.render_page(p, pg, f"cor{yr}_idx", dpi=72)

# 2. High-res crops of El Progreso 1852-04-14 p.2 (columns 3-4)
p_prog = os.path.join(raw, "1852_progreso_aj", "BNA_S001186807_18520414N009.pdf")
tools.render_page(p_prog, 2, "prog1852_0414_crop", dpi=240, crops={
    "col34_top": (0.48, 0.04, 0.98, 0.55),
    "col34_bot": (0.48, 0.48, 0.98, 0.96),
})
print("Rendered crops and Corrientes indexes.")
