"""Reusa el visor Sankey del proyecto y agrega un selector geográfico local."""
import json
from pathlib import Path
import re

import numpy as np
import pandas as pd

from patagonia import DN_LABELS

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "radios_patagonia"
IDS = ("santacruz_gob2023_dn2025", "santacruz_gob2023_dn2025_sublemas", "chubut_gob2023_dn2025")
ACTAS = "https://www.electoral.gob.ar/nuevo/paginas/pdf/actas_escrutinio/2025/"
DEFINITIVO = {
    7: ("CHUBUT.pdf#page=2", 318_660, {
        83: 89_982, 80: 88_904, 86: 64_008, 85: 34_704, 81: 16_267, 79: 13_891, 84: 6_406, 2: 4_498}),
    20: ("SANTA%20CRUZ.pdf#page=1", 166_277, {
        132: 53_421, 83: 52_646, 136: 25_810, 119: 12_882, 135: 8_102, 350: 5_905, 134: 5_528, 99: 1_983}),
}


def atlas_colors(district, origin, destination, atlas23, atlas25):
    # Conserva los nombres distritales y toma el color de cada lista por ID DINE.
    dest = {name: atlas25[f"P_{district:02d}_{code:04d}"]["base"] for code, name in DN_LABELS[district].items()}
    # En 2023 los sublemas heredan el color del lema. El definitivo provincial
    # de Chubut identifica PLICH con negro.
    groups = {
        "B03": ("Torres · Juntos por el Cambio", "Cambia Santa Cruz", "Roxana Reyes", "Mirey Zeidán"),
        "B01": ("Luque · Arriba Chubut", "Unión por la Patria", "Pablo Grasso", "Javier Belloni", "Guillermo Polke"),
        "B05": ("Saavedra · FIT-U", "FIT-U", "Juan Manuel Valentín"),
        "B07": ("Por Santa Cruz", "Claudio Vidal", "Daniel Gardonio", "José María Carambia",
                "Mario Markic", "Sergio Acevedo", "Rubén Ferrara"),
    }
    src = {name: atlas23[code]["base"] for code, names in groups.items() for name in names}
    src.update({"Treffinger · PLICH": "#08090b", "Petersen · GEN": atlas25["B34"]["base"],
                "MAS": atlas25["B15"]["base"], "Daniel Nauto": atlas25["B15"]["base"]})
    specials = {"No votó", "Blanco y nulo"}
    assert set(origin) <= src.keys() | specials and set(destination) <= dest.keys() | specials
    return dict(o={s: src[s] for s in origin if s in src}, d=dest)


def calibrate(kernel, origin, destination):
    """Ajuste biproporcional por ámbito, con ceros en categorías sin votos."""
    support = (origin[:, :, None] > 0) & (destination[:, None, :] > 0)
    flows = np.where(support, kernel[None, :, :], 0.0)
    for _ in range(5000):
        rows = flows.sum(axis=2)
        flows *= np.divide(origin, rows, out=np.zeros_like(rows), where=rows > 0)[:, :, None]
        cols = flows.sum(axis=1)
        flows *= np.divide(destination, cols, out=np.zeros_like(cols), where=cols > 0)[:, None, :]
        if np.max(np.abs(flows.sum(axis=2) - origin)) < 1e-7:
            np.testing.assert_allclose(flows.sum(axis=1), destination, atol=1e-7, rtol=0)
            return flows
    raise RuntimeError("El ajuste biproporcional no convergió")


def payload():
    datasets = []
    atlas23 = json.loads((ROOT / "mapas/mapa2023/dataset_2023.json").read_text(encoding="utf-8"))["candidates"]
    atlas25 = json.loads((ROOT / "mapas/mapa2025/dataset_2025.json").read_text(encoding="utf-8"))["candidates"]
    for key in IDS:
        where = HERE / "resultados" / key
        d = json.loads((where / "resultado.json").read_text(encoding="utf-8"))
        a = pd.read_csv(where / "origen_observado.csv", index_col=0)
        b = pd.read_csv(where / "destino_observado.csv", index_col=0)
        mass = a.div(a.sum(axis=1), axis=0).mul(b.sum(axis=1), axis=0)
        assert a.columns.tolist() == d["rows"] and b.columns.tolist() == d["cols"]
        adjusted = []
        for filename in ("matriz_pct.csv", "variante_pct.csv"):
            kernel = pd.read_csv(where / filename, index_col=0).to_numpy() / 100
            fitted = calibrate(kernel, mass.to_numpy(), b.to_numpy())
            adjusted.append(fitted.tolist())
        d["territorio"] = {area: [adjusted[0][i], adjusted[1][i], b.loc[area].tolist(), a.loc[area].tolist()]
                           for i, area in enumerate(a.index)}
        district = 7 if key.startswith("chubut") else 20
        d["colores"] = atlas_colors(district, a.columns, b.columns, atlas23, atlas25)
        path, count, votes = DEFINITIVO[district]
        assert sum(votes.values()) == count and votes.keys() == DN_LABELS[district].keys()
        d["definitivo"] = dict(fuente=ACTAS + path, total=count,
                               votos={DN_LABELS[district][i]: v for i, v in votes.items()})
        d["foco"] = []
        datasets.append(d)
    return json.dumps(datasets, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def main():
    page = (HERE / "visor.html").read_text(encoding="utf-8")
    panel, script = (HERE / "visor_radios_panel.html").read_text(encoding="utf-8").split("<script>", 1)
    css = (HERE / "estilo.css").read_text(encoding="utf-8")
    for part in ("tokens.css", "base.css"):
        css = css.replace('@import url("./' + part + '");', (HERE / part).read_text(encoding="utf-8"))
    geo = (OUT / "geometria.json").read_text(encoding="utf-8").replace("</", "<\\/")
    page = page.replace("__DATA__", payload()).replace("__ESTILO__", css)
    page = page.replace("Electorados provinciales | Sankeydron", "Patagonia por radio censal | Sankeydron")
    page = page.replace("<h1>Electorados provinciales</h1>", "<h1>Patagonia por radio censal</h1>")
    page = page.replace("Explorá los flujos entre elecciones provinciales y nacionales, con sus fuentes e incertidumbre.",
                        "Gobernador 2023 → diputados nacionales 2025")
    page = re.sub(r'<div class="tabs">[^\n]*</div>\n', "", page, count=1)
    page = page.replace('<section class="panel" style="margin-top:var(--space-lg)">', '<section hidden>')
    page = page.replace("d?(d.serie||'2023'):'2025',d?.nombre,d?.id", "'2023',d?.nombre||'Santa Cruz',d?.id")
    page = page.replace("'≈ '+fmt(value,0)", "'≈ '+fmt(value,total<5000?1:0)")
    page = page.replace("'Comparación con el resultado observado de destino en los mismos territorios.'",
                        "d.sin_abstencion?'La referencia toma todos los votos emitidos en 2025 del ámbito. Las cintas se limitan a quienes el modelo estima que votaron en ambos años.':d.estimacion_radio?'Comparación con el reparto territorial de los resultados de destino por radio.':'Comparación con el resultado observado de destino en los mismos territorios.'")
    page = page.replace("source?'Promedio observado<br>de destino':'Promedio modelado<br>del origen'",
                        "source?(d.sin_abstencion?'Referencia 2025<br>entre votantes':d.estimacion_radio?'Composición asignada<br>del destino':'Promedio observado<br>de destino'):'Promedio modelado<br>del origen'")
    page = page.replace("let flagged=source?", "if(!den){$('profilenote').textContent='Sin votos asignados a esta categoría en el ámbito.';$('profile').replaceChildren();return}\n let flagged=source?")
    page = page.replace("source&&$('variant').value==='principal'", "source&&!d.calibrada&&$('variant').value==='principal'")
    page = page.replace("Ajuste ponderado. Error medio territorial", "Ajuste RxC antes de calibrar. Error medio territorial")
    page = page.replace("color(d.rows[i])", "color(d.rows[i],'o')")
    page = page.replace("fill:color(name),rx", "fill:color(name,side),rx")
    page = page.replace("color(names[j]);", "color(names[j],source?'d':'o');")
    page = page.replace("pct(v/total*100)+' de la base'",
                        "(d.rotulos?.[side]?.[i]??pct(v/total*100)+' del subconjunto estimado')")
    page = page.replace("'Origen, equivalentes'", "d.sin_abstencion?'Origen, subconjunto estimado':'Gobernador 2023 · % de positivos'")
    page = page.replace("'Destino, modelo'", "d.sin_abstencion?'Destino, subconjunto estimado':'Diputados 2025 · % de positivos'")
    page = page.replace("'Calvo sin pesos':'ponderada con validación cruzada'",
                        "'Calvo sin pesos, calibrada · DINE 2025':'ponderada, calibrada · DINE 2025'")
    page = page.replace("Los márgenes derechos son modelados; los porcentajes observados se comparan en la tabla. No se fuerza su coincidencia.",
                        "El ajuste biproporcional cierra las cintas con los resultados territoriales del padrón completo. Cada cinta sigue siendo una estimación.")
    page = page.replace(">Calvo, sin ponderar<", ">Calvo sin ponderar, calibrado<")
    page = page.replace(">Ponderada, validación cruzada<", ">Ponderada, calibrada<")
    page = page.replace("Revisá los intervalos y compará ambas variantes", "Compará ambas variantes")
    page = page.replace("function label(s){", "function label(s){if(['PRO','GEN','MAS'].includes(s))return s;")
    page = page.replace("current.id+'_'+$('variant').value+'.csv'",
                        "current.id+(current.sin_abstencion?'_votaron_ambas':'')+'_'+$('variant').value+'.csv'")
    page = page.replace('<div id="content">', panel + '<div id="content">')
    page = page.replace("</script></body>", "</script><script>" + script.replace("__GEO__", geo) + "</body>")
    (HERE / "PATAGONIA_RADIOS.html").write_text(page, encoding="utf-8")


if __name__ == "__main__":
    main()
