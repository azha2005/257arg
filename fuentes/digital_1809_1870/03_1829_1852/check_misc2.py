import json
import os
import re
import ssl
import urllib.request
import pymupdf

# 1. Catalog ravignani
with open(r"e:\dataeleccproyecto\transcripciones\1809_1870_relevamiento\catalogo_fuentes.json", encoding="utf-8") as f:
    cat = json.load(f)
print("=== CATALOGO RAVIGNANI ASA4 ===")
asa4 = cat.get("ravignani", {}).get("asa4", {})
print("total_links:", asa4.get("total_links"), "error:", asa4.get("error"))
for h, t in asa4.get("entries_sample", []):
    print(f"  {h} -> {t}")

# 2. Check santilli_2008_quilmes.pdf
raw = r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852"
p_san = os.path.join(raw, "academicos", "santilli_2008_quilmes.pdf")
doc = pymupdf.open(p_san)
print("\n=== SANTILLI 2008 ===", len(doc))
for i, pg in enumerate(doc):
    t = pg.get_text("text") or ""
    print(f"p.{i+1} len={len(t)}:", repr(t[:200]))
doc.close()

# 3. SciELO pages
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
hdr = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}
for pid in ["S1851-95042009000100002", "S1851-95042009000100003"]:
    u = f"https://www.scielo.org.ar/scielo.php?script=sci_arttext&pid={pid}"
    try:
        html = urllib.request.urlopen(urllib.request.Request(u, headers=hdr), timeout=20, context=ctx).read().decode("utf-8", "ignore")
        title = re.search(r"<title>(.*?)</title>", html, re.S | re.I)
        pdfs = re.findall(r'href=["\']([^"\']*pdf[^"\']*)["\']', html, re.I)
        print(f"SciELO {pid}:", title.group(1).strip() if title else "no title", "PDFs:", pdfs[:6])
    except Exception as e:
        print(f"SciELO {pid} ERR:", e)

# 4. Diario de Sesiones 1844 djvu.txt exact pages (using formfeed \x0c)
djvu_1844 = open(os.path.join(raw, "ia", "diariodesesione06reprgoog_djvu.txt"), encoding="utf-8", errors="ignore").read()
pages_1844 = djvu_1844.split("\x0c")
print(f"\n=== 1844 DJVU PAGES: {len(pages_1844)} ===")
for i, pt in enumerate(pages_1844):
    if re.search(r"elecci[oó]n|escrutinio|sufrag|votos|parroquia|secci[oó]n\s+de\s+camp", pt, re.I):
        nums = len(re.findall(r"\b\d{2,4}\b", pt))
        print(f"  p.{i+1} (nums={nums}):", re.sub(r"\s+", " ", pt)[:200])
