"""Comprueba los parciales incorporados al atlas. Opción --geografia para el SHP."""
import csv
import json
from pathlib import Path
import sys

BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[2]


def leer(archivo):
    with (BASE / archivo).open(encoding="utf-8-sig", newline="") as f:
        datos = list(csv.DictReader(f))
    assert datos and all(None not in r and None not in r.values() for r in datos)
    return datos


def vector(r, campos=("UCR", "CON", "PDP")):
    return tuple(int(r[c]) for c in campos)


def resta(fin, inicio):
    return tuple(a-b for a,b in zip(fin, inicio, strict=True))


def suma(x,y):
    return tuple(a+b for a,b in zip(x, y, strict=True))


cortes = leer("cortes_adicionales.csv")
v = {r["id"]: vector(r) for r in cortes}
assert len(v) == len(cortes) == 14
previos = [vector(r, ("UCR","UP_popular","Demócratas")) for r in leer("parciales.csv")
           if r["provincia"] == "San Luis" and r["categoria"] == "electores"]
lp27, capital, lp31 = previos
assert v["SL20LV"][0] == v["SL20"][0] == 446
assert resta(suma(v["SL20"], v["SLrural"]), lp31) == (1,0,-1)
assert resta(suma(v["SL20LV"], v["SLrural"]), lp31) == (1,10,-1)
assert resta(capital,lp27) == (90,0,0)
assert v["SL63"] == v["SLcierre"]
assert resta(v["SL63"],v["SL59"]) == (50,85,153)
assert resta(v["SL59"],v["SLmer"]) == (250,250,281)
assert resta(v["SLrenca"],v["SL72"])[2] < 0
assert resta(v["SLtarde"],v["SLrencaCuadro"]) == (110,325,315)
assert resta(v["SLtarde"],v["SLrenca"]) == (110,325,515)
assert resta(v["SEmixto"],v["SE23"]) == (864,946,113)
filas = leer("filas_propuestas.csv")
original = leer("../laprensa_departamentos.csv")
assert list(filas[0]) == list(original[0])
def clave(r):
    return r["provincia"],r["departamento"]


propuestas = {clave(r): vector(r) for r in filas}
assert len(propuestas) == len(filas) == 3
assert [r for r in original if clave(r) in propuestas] == filas
assert propuestas == {
    ("San Luis","Coronel pringles"): resta(lp31,capital),
    ("San Luis","Gnral.Pedernera"): resta(v["SLcierre"],v["SLmer"]),
    ("Santiago del Estero","Capital"): v["SE23"],
}
assert all(r["tipo"].startswith("parcial") and r["reserva"].startswith("PARCIAL") for r in filas)
se = next(r for r in cortes if r["id"] == "SE23")
assert se["PS"] == filas[-1]["PS"] == "163" and sum(v["SE23"]) + int(se["PS"]) == 2920
assert not any(r["PS"] for r in filas[:2]) and not any(r["DIS"] for r in filas)
atlas = json.loads((ROOT/"mapas/mapa1916/dataset_1916.json").read_text(encoding="utf8"))
alias = {"Coronel Pringles":"Coronel pringles","General Pedernera":"Gnral.Pedernera"}
for i,(t,u) in enumerate(zip(atlas["territories"],atlas["modes"][0]["units"],strict=True)):
    k = t["p"], alias.get(t["n"], t["n"])
    if k in propuestas:
        assert u["parcial"] and "Escrutinio parcial" in u["note"]
        assert u["w"] == ("UCR" if k[0]=="Santiago del Estero" else "PDP")
        fila = next(r for r in filas if clave(r)==k)
        esperado = {fila["rotulo_"+b]:int(fila[b]) for b in ("UCR","CON","PDP","PS") if fila[b]}
        for m in atlas["modes"]:
            rec = m["units"][i]
            assert rec["parcial"]
            assert {atlas["candidates"][c]["n"]:v for c,v,_ in rec["lines"]} == esperado
            if m["id"]=="ps" and k[0]=="San Luis":
                assert rec["fill"]=="#e6dcc3"
        if t["p"] in atlas["solid"]:   # desde el 14-dic-2026 Santiago va entero con el total provincial: el parcial de Capital queda solo en la ficha
            assert i not in atlas.get("solidExcept", [])
        print(k, propuestas.pop(k), "parcial")
assert not propuestas
if "--geografia" in sys.argv:
    import pickle
    from shapely.geometry import Point
    from urllib.request import urlopen
    ruta = ROOT/"_local/mas1916/localidades_sl.json"
    if not ruta.exists():
        ruta.parent.mkdir(exist_ok=True, parents=True)
        with urlopen("https://apis.datos.gob.ar/georef/api/localidades?provincia=74&max=500",timeout=30) as r:
            ruta.write_bytes(r.read())
    localidades = json.loads(ruta.read_bytes())["localidades"]
    with (ROOT/"mapas/mapa1930/units_raw.pkl").open("rb") as f:
        geoms = {u["name"]: u["geom"] for u in pickle.load(f) if u["prov"] == "San Luis"}
    for departamento, pueblos in {
        "Gnral.Pedernera": ["Villa Mercedes","Justo Daract","Buena Esperanza","Fortuna","Nueva Galia","Anchorena","San José del Morro"],
        "Coronel pringles": ["Fraga","Saladillo","Carolina","La Toma"],
        "Chacabuco": ["Renca","Concarán","Villa Larca","Naschel"],
    }.items():
        for pueblo in pueblos:
            puntos = [t["centroide"] for t in localidades if t["nombre"] == pueblo]
            assert puntos and all(geoms[departamento].covers(Point(p["lon"],p["lat"])) for p in puntos), pueblo
        print(departamento, "OK", len(pueblos))
