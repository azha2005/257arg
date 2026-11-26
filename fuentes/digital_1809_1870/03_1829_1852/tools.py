import concurrent.futures
import json
import os
import re
import ssl
import sys
import time
import urllib.request
import pymupdf

sys.path.insert(0, r"e:\dataeleccproyecto\transcripciones\1809_1870_relevamiento")
import catalogo_fuentes as cf

BASE_FUENTES = r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852"
RENDERS_DIR = os.path.join(BASE_FUENTES, "renders")

CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

KW_RE = re.compile(
    r"elecci[oó]n|elecciones|escrutinio|sufragio|votos?|votantes|parroquia|partido|secci[oó]n|departamento|mesas?|plebiscito|comicio|representante|elector|aproba[rn]",
    re.IGNORECASE,
)

STRONG_KW_RE = re.compile(
    r"escrutinio|sufragios|total\s+de\s+votos|parroquia|partido.*votos|mesa\s+electoral|plebiscito|votos\s+emitidos|lista\s+de",
    re.IGNORECASE,
)


def download_file(url, dest_path, expect_pdf=True, retries=3, timeout=45):
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    if os.path.exists(dest_path) and os.path.getsize(dest_path) > 500:
        if not expect_pdf:
            return True, "cached"
        with open(dest_path, "rb") as f:
            if f.read(4) == b"%PDF":
                return True, "cached"
    last_err = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
                data = r.read()
            if expect_pdf and not data[:4] == b"%PDF":
                last_err = f"Not PDF (starts with {data[:80]!r})"
                time.sleep(1.5 * (attempt + 1))
                continue
            with open(dest_path, "wb") as f:
                f.write(data)
            return True, f"downloaded ({len(data)} bytes)"
        except Exception as e:
            last_err = str(e)
            time.sleep(1.5 * (attempt + 1))
    return False, last_err


def filter_bnmm_urls(urls, start_yyyymmdd=None, end_yyyymmdd=None):
    out = []
    for u in urls:
        m = re.search(r"_(\d{8})N", u)
        if not m:
            continue
        d = m.group(1)
        if start_yyyymmdd and d < start_yyyymmdd:
            continue
        if end_yyyymmdd and d > end_yyyymmdd:
            continue
        out.append((d, u))
    return out


def fetch_bnmm_window(col_id, slug, year, start_d, end_d, subdir, max_workers=5):
    info = cf.parse_bnmm_collection(col_id, slug, {year})
    urls = info["years"].get(str(year), [])
    if not isinstance(urls, list):
        return [], f"Error listing {col_id} {year}: {urls}"
    filtered = filter_bnmm_urls(urls, start_d, end_d)
    target_dir = os.path.join(BASE_FUENTES, "bnmm", subdir)
    os.makedirs(target_dir, exist_ok=True)
    results = []

    def _job(item):
        d, u = item
        fname = u.split("url=")[1].split("&")[0].split("/")[-1]
        dest = os.path.join(target_dir, fname)
        ok, msg = download_file(u, dest, expect_pdf=True)
        return (d, fname, dest, ok, msg, u)

    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as ex:
        for res in ex.map(_job, filtered):
            results.append(res)
    return results, None


def scan_pdf_keywords(pdf_path):
    hits = []
    try:
        doc = pymupdf.open(pdf_path)
        for i, page in enumerate(doc):
            txt = page.get_text("text") or ""
            matches = KW_RE.findall(txt)
            if matches:
                strong = STRONG_KW_RE.findall(txt)
                # also check digit density near electoral words
                nums = len(re.findall(r"\b\d{2,4}\b", txt))
                hits.append(
                    {
                        "page": i + 1,
                        "kw_count": len(matches),
                        "strong_count": len(strong),
                        "num_count": nums,
                        "kws": sorted(set(m.lower() for m in matches))[:8],
                        "strong": sorted(set(m.lower() for m in strong))[:5],
                    }
                )
        doc.close()
    except Exception as e:
        return [{"error": str(e)}]
    return hits


def render_page(pdf_path, page_num_1idx, out_prefix, dpi=200, crops=None):
    os.makedirs(RENDERS_DIR, exist_ok=True)
    doc = pymupdf.open(pdf_path)
    page = doc[page_num_1idx - 1]
    zoom = dpi / 72.0
    mat = pymupdf.Matrix(zoom, zoom)
    saved = []
    if not crops:
        pix = page.get_pixmap(matrix=mat, alpha=False)
        out_p = os.path.join(RENDERS_DIR, f"{out_prefix}_p{page_num_1idx}.png")
        pix.save(out_p)
        saved.append(out_p)
    else:
        rect = page.rect
        w, h = rect.width, rect.height
        for label, (x0f, y0f, x1f, y1f) in crops.items():
            clip = pymupdf.Rect(w * x0f, h * y0f, w * x1f, h * y1f)
            pix = page.get_pixmap(matrix=mat, clip=clip, alpha=False)
            out_p = os.path.join(RENDERS_DIR, f"{out_prefix}_p{page_num_1idx}_{label}.png")
            pix.save(out_p)
            saved.append(out_p)
    doc.close()
    return saved
