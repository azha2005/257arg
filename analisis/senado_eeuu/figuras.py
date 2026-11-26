"""Hemiciclos y mapas del Senado con el sistema de EE. UU. (4-nov-2026; rehecho el 13-nov-2026), una figura por rotación.
    <python de Mosaic> analisis/senado_eeuu/figuras.py
Lee resultado.json (de calcular.py). Cuenta por **interbloque** del Senado actual (infobox de «Senado de la Nación
Argentina» en la Wikipedia, consultada el 13-nov-2026): Popular = Justicialista + Frente Cívico por Santiago +
Justicia Social Federal; Impulso País = Frente PRO + Provincias Unidas + Despierta Chubut + Independencia.
Hemiciclo proyectado (48) junto al real de hoy (72), tabla con bancas, % y diferencia, y tres mapas, uno por año
de elección (16 provincias cada uno): color del interbloque ganador, rayado si se usó la elección de diputados
como aproximación, gris si la provincia no elige ese año. Estética Ink del índice del sitio (papel, tinta, regla
fina, acento turquesa); la fuente Epilogue no está instalada y se usa Segoe UI. Salida: img/rotacion_<A|B>.png."""
import json, os, unicodedata
from decimal import Decimal, ROUND_HALF_UP
import numpy as np
import geopandas as gpd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Circle, Rectangle

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
R = json.load(open(os.path.join(HERE, "resultado.json"), encoding="utf8"))
AÑOS = (2021, 2023, 2025)

# Ink (sitio/index.html): papel, tinta, gris, regla y acento
PAPEL, TINTA, TINTA2, GRIS_T, REGLA, ACENTO = "#fdfdfb", "#111111", "#333333", "#5e5e5e", "#e3e3df", "#00777a"
NO_ELIGE, MALV = "#ecebe6", "#bdbdb8"
for f in ("segoeui.ttf", "segoeuib.ttf", "segoeuisl.ttf"):
    p = os.path.join(os.environ.get("WINDIR", "C:/Windows"), "Fonts", f)
    if os.path.exists(p):
        font_manager.fontManager.addfont(p)
plt.rcParams.update({"font.family": "Segoe UI", "text.color": TINTA, "hatch.linewidth": .9})

# bloque actual (resultado.json) → interbloque de la Wikipedia
INTER = {"Justicialista": "Popular", "Frente Cívico por Santiago": "Popular", "Justicia Social Federal": "Popular",
         "Frente PRO": "Impulso País", "Provincias Unidas": "Impulso País", "Despierta Chubut": "Impulso País",
         "Independencia": "Impulso País"}
# orden del hemiciclo (izquierda a derecha) y colores: los de la Wikipedia salvo choques (regla 4 del proyecto)
ORDEN = [("Popular", "#009fe3"), ("Convicción Federal", "#7fc8f0"), ("Movimiento por Misiones", "#0097a7"),
         ("Movere por Santa Cruz", "#ea5530"), ("Primero los Salteños", "#c2185b"), ("La Neuquinidad", "#20894c"),
         ("MPN (sin banca hoy)", "#00708b"), ("JSRN (sin banca hoy)", "#9ccc65"), ("UCR", "#e10019"),
         ("Impulso País", "#f2c200"), ("La Libertad Avanza", "#6c4c99")]
COL = dict(ORDEN)
RENOMBRE = {"Movere Santa Cruz": "Movere por Santa Cruz", "MPN (sin bloque hoy)": "MPN (sin banca hoy)",
            "JSRN (sin bloque hoy)": "JSRN (sin banca hoy)"}


def inter(b):
    b = RENOMBRE.get(b, b)
    return INTER.get(b, b)


def agrupar(tot):
    out = {}
    for b, n in tot.items():
        out[inter(b)] = out.get(inter(b), 0) + n
    assert set(out) <= set(COL), set(out) - set(COL)
    return out


def norm(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()


ALIAS = {"ciudad autonoma de buenos aires": "capital federal",
         "tierra del fuego, antartida e islas del atlantico sur": "tierra del fuego"}


def provincias():
    g = gpd.read_file(os.path.join(ROOT, "geometria/Base deptos 1869-2022/Departamentos_2022_INDEC.shp"))
    nam = g.nam.map(norm)
    malv = g[nam.str.contains("atlantico sur")].clip((-62, -53, -57, -50.5))  # solo las Malvinas
    g = g[~nam.str.contains("antartida|malvinas|atlantico sur")]
    g["prov"] = g.jur.map(lambda s: ALIAS.get(norm(s), norm(s)))
    p = g.dissolve("prov").reset_index().to_crs("+proj=aea +lat_1=-28 +lat_2=-45 +lat_0=-35 +lon_0=-64")
    p["geometry"] = p.geometry.simplify(2500)
    return p, malv.to_crs(p.crs)


def pct(n, t, dec=1):
    """Redondeo a la mitad hacia arriba (3/48 = 6,25 → 6,3), coma decimal."""
    v = (Decimal(100 * n) / Decimal(t)).quantize(Decimal(1).scaleb(-dec), ROUND_HALF_UP)
    return f"{v}".replace(".", ",")


def hemiciclo(ax, tot, n):
    """Filas concéntricas como los diagramas de la Wikipedia; cuñas por interbloque, de izquierda a derecha."""
    bancas = [COL[b] for b, _ in ORDEN for _ in range(tot.get(b, 0))]
    assert len(bancas) == n
    filas, rad = (4, .135) if n <= 48 else (5, .108) if n <= 72 else (6, .088)
    radios = np.linspace(1.0, 2.0, filas)
    cupo = np.round(radios / radios.sum() * n).astype(int)
    cupo[-1] += n - cupo.sum()
    pos = [(t, r) for r, k in zip(radios, cupo) for t in np.linspace(np.pi, 0, k)]
    pos.sort(key=lambda x: (-round(x[0], 6), x[1]))
    for (t, r), c in zip(pos, bancas):
        ax.add_patch(Circle((r * np.cos(t), r * np.sin(t)), rad, color=c, lw=0))
    ax.text(0, .22, str(n), ha="center", va="baseline", fontsize=26, fontweight="bold", color=TINTA)
    ax.text(0, -.12, f"mayoría {n // 2 + 1}", ha="center", va="baseline", fontsize=10, color=GRIS_T)
    ax.set_xlim(-2.2, 2.2); ax.set_ylim(-.3, 2.2); ax.set_aspect("equal"); ax.axis("off")


def tabla(ax, eu, hoy, n=48, nombre="EE. UU."):
    """Interbloque · sistema (n) · Hoy (72) · diferencia en puntos. Filas separadas por reglas finas."""
    filas = [b for b, _ in ORDEN if eu.get(b) or hoy.get(b)]
    ax.set_xlim(0, 1); ax.set_ylim(len(filas) + .9, 0); ax.axis("off")
    X_EU, X_HOY, X_D = .60, .80, 1.0
    for x, t in ((X_EU, f"{nombre} ({n})"), (X_HOY, "Hoy (72)"), (X_D, "Dif.")):
        ax.text(x, .35, t, ha="right", va="center", fontsize=9.5, color=GRIS_T, fontweight="bold")
    ax.text(0, .35, "Interbloque", ha="left", va="center", fontsize=9.5, color=GRIS_T, fontweight="bold")
    ax.plot([0, 1], [.75, .75], color=TINTA, lw=.9, solid_capstyle="butt")
    for i, b in enumerate(filas):
        y = i + 1.25
        a, h = eu.get(b, 0), hoy.get(b, 0)
        ax.add_patch(Rectangle((0, y - .2), .022, .4, color=COL[b], lw=0))
        ax.text(.04, y, b, ha="left", va="center", fontsize=11, color=TINTA)
        ax.text(X_EU, y, f"{a}  ·  {pct(a, n)} %", ha="right", va="center", fontsize=11,
                color=TINTA if a else "#b5b5b0", fontweight="bold" if a else "normal")
        ax.text(X_HOY, y, f"{h}  ·  {pct(h, 72)} %", ha="right", va="center", fontsize=11,
                color=TINTA2 if h else "#b5b5b0")
        d = Decimal(pct(a, n).replace(",", ".")) - Decimal(pct(h, 72).replace(",", "."))
        ds = ("+" if d > 0 else "−" if d < 0 else "±") + f"{abs(d)}".replace(".", ",")
        ax.text(X_D, y, ds, ha="right", va="center", fontsize=10.5,
                color=ACENTO if d > 0 else GRIS_T)
        ax.plot([0, 1], [y + .5, y + .5], color=REGLA, lw=.7)


def mapa(ax, prov, malv, quien, año):
    for _, r in prov.iterrows():
        d = quien.get(r.prov)
        c = COL[inter(d["bloque_actual"])] if d else NO_ELIGE
        rayado = d and d["fuente"] == "diputados"
        gpd.GeoSeries([r.geometry], crs=prov.crs).plot(
            ax=ax, facecolor=c, edgecolor=PAPEL, linewidth=.6, hatch="////" if rayado else None)
    malv.plot(ax=ax, color=MALV, edgecolor="none")
    cap = prov[prov.prov == "capital federal"].geometry.iloc[0].centroid
    d = quien.get("capital federal")
    ax.add_patch(Circle((cap.x + 270000, cap.y + 110000), 72000,
                        facecolor=COL[inter(d["bloque_actual"])] if d else NO_ELIGE, edgecolor=TINTA2, lw=.6,
                        hatch="////" if d and d["fuente"] == "diputados" else None))
    ax.plot([cap.x, cap.x + 205000], [cap.y, cap.y + 85000], color=TINTA2, lw=.6)
    ax.set_aspect("equal"); ax.axis("off")


def figura(rot):
    prov, malv = provincias()
    det = R["detalle"][rot]
    eu, hoy = agrupar(R["totales"][rot]), agrupar(R["totales"]["actual"])
    assert sum(eu.values()) == 48 and sum(hoy.values()) == 72
    fig = plt.figure(figsize=(18, 10.4), dpi=110)
    fig.patch.set_facecolor(PAPEL)

    # sin cabecera ni pie (pedido del usuario): el tuit lleva el contexto; se guarda recortado
    # hemiciclos y tabla
    for x, (tot, n, t) in zip((.03, .225), ((eu, 48, "Sistema EE. UU."), (hoy, 72, "Senado de hoy"))):
        ax = fig.add_axes([x, .52, .19, .25])
        hemiciclo(ax, tot, n)
        fig.text(x + .095, .785, t, ha="center", fontsize=12.5, fontweight="bold", color=TINTA)
    tabla(fig.add_axes([.035, .10, .37, .39]), eu, hoy)

    # mapas
    fig.add_artist(plt.Line2D([.435, .435], [.08, .80], color=REGLA, lw=.8))
    for j, a in enumerate(AÑOS):
        ax = fig.add_axes([.45 + j * .177, .10, .17, .60])
        quien = {norm(d["provincia"]): d for d in det if d["clase"] == a}
        mapa(ax, prov, malv, quien, a)
        cx = .45 + j * .177 + .085
        fig.text(cx, .735, str(a), ha="center", va="baseline", fontsize=18, fontweight="bold", color=TINTA)
        fig.text(cx, .712, f"{len(quien)} bancas", ha="center", va="baseline", fontsize=10, color=GRIS_T)

    # clave de los mapas y fuente
    kx, ky = .45, .065
    for etiqueta, fc, hat in (("elección de senadores", "#9a9a95", None),
                              ("elección de diputados", "#9a9a95", "////"),
                              ("no elige ese año", NO_ELIGE, None)):
        # el rayado toma el color del borde: blanco sobre gris, como en el mapa
        fig.add_artist(Rectangle((kx, ky - .008), .014, .018, transform=fig.transFigure, facecolor=fc,
                                 edgecolor=PAPEL, hatch=hat, lw=0))
        t =fig.text(kx + .019, ky, etiqueta, fontsize=10, color=TINTA2, va="center")
        fig.canvas.draw()
        kx = fig.transFigure.inverted().transform(t.get_window_extent().corners()[-1])[0] + .022

    os.makedirs(os.path.join(HERE, "img"), exist_ok=True)
    f = os.path.join(HERE, "img", f"rotacion_{rot}.png")
    W, H = fig.get_size_inches()
    caja = matplotlib.transforms.Bbox([[.02 * W, .04 * H], [.98 * W, .815 * H]])  # de los títulos a la clave
    fig.savefig(f, dpi=110, facecolor=PAPEL, bbox_inches=caja)
    plt.close(fig)
    print(f)


def figura_espana(año):
    """Sistema de España: 4 por provincia con voto limitado; 3 al primero y 1 al segundo (espana.py)."""
    E = json.load(open(os.path.join(HERE, "resultado_espana.json"), encoding="utf8"))
    prov, malv = provincias()
    det = E["detalle"][str(año)]
    es, hoy = agrupar(E["totales"][str(año)]), agrupar(R["totales"]["actual"])
    assert sum(es.values()) == 96 and sum(hoy.values()) == 72
    fig = plt.figure(figsize=(18, 10.4), dpi=110)
    fig.patch.set_facecolor(PAPEL)
    for x, (tot, n, t) in zip((.03, .225), ((es, 96, f"Sistema España ({año})"), (hoy, 72, "Senado de hoy"))):
        ax = fig.add_axes([x, .52, .19, .25])
        hemiciclo(ax, tot, n)
        fig.text(x + .095, .785, t, ha="center", fontsize=12.5, fontweight="bold", color=TINTA)
    tabla(fig.add_axes([.035, .10, .37, .39]), es, hoy, 96, "España")
    fig.add_artist(plt.Line2D([.435, .435], [.08, .80], color=REGLA, lw=.8))
    for j, (k, t, s) in enumerate((("bloque1", "Primero", "3 bancas"), ("bloque2", "Segundo", "1 banca"))):
        x0 = .475 + j * .255
        ax = fig.add_axes([x0, .07, .23, .63])
        quien = {norm(d["provincia"]): {"bloque_actual": d[k], "fuente": "senadores"} for d in det}
        mapa(ax, prov, malv, quien, año)
        cx = x0 + .115
        fig.text(cx, .735, t, ha="center", va="baseline", fontsize=18, fontweight="bold", color=TINTA)
        fig.text(cx, .712, f"{s} por provincia", ha="center", va="baseline", fontsize=10, color=GRIS_T)
    f = os.path.join(HERE, "img", f"espana_{año}.png")
    W, H = fig.get_size_inches()
    fig.savefig(f, dpi=110, facecolor=PAPEL, bbox_inches=matplotlib.transforms.Bbox([[.02 * W, .04 * H], [.98 * W, .815 * H]]))
    plt.close(fig)
    print(f)


if __name__ == "__main__":
    for r in ("A", "B"):
        figura(r)
    for a in (2023, 2025):
        figura_espana(a)
