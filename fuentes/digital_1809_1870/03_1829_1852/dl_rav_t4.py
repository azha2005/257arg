import os, re, ssl, urllib.request, io, pymupdf, pytesseract
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
raw = r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852"

# 1. Download Ravignani T.IV PDF
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
hdr = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}
rav_dir = os.path.join(raw, "ravignani")
os.makedirs(rav_dir, exist_ok=True)
rav_pdf = os.path.join(rav_dir, "asambleas-constituyentes-argentinas_t04_1937.1.pdf")
if not os.path.exists(rav_pdf):
    u = "http://www.bibliotecadigital.gob.ar/files/original/13/1144/asambleas-constituyentes-argentinas_t04_1937.1.pdf"
    print("Downloading Ravignani T.IV...", flush=True)
    req = urllib.request.Request(u, headers=hdr)
    with urllib.request.urlopen(req, timeout=180, context=ctx) as r, open(rav_pdf, "wb") as f:
        while True:
            chunk = r.read(1024 * 256)
            if not chunk:
                break
            f.write(chunk)
    print("Downloaded Ravignani T.IV:", os.path.getsize(rav_pdf), "bytes", flush=True)

# Check Ravignani T.IV page count and text layer
doc_r = pymupdf.open(rav_pdf)
print("Ravignani T.IV pages:", len(doc_r))
txt_len = sum(len((doc_r[i].get_text("text") or "").strip()) for i in [10, 50, 100, 150])
print("Ravignani T.IV sample text len:", txt_len)
doc_r.close()
