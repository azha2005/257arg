import json, os, re, ssl, urllib.request, urllib.parse

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
hdr = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}

# 1. Try bibliotecadigital.gob.ar with /index.php/
for u in [
    "http://www.bibliotecadigital.gob.ar/index.php/items/show/1144",
    "https://www.bibliotecadigital.gob.ar/items/show/1144",
    "https://www.bibliotecadigital.gob.ar/index.php/items/show/1144",
]:
    try:
        html = urllib.request.urlopen(urllib.request.Request(u, headers=hdr), timeout=20, context=ctx).read().decode("utf-8", "ignore")
        pdfs = re.findall(r'href=["\']([^"\']*\.pdf)["\']', html, re.I)
        print("OK", u, "PDFs:", pdfs)
    except Exception as e:
        print("FAIL", u, e)

# 2. Search Internet Archive for Ravignani Asambleas Constituyentes Tomo 4
q = 'title:("asambleas constituyentes") OR creator:(ravignani)'
ia_u = f"https://archive.org/advancedsearch.php?q={urllib.parse.quote(q)}&fl[]=identifier&fl[]=title&fl[]=year&rows=25&output=json"
try:
    res = json.loads(urllib.request.urlopen(urllib.request.Request(ia_u, headers=hdr), timeout=20, context=ctx).read().decode())
    print("IA Ravignani:", json.dumps(res.get("response", {}).get("docs", []), ensure_ascii=False, indent=2))
except Exception as e:
    print("IA ERR:", e)

# 3. Check ocr_index.json progress so far
p_idx = r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852\ocr_index.json"
if os.path.exists(p_idx):
    idx = json.load(open(p_idx, encoding="utf-8"))
    ok = [k for k, v in idx.items() if "error" not in v]
    print(f"\nOCR index so far: {len(ok)} ok / {len(idx)} total")
    for k in sorted(ok):
        hits = idx[k].get("hits", [])
        if any(h.get("strong_count", 0) > 0 or h.get("kw_count", 0) >= 3 for h in hits):
            print(" ", k, [(h["page"], h["kw_count"], h["strong_count"], h["num_count"], h.get("strong", []), h.get("snippet", "")[:100]) for h in hits if h.get("kw_count",0)>=2 or h.get("strong_count",0)>0])
