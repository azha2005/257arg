"""Cuaderno de simulación autónomo, con la geometría del atlas de entreguerras."""
import json
import math
import pickle
from shapely import coverage_simplify
from estimar import BASE, leer
from calibrar import centro, salidas

raiz = BASE.parents[2]
with (raiz/"mapas/mapa1930/units_raw.pkl").open("rb") as f:
    unidades = pickle.load(f)
provincias = ["Córdoba", "San Luis", "San Juan", "Santiago del Estero"]
temas = [
    {"Cruz del Eje": "ucr", "Río Seco": "ucr"},
    {"Chacabuco": "pop", "Libertador Gral.Sn Martín": "dem",
     "Junin": "pop", "Ayacucho": "pop"},
    {"Angaco Norte": "ucr", "Valle Fértil": "pop", "9 de Julio": "grupo",
     "25 de Mayo": "grupo", "Angaco Sud": "grupo", "Albardón": "grupo", "Ullum": "falta"},
    {"Banda": "ucr", "Aguirre": "grupo", "Atamisqui": "grupo"},
]
alias = {"Gnral.Pedernera":"General Pedernera", "Libertador Gral.Sn Martín":"San Martín", "Junin":"Junín"}
atlas = json.loads((raiz/"mapas/mapa1916/dataset_1916.json").read_text(encoding="utf8"))
color = {k: atlas["candidates"][n]["base"] for k,n in zip(("ucr","pop","dem"),("P_17","P_2","P_5"))}
color.update(grupo="#b18439", falta="#9e9e9e")


def mapa(i):
    items = [u for u in unidades if u["prov"] == provincias[i]]
    gs = coverage_simplify([u["geom"] for u in items], 0.004)
    assert set(temas[i]) <= {u["name"] for u in items}
    l, b = (min(g.bounds[j] for g in gs) for j in (0,1))
    r, t = (max(g.bounds[j] for g in gs) for j in (2,3))
    cos = math.cos(math.radians((t+b)/2))
    w, h = (r-l)*cos, t-b
    s = min(322/w, 315/h)
    def par(x,y):
        return f"{170+(cos*(x-l)-w/2)*s:.1f},{165+((t-y)-h/2)*s:.1f}"
    svg = ['<svg viewBox="0 0 340 330" role="img" aria-label="'+provincias[i]+'"><defs>']
    for k,v in color.items():
        svg.append(f'<pattern id="{k}{i}" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><rect width="6" height="6" fill="{v}" opacity=".24"/><rect width="3" height="6" fill="{v}"/></pattern>')
    svg.append('</defs>')
    for u,g in zip(items,gs):
        nombre = u["name"]
        k = temas[i].get(nombre)
        fill = f"url(#{k}{i})" if k else "#e6e5df"
        path = "".join("M"+" ".join(par(x,y) for x,y in ring.coords)+"Z"
                       for p in getattr(g,"geoms",[g]) for ring in (p.exterior,*p.interiors))
        nom = alias.get(nombre,nombre)
        svg.append(f'<path data-n="{nom}" fill-rule="evenodd" d="{path}" fill="{fill}" stroke="#fff" stroke-width="1.1"><title>{nom}</title></path>')
    return "".join(svg)+"</svg>"


html = (BASE/"plantilla.html").read_text(encoding="utf8")
for i in range(4):
    html = html.replace("MAPA"+str(i), mapa(i))
datos = dict(sl=centro, bandas=salidas, sj=leer("nueve_de_julio.csv"))
html = html.replace("DATOS_AQUI", json.dumps(datos, ensure_ascii=False))
(BASE/"partes_1916.html").write_text(html, encoding="utf8")
