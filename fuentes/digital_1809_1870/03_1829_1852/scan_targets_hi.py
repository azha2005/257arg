import concurrent.futures, io, json, os, re, sys, time
import pymupdf, pytesseract
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
BASE = r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852"

PAT = re.compile(
    r"escrutinio|elecci[oó]n|elecciones|sufragio|votantes|votos|parroquia|secci[oó]n|campa[nñ]a|plebiscito|mesa\s+electoral|catedral|monserrat|socorro|piedad|san\s+nicol[aá]s|concepci[oó]n|san\s+telmo|quilmes|luj[aá]n|chascom[uú]s|mor[oó]n|areco|arrecifes|9316|9320|9\.316|9\.320",
    re.I,
)

def scan_pdf(pdf_path, target_dpi=160):
    doc = pymupdf.open(pdf_path)
    out = []
    for i, pg in enumerate(doc):
        # keep rendered pixel width reasonable (~2200-2800 px max)
        w = pg.rect.width
        scale = target_dpi / 72.0
        if w * scale > 2800:
            scale = 2800.0 / w
        elif w * scale < 1500:
            scale = 1800.0 / w
        mat = pymupdf.Matrix(scale, scale)
        pix = pg.get_pixmap(matrix=mat, colorspace=pymupdf.csGRAY, alpha=False)
        img = Image.open(io.BytesIO(pix.tobytes("png")))
        txt = pytesseract.image_to_string(img, lang="eng", config="--psm 3")
        m = PAT.findall(txt)
        nums = re.findall(r"\b\d{2,4}\b", txt)
        if len(m) >= 2 or any(x.lower() in ("escrutinio", "plebiscito", "sufragio", "9316", "9320", "votantes") for x in m):
            out.append({
                "page": i + 1,
                "n_kw": len(m),
                "n_num": len(nums),
                "kws": sorted(set(x.lower() for x in m))[:12],
                "snip": re.sub(r"\s+", " ", txt)[:220],
            })
    doc.close()
    return out

def main():
    jobs = []
    bnmm = os.path.join(BASE, "bnmm")
    windows = [
        ("1829_gaceta_mercantil", "18290729", "18290930"),
        ("1835_gm_mm", "18350326", "18350420"),
        ("1835_nacional35_am", "18350401", "18350420"),
        ("1852_progreso_aj", "18520411", "18520520"),
        ("1852_nueva_epoca", "18520411", "18520520"),
        ("1852_prensa_nacional", "18520411", "18520531"),
        ("1852_nacional52_mj", "18520501", "18520525"),
    ]
    for sub, d0, d1 in windows:
        sd = os.path.join(bnmm, sub)
        if not os.path.exists(sd):
            continue
        for fn in sorted(os.listdir(sd)):
            m = re.search(r"_(\d{8})N", fn)
            if m and d0 <= m.group(1) <= d1:
                jobs.append((sub, fn, os.path.join(sd, fn)))
    print(f"Targeted high-res scan: {len(jobs)} PDFs", flush=True)
    res_all = {}
    t0 = time.time()
    def _j(item):
        sub, fn, p = item
        try:
            return f"{sub}/{fn}", scan_pdf(p)
        except Exception as e:
            return f"{sub}/{fn}", [{"error": str(e)}]

    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for k, hits in ex.map(_j, jobs):
            if hits:
                res_all[k] = hits
                for h in hits:
                    if "error" in h or h["n_kw"] >= 3 or "escrutinio" in h["kws"] or "plebiscito" in h["kws"] or "votantes" in h["kws"]:
                        print(f"  [HIT] {k} p.{h.get('page')}: kw={h.get('n_kw')} num={h.get('n_num')} {h.get('kws')} | {h.get('snip','')[:120]}", flush=True)
    out_p = os.path.join(BASE, "targeted_hits.json")
    with open(out_p, "w", encoding="utf-8") as f:
        json.dump(res_all, f, ensure_ascii=False, indent=1)
    print(f"Done in {time.time()-t0:.1f}s -> {out_p}", flush=True)

if __name__ == "__main__":
    main()
