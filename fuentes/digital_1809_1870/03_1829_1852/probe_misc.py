import os
import re
import ssl
import urllib.request
import pymupdf

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
hdr = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

def fetch(u):
    req = urllib.request.Request(u, headers=hdr)
    with urllib.request.urlopen(req, timeout=25, context=ctx) as r:
        return r.read().decode("utf-8", "ignore")

# 1. Ravignani asa4
print("=== RAVIGNANI ASA4 ===")
idx = fetch("https://ravignanidigital.com.ar/asambleas/asa4/asa4_indice.htm")
links = re.findall(r'href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', idx, re.S | re.I)
print("Total links:", len(links))
for h, t in links:
    clean = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).strip()
    if clean and any(k in clean.lower() for k in ["convenci", "santa fe", "diputad", "elecci", "poder", "acta", "sesi", "nómina", "nomina", "comisi", "represent", "credencial"]):
        print(f"  {h} -> {clean[:120]}")

# Check a sample asa4 html to see t_cambio.js pattern
if links:
    sample_h = links[min(5, len(links)-1)][0].split("#")[0]
    if not sample_h.startswith("http"):
        sample_u = "https://ravignanidigital.com.ar/asambleas/asa4/" + sample_h
    else:
        sample_u = sample_h
    sh = fetch(sample_u)
    print("Sample page:", sample_u)
    print("Scripts:", re.findall(r"<script[^>]*src=[\"']([^\"']+)[\"']", sh, re.I))
    # fetch t_cambio.js if present
    for sc in re.findall(r"<script[^>]*src=[\"']([^\"']+)[\"']", sh, re.I):
        if "cambio" in sc.lower() or "tc" in sc.lower():
            base = sample_u.rsplit("/", 1)[0] + "/"
            js_u = urllib.parse.urljoin(base, sc)
            print("JS URL:", js_u)
            js = fetch(js_u)
            print("JS snippet:", js[:500])

# 2. Check santilli_2008_quilmes.pdf
print("\n=== SANTILLI 2008 ===")
p_san = r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852\academicos\santilli_2008_quilmes.pdf"
doc = pymupdf.open(p_san)
print("Pages:", len(doc))
for i, pg in enumerate(doc):
    print(f"p.{i+1} len={len(pg.get_text('text') or '')}:", repr((pg.get_text("text") or "")[:150]))
doc.close()

# 3. Check Corrientes RO pages
print("\n=== CORRIENTES RO ===")
cor_dir = r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852\bnmm\corrientes_ro"
for fn in sorted(os.listdir(cor_dir)):
    d = pymupdf.open(os.path.join(cor_dir, fn))
    print(f"{fn}: {len(d)} pages")
    d.close()
