import concurrent.futures
import json
import os
import re
import sys
import time
import pymupdf
import pytesseract
from PIL import Image
import io

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

BASE = r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852"
OUT_INDEX = os.path.join(BASE, "ocr_index.json")

KW_PAT = re.compile(
    r"escrutinio|elecci[oó]n|elecciones|sufragio|votantes|votos|parroquia|secci[oó]n|partido|plebiscito|junta\s+de\s+representantes|mesa\s+electoral|diputados|comicio|registro\s+c[ií]vico|padr[oó]n|lista\s+de",
    re.I,
)
STRONG_PAT = re.compile(
    r"escrutinio|sufragio|plebiscito|mesa\s+electoral|votos\s+emitidos|total\s+de\s+votos|lista\s+de\s+representantes|diputados\s+electos|parroquia.*voto|secci[oó]n.*campa[nñ]a|votantes",
    re.I,
)

def ocr_pdf(pdf_path, dpi=110):
    doc = pymupdf.open(pdf_path)
    n_pages = len(doc)
    zoom = dpi / 72.0
    mat = pymupdf.Matrix(zoom, zoom)
    pages_res = []
    for i in range(n_pages):
        pg = doc[i]
        # Skip if already has text
        txt = (pg.get_text("text") or "").strip()
        if len(txt) < 50:
            pix = pg.get_pixmap(matrix=mat, colorspace=pymupdf.csGRAY, alpha=False)
            img = Image.open(io.BytesIO(pix.tobytes("png")))
            txt = pytesseract.image_to_string(img, lang="eng", config="--psm 3")
        kws = KW_PAT.findall(txt)
        strong = STRONG_PAT.findall(txt)
        nums = len(re.findall(r"\b\d{2,4}\b", txt))
        if kws or strong:
            pages_res.append({
                "page": i + 1,
                "kw_count": len(kws),
                "strong_count": len(strong),
                "num_count": nums,
                "kws": sorted(set(k.lower() for k in kws))[:10],
                "strong": sorted(set(s.lower() for s in strong))[:8],
                "snippet": re.sub(r"\s+", " ", txt)[:240] if (strong or len(kws) >= 3) else "",
            })
    doc.close()
    return n_pages, pages_res

def main():
    subdirs = sys.argv[1:] if len(sys.argv) > 1 else []
    if os.path.exists(OUT_INDEX):
        with open(OUT_INDEX, encoding="utf-8") as f:
            idx = json.load(f)
    else:
        idx = {}

    jobs = []
    bnmm_dir = os.path.join(BASE, "bnmm")
    for sub in sorted(os.listdir(bnmm_dir)):
        if subdirs and sub not in subdirs:
            continue
        sd = os.path.join(bnmm_dir, sub)
        if not os.path.isdir(sd):
            continue
        for fn in sorted(os.listdir(sd)):
            if fn.endswith(".pdf"):
                key = f"bnmm/{sub}/{fn}"
                if key not in idx or "error" in idx[key]:
                    jobs.append((key, os.path.join(sd, fn)))

    print(f"Scanning {len(jobs)} PDFs across {subdirs or 'ALL'}...", flush=True)
    t0 = time.time()

    def _run(item):
        key, p = item
        try:
            npages, hits = ocr_pdf(p, dpi=110)
            return key, {"pages": npages, "hits": hits}
        except Exception as e:
            return key, {"error": str(e)}

    done = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for key, res in ex.map(_run, jobs):
            idx[key] = res
            done += 1
            hits = res.get("hits", [])
            strong = [h for h in hits if h.get("strong_count", 0) > 0 or (h.get("kw_count", 0) >= 3 and h.get("num_count", 0) >= 5)]
            if strong:
                print(f"  [HIT] {key}: {[(h['page'], h['kw_count'], h['strong_count'], h['num_count'], h['strong']) for h in strong]}", flush=True)
            if done % 40 == 0:
                with open(OUT_INDEX, "w", encoding="utf-8") as f:
                    json.dump(idx, f, ensure_ascii=False, indent=1)
                print(f"  ... {done}/{len(jobs)} ({time.time()-t0:.1f}s)", flush=True)

    with open(OUT_INDEX, "w", encoding="utf-8") as f:
        json.dump(idx, f, ensure_ascii=False, indent=1)
    print(f"Done {done} PDFs in {time.time()-t0:.1f}s", flush=True)

if __name__ == "__main__":
    main()
