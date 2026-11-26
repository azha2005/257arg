import json, os, re, ssl, urllib.request, pymupdf

with open(r"e:\dataeleccproyecto\transcripciones\1809_1870_relevamiento\catalogo_fuentes.json", encoding="utf-8") as f:
    cat = json.load(f)
rav = cat.get("ravignani", {})
print("Ravignani keys:", list(rav.keys()))
for k in rav:
    if k == "asa4" or k == "asa1":
        print(k, ":", json.dumps(rav[k], ensure_ascii=False)[:1500])

# Test ravignani with different headers / http / jpg direct
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
hdrs = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "es-AR,es;q=0.9,en;q=0.8",
    "Referer": "https://ravignanidigital.com.ar/",
}
for u in [
    "https://ravignanidigital.com.ar/asambleas/asa4/asa4_indice.htm",
    "http://ravignanidigital.com.ar/asambleas/asa4/asa4_indice.htm",
    "https://ravignanidigital.com.ar/asambleas/asa4/asa4000000.html",
    "https://ravignanidigital.com.ar/asambleas/asa4/tc000000_files/t_cambio.js",
]:
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers=hdrs), timeout=15, context=ctx)
        d = r.read()
        print("OK", r.status, u, len(d), d[:120])
    except Exception as e:
        print("FAIL", u, e)

# Scan new academic PDFs
raw = r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852"
for fn in ["lanteri_2008_prohistoria.pdf", "santilli_2008_prohistoria.pdf"]:
    doc = pymupdf.open(os.path.join(raw, "academicos", fn))
    print(f"\n=== {fn} ({len(doc)} pp) ===")
    for i, pg in enumerate(doc):
        t = pg.get_text("text") or ""
        if re.search(r"cuadro|tabla|voto|votant|elecci|182\d|183\d|184\d", t, re.I):
            lines = [l.strip() for l in t.splitlines() if re.search(r"cuadro|tabla|voto|votant|azul|tapalqu|quilmes|total", l, re.I)]
            if lines:
                print(f"  p.{i+1}:", " | ".join(lines[:4])[:160])
    doc.close()
