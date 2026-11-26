"""Senado con el sistema de España (13-nov-2026, pedido del usuario): 4 senadores por provincia (96), todos en la
misma elección, con voto limitado (cada votante marca hasta 3 candidatos). Con voto de lista, el primero se lleva
3 y el segundo 1. Como en España el Senado se vota el mismo día que el Congreso, se usa la elección de diputados
nacionales de cada provincia (2023 y 2025, que votaron las 24). No incluye los senadores que en España designan
los parlamentos autonómicos.
    python analisis/senado_eeuu/espana.py  → resultado_espana.json
Las fuerzas se asignan al bloque actual con las reglas de calcular.py (bloque donde se sientan hoy los senadores
de esa fuerza en esa provincia) y de ahí al interbloque en figuras.py."""
import json, os, sys
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import calcular as C

# fuerzas que calcular.py deja como «Provincias Unidas / peronismo federal» o sin regla en el turno de diputados
EXTRA = {"Frente Unidos Podemos": "Justicialista",  # PJ de Chubut
         "Despierta Chubut": "Despierta Chubut"}


def bloque_actual(prov, fuerza):
    n = C.norm(fuerza)
    for k, v in EXTRA.items():
        if n.startswith(C.norm(k)):
            return v
    b = C.bloque(fuerza)
    ba = C.bloque_actual(prov, fuerza, b, "diputados")
    if ba.startswith("??") and b == "Provincias Unidas / peronismo federal":
        return "Provincias Unidas"
    assert not ba.startswith("??"), (prov, fuerza, b)
    return ba


res, detalle = {}, {}
for a in (2023, 2025):
    c, filas = Counter(), []
    for p in C.provs:
        f = C.filas(f"dip{a}", p)
        (p1, p2) = f[0], f[1]
        b1, b2 = bloque_actual(p, p1["fuerza"]), bloque_actual(p, p2["fuerza"])
        c[b1] += 3; c[b2] += 1
        filas.append({"provincia": p, "primero": p1["fuerza"], "pct1": p1["pct"], "bloque1": b1,
                      "segundo": p2["fuerza"], "pct2": p2["pct"], "bloque2": b2,
                      "margen": round(p1["pct"] - p2["pct"], 2)})
    assert sum(c.values()) == 96
    res[str(a)] = dict(c); detalle[str(a)] = filas

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf8")
    for a, v in res.items():
        print(a, sorted(v.items(), key=lambda x: -x[1]))
        for d in detalle[a]:
            print("  ", d["provincia"], "|", d["primero"], "->", d["bloque1"], "|", d["segundo"], "->", d["bloque2"],
                  "| margen", d["margen"])
    json.dump({"totales": res, "detalle": detalle}, open(os.path.join(HERE, "resultado_espana.json"), "w",
              encoding="utf8"), ensure_ascii=False, indent=1)
