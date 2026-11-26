import json
import os
import re
import ssl
import subprocess
import urllib.request
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
print("Tesseract langs:", pytesseract.get_languages(config=""))

with open(r"e:\dataeleccproyecto\transcripciones\1809_1870_relevamiento\catalogo_fuentes.json", encoding="utf-8") as f:
    cat = json.load(f)
print("Catalog ravignani:", json.dumps(cat.get("ravignani", {}), ensure_ascii=False)[:1200])

# Test curl to ravignani
res = subprocess.run(
    ["curl.exe", "-s", "-i", "-A", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36", "https://ravignanidigital.com.ar/asambleas/asa4/asa4_indice.htm"],
    capture_output=True, text=True, errors="ignore"
)
print("Curl ravignani status/head:", res.stdout[:400])

# Download Santilli 2008 & Lanteri 2008 from SciELO
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
hdr = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}
out_dir = r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852\academicos"

# Check Prohistoria v12 issue page on SciELO
for u in [
    "https://www.scielo.org.ar/scielo.php?script=sci_issuetoc&pid=1851-950420090001",
    "https://www.scielo.org.ar/scielo.php?script=sci_issuetoc&pid=1851-950420080002",
]:
    try:
        html = urllib.request.urlopen(urllib.request.Request(u, headers=hdr), timeout=20, context=ctx).read().decode("utf-8", "ignore")
        links = re.findall(r'href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', html, re.S | re.I)
        print("TOC:", u)
        for h, t in links:
            if "lanteri" in t.lower() or "santilli" in t.lower() or "prohist" in h.lower() or "sci_arttext" in h.lower():
                clean = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).strip()
                if clean:
                    print(" ", h, "->", clean[:100])
    except Exception as e:
        print("TOC ERR:", u, e)

for fn, u in [
    ("santilli_2008_prohistoria.pdf", "https://www.scielo.org.ar/pdf/prohist/v12/v12a02.pdf"),
    ("lanteri_2008_prohistoria.pdf", "https://www.scielo.org.ar/pdf/prohist/v12/v12a01.pdf"),
]:
    try:
        data = urllib.request.urlopen(urllib.request.Request(u, headers=hdr), timeout=25, context=ctx).read()
        print(fn, len(data), data[:8])
        if data[:4] == b"%PDF":
            with open(os.path.join(out_dir, fn), "wb") as f:
                f.write(data)
    except Exception as e:
        print(fn, "ERR:", e)
