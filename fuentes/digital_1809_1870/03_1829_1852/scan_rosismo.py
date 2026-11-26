import concurrent.futures, io, json, os, re, sys, time
import pymupdf, pytesseract
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
BASE = r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852"

# Clean electoral regex WITHOUT street-name false positives
PAT = re.compile(
    r"escrutinio|elecci[oó]n|elecciones|sufragio|votantes|votos|mesa\s+electoral|plebiscito|junta\s+de\s+representantes|comicio|registro\s+c[ií]vico|padr[oó]n\s+electoral|diputados\s+electos|representantes\s+electos",
    re.I,
)

def scan_pdf(pdf_path, target_dpi=145):
    doc = pymupdf.open(pdf_path)
    out = []
    for i, pg in enumerate(doc):
        w = pg.rect.width
        scale = target_dpi / 72.0
        if w * scale > 2600:
            scale = 2600.0 / w
        elif w * scale < 1300:
            scale = 1500.0 / w
        mat = pymupdf.Matrix(scale, scale)
        pix = pg.get_pixmap(matrix=mat, colorspace=pymupdf.csGRAY, alpha=False)
        img = Image.open(io.BytesIO(pix.tobytes("png")))
        txt = pytesseract.image_to_string(img, lang="eng", config="--psm 3")
        m = PAT.findall(txt)
        nums = re.findall(r"\b\d{2,4}\b", txt)
        if len(m) >= 2 or any(x.lower() in ("escrutinio", "plebiscito", "sufragio", "votantes", "mesa electoral") for x in m):
            out.append({
                "page": i + 1,
                "n_kw": len(m),
                "n_num": len(nums),
                "kws": sorted(set(x.lower() for x in m))[:10],
                "snip": re.sub(r"\s+", " ", txt)[:220],
            })
    doc.close()
    return out

def main():
    subdirs = sys.argv[1:]
    bnmm = os.path.join(BASE, "bnmm")
    out_p = os.path.join(BASE, "rosismo_hits.json")
    res_all = json.load(open(out_p, encoding="utf-8")) if os.path.exists(out_p) else {}
    jobs = []
    for sub in sorted(subdirs):
        sd = os.path.join(bnmm, sub)
        if not os.path.isdir(sd): continue
        for fn in sorted(os.listdir(sd)):
            if fn.endswith(".pdf"):
                k = f"{sub}/{fn}"
                if k not in res_all:
                    jobs.append((k, os.path.join(sd, fn)))
    print(f"Scanning {len(jobs)} PDFs across {subdirs}...", flush=True)
    t0 = time.time()
    def _j(item):
        k, p = item
        try:
            return k, scan_pdf(p)
        except Exception as e:
            return k, [{"error": str(e)}]

    done = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for k, hits in ex.map(_j, jobs):
            res_all[k] = hits
            done += 1
            for h in hits:
                if "error" not in h and (h["n_kw"] >= 2 or h["n_num"] >= 10):
                    print(f"  [HIT] {k} p.{h['page']}: kw={h['n_kw']} num={h['n_num']} {h['kws']} | {h['snip'][:110]}", flush=True)
            if done % 50 == 0:
                with open(out_p, "w", encoding="utf-8") as f:
                    json.dump(res_all, f, ensure_ascii=False, indent=1)
                print(f"  ... {done}/{len(jobs)} ({time.time()-t0:.1f}s)", flush=True)
    with open(out_p, "w", encoding="utf-8") as f:
        json.dump(res_all, f, ensure_ascii=False, indent=1)
    print(f"Done {done} in {time.time()-t0:.1f}s", flush=True)

if __name__ == "__main__":
    main()
