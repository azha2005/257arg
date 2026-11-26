import os, re, ssl, urllib.request, pymupdf

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
hdr = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}

# Try downloading Santilli thesis from Ravignani UBA
u = "https://ravignani.institutos.filo.uba.ar/publicacion/desde-abajo-y-desde-arriba-la-construcci%C3%B3n-de-un-nuevo-ordenamiento-social-entre-la"
try:
    html = urllib.request.urlopen(urllib.request.Request(u, headers=hdr), timeout=25, context=ctx).read().decode("utf-8", "ignore")
    pdfs = re.findall(r'href=["\']([^"\']*\.pdf[^"\']*)["\']', html, re.I)
    print("Santilli thesis PDFs:", pdfs)
    for pu in pdfs[:2]:
        if not pu.startswith("http"):
            pu = urllib.parse.urljoin(u, pu)
        data = urllib.request.urlopen(urllib.request.Request(pu, headers=hdr), timeout=60, context=ctx).read()
        print("  downloaded", pu, len(data), data[:8])
        if data[:4] == b"%PDF":
            dest = r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852\academicos\santilli_2008_tesis_quilmes.pdf"
            with open(dest, "wb") as f:
                f.write(data)
except Exception as e:
    print("Santilli thesis ERR:", e)
