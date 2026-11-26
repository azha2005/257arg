import os, re, ssl, urllib.request, pymupdf

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
hdr = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}

u = "http://www.bibliotecadigital.gob.ar/items/show/1144"
html = urllib.request.urlopen(urllib.request.Request(u, headers=hdr), timeout=25, context=ctx).read().decode("utf-8", "ignore")
pdfs = re.findall(r'href=["\']([^"\']*\.pdf)["\']', html, re.I)
print("Ravignani T.IV PDFs:", pdfs)

raw = r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852"
os.makedirs(os.path.join(raw, "ravignani"), exist_ok=True)
for pu in pdfs:
    if not pu.startswith("http"):
        pu = "http://www.bibliotecadigital.gob.ar" + pu
    fname = pu.split("/")[-1]
    dest = os.path.join(raw, "ravignani", fname)
    print("Downloading", pu, "->", dest)
    data = urllib.request.urlopen(urllib.request.Request(pu, headers=hdr), timeout=120, context=ctx).read()
    print("  bytes:", len(data), data[:8])
    if data[:4] == b"%PDF":
        with open(dest, "wb") as f:
            f.write(data)
