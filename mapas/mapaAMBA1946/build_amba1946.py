"""Construye el atlas AMBA 1946 con los cuadros 51 y 52 de Cantón y Acosta."""
import base64
from bisect import bisect_right
from collections import Counter
import csv
import json
import math
from pathlib import Path
import sys

from shapely.affinity import affine_transform
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SOURCE = ROOT / "transcripciones" / "canton1946" / "amba"
sys.path.insert(0, str(ROOT / "transcripciones" / "peronismo"))
import geom4673

TEMPLATE_SRC = ROOT / ".claude/skills/mapa-electoral-wikipedia-1999/assets/template.html"
COLORS = {"PER": "#318ce7", "UD": "#e10019"}
COLUMNS = {"PER": "conjuncion_peronista", "UD": "union_democratica"}
EXTRA = {
    "sumatoria_peronista": "Suma de parciales peronistas",
    "laborista": "Laborista", "ucr_jr": "UCR Junta Renovadora",
    "pi": "Partido Independiente", "aln": "Alianza Libertadora Nacionalista",
    "democrata_nacional": "Demócrata Nacional",
}
ALIASES = {
    "Avellaneda/Lanús": ("Avellaneda", "Lanus"),
    "Esteban Echeverría": ("Esteban Echeverria",),
    "Gral. San Martín": ("Gnral.San Martín",),
    "Gral. Sarmiento": ("Gnral.Sarmiento",),
    "Matanza": ("La Matanza",),
    "Tigre": ("Las Conchas",),
}
NOTE = (
    "Cantón y Acosta, Una hipótesis rechazada (2013), cuadros 51 y 52. "
    "Capital Federal: 20 circunscripciones. Conurbano: 16 unidades municipales; "
    "Avellaneda y Lanús comparten el dato publicado. Los porcentajes de cada fórmula "
    "usan solo Conjunción Peronista + Unión Democrática. El desglose del cuadro 52 "
    "se conserva en las fichas. Cartografía histórica de 1947."
)


def read_table(page, table):
    with (SOURCE / f"cuadro{table}_pdf{page}.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = [
            {key: value if key == "unidad" else int(value) if value else None
             for key, value in row.items()}
            for row in csv.DictReader(f)
        ]
    assert rows[-1]["unidad"] == "TOTAL"
    return rows[:-1], rows[-1]


def number(n):
    return f"{n:,}".replace(",", ".")


def percent(n):
    return f"{n:.1f}".replace(".", ",") + " %"


def metrics(row):
    return [
        ["Inscriptos", number(row["inscriptos"])],
        ["Votantes", number(row["votantes"])],
        ["Participación", percent(100 * row["votantes"] / row["inscriptos"])],
    ]


def shares(row):
    total = sum(row[key] for key in COLUMNS.values())
    return {code: 100 * row[key] / total for code, key in COLUMNS.items()}


def record(row, page, note=""):
    pct = shares(row)
    winner = max(pct, key=pct.get)
    return dict(
        w=winner, q=round(pct[winner], 2),
        lines=[[f"P_{code}", row[COLUMNS[code]], round(pct[code], 2)]
               for code in sorted(pct, key=pct.get, reverse=True)],
        metrics=metrics(row) + [[label, number(row[key])] for key, label in EXTRA.items() if key in row],
        note=f"Cuadro {51 if page == 140 else 52}, página PDF {page}. Porcentajes sobre los votos de ambas fórmulas. {note}".strip(),
    )


def logo(name):
    return "data:image/svg+xml;base64," + base64.b64encode((ROOT / "logos" / name).read_bytes()).decode()


def path_data(geometry):
    def ring(coords):
        return "M" + "L".join(f"{x:.2f} {y:.2f}" for x, y in list(coords)[:-1]) + "Z"

    polygons = geometry.geoms if geometry.geom_type == "MultiPolygon" else [geometry]
    return "".join(ring(r.coords) for p in polygons for r in [p.exterior, *p.interiors])


def fit(geometries):
    # Misma proyección equirrectangular del AMBA 2025, ajustada al recorte histórico.
    kx = math.cos(math.radians(34.7))
    x0, y0, x1, y1 = unary_union(geometries).bounds
    scale = min(1225 / ((x1 - x0) * kx), 1320 / (y1 - y0))
    sx = scale * kx
    return [affine_transform(g, [sx, 0, 0, -scale, 1215 - sx * (x0 + x1) / 2,
                                 828 + scale * (y0 + y1) / 2]) for g in geometries]


def discrepancy(rows, total):
    checks = {}
    for key, printed in total.items():
        if key in ("unidad", "circunscripcion"):
            continue
        observed = sum(row[key] for row in rows)
        if observed != printed:
            checks[key] = {"suma_filas": observed, "total_impreso": printed}
    return checks


def build():
    capital, capital_total = read_table(140, 51)
    gba, gba_total = read_table(141, 52)
    assert [r["circunscripcion"] for r in capital] == list(range(1, 21))
    assert len({r["unidad"] for r in gba}) == len(gba) == 16
    units = geom4673._read("Departamentos_1947_2026v2")
    cf = {int(name.split()[-1]): g for (prov, name), (g, _) in units.items()
          if prov == "Capital Federal"}
    pba = {name: g for (prov, name), (g, _) in units.items() if prov == "Buenos Aires"}
    geo = [cf[r["circunscripcion"]] for r in capital]
    for row in gba:
        names = ALIASES.get(row["unidad"], (row["unidad"],))
        geo.append(unary_union([pba[n] for n in names]))
    assert all(g.is_valid and not g.is_empty for g in geo)
    assert sum(g.area for g in geo) - unary_union(geo).area < 1e-7
    geo = fit(geo)
    body = [f'<path class="d" data-i="{i}" d="{path_data(g)}"/>' for i, g in enumerate(geo)]
    for i, g in enumerate(geo[:20]):
        body.append(f'<path class="dc" data-i="{i}" d="{path_data(g)}"/>')
    outline = unary_union(geo[:20])
    body.append(f'<path class="pb" d="{path_data(outline)}"/>')
    x0, y0, x1, y1 = outline.bounds
    inset = dict(id="caba", label="Capital Federal", f=[70, 575, 440, 490],
                 win=[x0 - 12, y0 - 12, x1 - x0 + 24, y1 - y0 + 24],
                 show=["dc"], sd=1.9, fit="meet")

    records = [record(r, 140) for r in capital]
    records.extend(record(r, 141, "Resultado conjunto de Avellaneda y Lanús." if r["unidad"] == "Avellaneda/Lanús" else "") for r in gba)
    territories = [
        dict(n=f'{r["circunscripcion"]}. {r["unidad"]}', p="Capital Federal", k="circunscripción")
        for r in capital
    ] + [dict(n=r["unidad"], p="Conurbano", k="municipio") for r in gba]
    candidates = {
        "PER": dict(n="Juan Domingo Perón", sub="Conjunción Peronista", base=COLORS["PER"],
                    logo="PER", img=logo("Flag_PJ_escudo_clasico_cuadrada.svg")),
        "UD": dict(n="José P. Tamborini", sub="Unión Democrática", base=COLORS["UD"],
                   logo="UD", img=logo("Emblema_de_la_Union_Democratica.svg")),
    }
    total = {key: capital_total[key] + gba_total[key]
             for key in (*COLUMNS.values(), "inscriptos", "votantes")}
    regional = dict(
        cands=[dict(code=code, votes=total[key], pct=round(shares(total)[code], 2))
               for code, key in COLUMNS.items()],
        partp=round(100 * total["votantes"] / total["inscriptos"], 2),
        metrics=metrics(total) + [["Unidades", "20 circunscripciones + 16 municipios"]],
    )
    mode = dict(note=NOTE, national=regional, prov={
        "Capital Federal": record(capital_total, 140), "Conurbano": record(gba_total, 141),
    })
    modes = [dict(mode, id="gan", tile="GANÓ", units=records)]
    for code, title, base, edges, values in [
        ("PER", "Perón (% entre ambas fórmulas)", COLORS["PER"], [0, 40, 45, 50, 55, 60, 65],
         [shares(r)["PER"] for r in capital + gba]),
        ("UD", "Tamborini (% entre ambas fórmulas)", COLORS["UD"], [0, 35, 40, 45, 50, 55, 60],
         [shares(r)["UD"] for r in capital + gba]),
        ("PAR", "Participación", "#4a4a4a", [0, 75, 80, 83, 86, 89, 92],
         [100 * r["votantes"] / r["inscriptos"] for r in capital + gba]),
    ]:
        rgb = bytes.fromhex(base[1:])
        colors = ["#" + bytes(max(0, round(255 + (c - 255) * t)) for c in rgb).hex()
                  for t in (0.34, 0.48, 0.62, 0.77, 0.94, 1.12, 1.35)]
        labels = [f"<{edges[1]} %", *(f"{a}–{b} %" for a, b in zip(edges[1:], edges[2:])), f"≥{edges[-1]} %"]
        shaded = [
            dict({k: v for k, v in r.items() if k not in ("w", "q")},
                 fill=colors[bisect_right(edges, value) - 1])
            for r, value in zip(records, values)
        ]
        modes.append(dict(mode, id=code.lower(), tile="PART." if code == "PAR" else code,
                          label=title, units=shaded,
                          legend=dict(title=title, stops=list(zip(colors, labels)), bars=False)))

    ds = dict(
        slug="amba_1946", locale="es-AR", country="Argentina",
        title="Elecciones presidenciales en el AMBA de", year="1946",
        labels=dict(pie1="Voto entre ambas fórmulas", provinces="", results="Capital Federal y Conurbano"),
        exterior=False, candidates=candidates, bins=[52, 55, 58, 61, 65, 70],
        bin_labels=["<52%", "52%", "55%", "58%", "61%", "65%", "70%+"],
        sets={"1": dict(label="1946", subtitle="Circunscripciones y municipios")},
        modes=modes, insets=[inset], territories=territories,
    )
    # Reusar los parches del molde AMBA. La salida y los logos siguen la variante histórica.
    tail = (ROOT / "mapas/mapaAMBA2025/tail_amba.py").read_text(encoding="utf8")
    tail = tail.split("out = os.path.join(HERE", 1)[0].replace(
        "Diputados nacionales 2025 · AMBA por circuito", "Presidenciales 1946 · AMBA"
    )
    context = dict(TEMPLATE_SRC=TEMPLATE_SRC, body=body, pv=[], ds=ds, json=json)
    exec(compile(tail, "tail_amba.py", "exec"), context)
    html = (context["html"]
            .replace("Buscar departamento…", "Buscar circunscripción o municipio…")
            .replace("Filtrar provincia", "Filtrar zona")
            .replace('sub:"Provincia",rec:M.prov', 'sub:"Zona",rec:M.prov')
            .replace("const ih=h*(C.bl||1.2)", "const ih=h-8")
            .replace("x:Math.max(3,4+(h*1.2-iw)/2)", "x:(110-iw)/2"))
    (HERE / "atlas_amba1946.html").write_text(html, encoding="utf8", newline="\n")
    control = dict(
        unidades={"capital": len(capital), "conurbano": len(gba)},
        ganadores_capital=Counter(r["w"] for r in records[:20]),
        ganadores_conurbano=Counter(r["w"] for r in records[20:]),
        diferencias_capital=discrepancy(capital, capital_total),
        diferencias_conurbano=discrepancy(gba, gba_total),
        parciales_peronistas_distintos=[
            r["unidad"] for r in gba + [gba_total]
            if sum(r[key] for key in ("laborista", "ucr_jr", "pi", "aln")) != r["sumatoria_peronista"]
        ],
        total_regional=total,
    )
    (SOURCE / "CONTROL.json").write_text(json.dumps(control, ensure_ascii=False, indent=2) + "\n", encoding="utf8")


if __name__ == "__main__":
    build()
