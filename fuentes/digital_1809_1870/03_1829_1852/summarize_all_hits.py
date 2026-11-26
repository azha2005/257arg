import json, os

BASE = r"e:\dataeleccproyecto\fuentes\digital_1809_1870\03_1829_1852"
d = json.load(open(os.path.join(BASE, "rosismo_hits.json"), encoding="utf-8"))
print("Total PDFs in rosismo_hits:", len(d))
for k, hs in sorted(d.items()):
    for h in hs:
        if "error" in h:
            continue
        kws = set(h.get("kws", []))
        if h["n_kw"] >= 4 or any(w in kws for w in ["escrutinio", "votantes", "representantes electos", "diputados electos", "mesa electoral"]):
            print(f"{k} p.{h['page']}: kw={h['n_kw']} num={h['n_num']} {h['kws']} | {h['snip'][:130]}")
