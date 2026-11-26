"""Cuatro gráficos de encuestas publicadas en Primera Plana (1964-1972) y un collage, en el estilo Ink del sitio.

python analisis/encuestas_primera_plana/graficos.py
Salida en img/: 1 a 4 y collage.png (primer tuit), 5 a 8 y collage_1964.png (tercer tuit) (1600x900 cada
uno; el collage 2x2). Usa Playwright con el Chrome del sistema y la Epilogue de mapas/mapa2003alt/assets/.
Cifras transcriptas de los escaneos de fuentes/ (1964: solo resumen de Gemini, sin verificar).
"""
import base64, io
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image

AQUI = Path(__file__).parent
ROOT = AQUI.parents[1]
IMG = AQUI / "img"
IMG.mkdir(exist_ok=True)
W, H = 1600, 900
REGLA = (219, 219, 216)


def fuentes():
    d = ROOT / "mapas/mapa2003alt/assets"
    return "".join(
        f'@font-face{{font-family:Epilogue;font-weight:{w};src:url("data:font/woff2;base64,'
        f'{base64.b64encode((d / f"epilogue-{w}.woff2").read_bytes()).decode()}") format("woff2")}}'
        for w in (400, 600, 700))


CSS = """
:root{
  --color-paper:oklch(99.5% 0.003 100); --color-paper-2:oklch(97% 0.004 100); --color-paper-3:oklch(94% 0.006 100);
  --color-ink:oklch(16% 0 0); --color-ink-2:oklch(28% 0 0); --color-muted:oklch(44% 0 0); --color-mid:oklch(72% 0 0);
  --color-rule:oklch(89% 0.004 100); --color-accent:oklch(50% 0.095 188);
  --color-pj:#318ce7; --color-pj-2:#7fb3ea; --color-ucr:#e10019; --color-rojo:#b3261e; --color-otros:#b9ad97;
  --color-indef:#e4dccb; --color-ucri:#f4845f; --color-udelpa:#6d6a8a; --color-dc:#2e7d32; --color-antes:#6f6656; --color-ps:#ff9900;
  --font:"Epilogue",ui-sans-serif,system-ui,sans-serif;
}
*{box-sizing:border-box}
html,body{margin:0;width:1600px;height:900px;overflow:clip;background:var(--color-paper);color:var(--color-ink);
  font-family:var(--font);-webkit-font-smoothing:antialiased}
.p{position:absolute;inset:0;padding:72px 88px 0;display:flex;flex-direction:column}
h1{margin:0;font-size:60px;font-weight:700;letter-spacing:-0.04em;line-height:1.02}
.q{margin:14px 0 0;font-size:25px;color:var(--color-ink-2);line-height:1.35}
.cuerpo{flex:1;display:flex;flex-direction:column;justify-content:center;min-height:0}
.pie{border-top:1px solid var(--color-ink);padding:16px 0 30px;font-size:19px;color:var(--color-muted)}
.n{font-variant-numeric:tabular-nums}
.filas{display:grid;grid-template-columns:var(--lab,330px) minmax(0,1fr);row-gap:var(--gap,18px);align-items:center}
.lab{font-size:26px;text-align:right;padding-right:28px;color:var(--color-ink)}
.pista{display:flex;align-items:center;gap:14px}
.barra{height:var(--alto,46px);background:var(--color-ink)}
.val{font-size:28px;font-weight:600}
.leyenda{display:flex;gap:36px;font-size:22px;color:var(--color-ink-2);margin:0 0 26px var(--lab,330px)}
.leyenda i{display:inline-block;width:18px;height:18px;margin-right:10px;vertical-align:-2px}
"""


def pagina(titulo, pregunta, cuerpo, fuente, extra_css=""):
    q = f'<p class="q">{pregunta}</p>' if pregunta else ""
    return (f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{fuentes()}{CSS}{extra_css}</style>'
            f'</head><body><div class="p"><h1>{titulo}</h1>{q}<div class="cuerpo">{cuerpo}</div>'
            f'<div class="pie">{fuente}</div></div></body></html>')


def pct(v):
    if v == 0:
        return "—"
    return f"{v:g}".replace(".", ",") + " %"


def filas(datos, escala, color_de=lambda i: "var(--color-ink)"):
    out = []
    for i, (lab, v) in enumerate(datos):
        out.append(f'<div class="lab">{lab}</div><div class="pista">'
                   f'<div class="barra" style="width:{v / escala * 100:.2f}%;background:{color_de(i)}"></div>'
                   f'<span class="val n">{pct(v)}</span></div>')
    return '<div class="filas">' + "".join(out) + "</div>"


# 1. SIDE, julio de 1972 ------------------------------------------------------
def side1972():
    partes = [("Peronismo", 34, "var(--color-pj)", "var(--color-paper)"),
              ("Radicalismo", 6, "var(--color-ucr)", "var(--color-paper)"),
              ("Otras fuerzas", 14, "var(--color-otros)", "var(--color-ink)"),
              ("Sin definirse", 46, "var(--color-indef)", "var(--color-ink)")]
    seg = "".join(f'<div style="flex:{v};background:{c};color:{t}" class="seg"><b class="n">{v} %</b></div>'
                  for _, v, c, t in partes)
    nom = "".join(f'<div style="flex:{v}" class="nom{" der" if n == "Radicalismo" else ""}">{n}</div>'
                  for n, v, _, _ in partes)
    css = """
    .apil{display:flex;height:84px;gap:3px}
    .seg{display:flex;align-items:center;justify-content:center;font-size:30px}
    .seg b{font-weight:600}
    .noms{display:flex;gap:3px;margin-top:12px;font-size:22px;color:var(--color-ink-2)}
    .nom{text-align:center;white-space:nowrap}
    .nom.der{text-align:right;padding-right:6px}
    .sub{font-size:24px;font-weight:600;margin:0 0 18px}
    .bloque2{margin-top:62px}
    """
    proy = filas([("Proyección militar, 1972", 66), ("FREJULI, marzo de 1973", 49.6),
                  ("Perón, septiembre de 1973", 61.9)], 100,
                 lambda i: "var(--color-pj)" if i == 0 else "var(--color-pj-2)")
    cuerpo = (f'<p class="sub">Entrevistados</p><div class="apil">{seg}</div><div class="noms">{nom}</div>'
              f'<div class="bloque2"><p class="sub">Peronismo</p>'
              f'<div style="--lab:400px;--alto:44px;--gap:14px">{proy}</div></div>')
    return pagina("La encuesta secreta de la SIDE", None, cuerpo,
                  "Primera Plana nº 492, 4 de julio de 1972, p. 4. Resultados de 1973: Wikipedia.", css)


# 2. Los golpes, vistos en 1969 ----------------------------------------------
def golpes1969():
    filas_ = [("1930", "Uriburu", 24, 32), ("1943", "GOU", 36, 34), ("17 de octubre de 1945", "", 43, 37),
              ("Septiembre de 1955", "Revolución Libertadora", 65, 65), ("Noviembre de 1955", "Aramburu", 31, 30),
              ("1962", "Cae Frondizi", 27, 23), ("1966", "Onganía", 41, 31)]
    x0, x1, lo, hi = 0, 1000, 15, 75
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    fh = 72
    alto = fh * len(filas_) + 40
    svg = [f'<svg width="1040" height="{alto}" viewBox="-20 0 1040 {alto}" font-family="Epilogue">']
    for t in (20, 30, 40, 50, 60, 70):
        svg.append(f'<line x1="{X(t)}" x2="{X(t)}" y1="0" y2="{fh * len(filas_)}" stroke="var(--color-rule)"/>'
                   f'<text x="{X(t)}" y="{fh * len(filas_) + 32}" text-anchor="middle" font-size="19" '
                   f'fill="var(--color-muted)">{t} %</text>')
    labs = []
    for i, (fecha, quien, a, b) in enumerate(filas_):
        y = fh * i + fh / 2
        svg.append(f'<line x1="{X(a)}" x2="{X(b)}" y1="{y}" y2="{y}" stroke="var(--color-mid)" stroke-width="4"/>')
        svg.append(f'<circle cx="{X(a)}" cy="{y}" r="12" fill="var(--color-otros)" stroke="var(--color-ink)" stroke-width="1.5"/>')
        svg.append(f'<circle cx="{X(b)}" cy="{y}" r="12" fill="var(--color-rojo)" stroke="var(--color-ink)" stroke-width="1.5"/>')
        if a == b:
            svg.append(f'<text x="{X(a) + 24}" y="{y + 9}" font-size="26" font-weight="600" fill="var(--color-rojo)">{b}</text>')
        else:
            for v, anc, dx in ((min(a, b), "end", -24), (max(a, b), "start", 24)):
                col = "var(--color-rojo)" if v == b else "var(--color-antes)"
                svg.append(f'<text x="{X(v) + dx}" y="{y + 9}" text-anchor="{anc}" font-size="26" '
                           f'font-weight="600" fill="{col}">{v}</text>')
        labs.append(f'<div class="glab" style="height:{fh}px">{fecha}{f"<small>{quien}</small>" if quien else ""}</div>')
    svg.append("</svg>")
    css = """
    .g{display:flex;align-items:flex-start}
    .glabs{width:390px;padding-right:20px}
    .glab{display:flex;flex-direction:column;justify-content:center;align-items:flex-end;font-size:25px;line-height:1.15}
    .glab small{font-size:18px;color:var(--color-muted)}
    .ley{display:flex;gap:36px;font-size:22px;color:var(--color-ink-2);margin:0 0 14px 410px}
    .ley span{display:inline-flex;align-items:center;gap:10px}
    .o{width:22px;height:22px;border-radius:50%;border:1.5px solid var(--color-ink);background:var(--color-otros)}
    .f{width:22px;height:22px;border-radius:50%;border:1.5px solid var(--color-ink);background:var(--color-rojo)}
    """
    cuerpo = ('<div class="ley"><span><i class="o"></i>Lo aprobó en su momento</span>'
              '<span><i class="f"></i>Lo aprueba en 1969</span></div>'
              f'<div class="g"><div class="glabs">{"".join(labs)}</div>{"".join(svg)}</div>')
    return pagina("¿Aprobó las “revoluciones”?", None, cuerpo,
                  "Primera Plana nº 339, 24 de junio de 1969, p. 55, cuadros 1 y 2b.", css)


# 3. Mayo de 1969 ------------------------------------------------------------
def mayo1969():
    cats = ["El gobierno", "La policía", "Los estudiantes", "Otras respuestas", "No sabe"]
    est = [69, 6, 3, 16, 6]      # n = 100
    pub = [50, 12, 11, 17, 10]   # n = 500
    out = []
    for c, a, b in zip(cats, est, pub):
        out.append(f'<div class="lab">{c}</div><div class="par">'
                   f'<div class="pista"><div class="barra" style="width:{a / 80 * 100:.2f}%;background:var(--color-rojo)"></div>'
                   f'<span class="val n" style="color:var(--color-rojo)">{a} %</span></div>'
                   f'<div class="pista"><div class="barra" style="width:{b / 80 * 100:.2f}%"></div>'
                   f'<span class="val n">{b} %</span></div></div>')
    css = ".par{display:flex;flex-direction:column;gap:5px}.filas{--alto:30px;--gap:24px}.val{font-size:24px}"
    cuerpo = ('<div class="leyenda"><span><i style="background:var(--color-rojo)"></i>Estudiantes (100)</span>'
              '<span><i style="background:var(--color-ink)"></i>Público (500)</span></div>'
              '<div class="filas">' + "".join(out) + "</div>")
    return pagina("¿Quién tiene la culpa?",
                  "Responsables de la violencia que terminó con la muerte de los estudiantes, mayo de 1969", cuerpo,
                  "Primera Plana nº 335, 27 de mayo de 1969, p. 17. A &amp; C Investigación, Capital Federal.", css)


# 4. Noviembre de 1964 -------------------------------------------------------
def proscripcion1964():
    # Primera Plana nº 106, 17-XI-1964, p. 9: encuesta a peronistas de barrios obreros (Capital y GBA).
    datos = [("Unión Popular", "Bramuglia, u otro neoperonista", 70), ("UCRI", "Alende", 12),
             ("Socialismo", "Palacios y Muñiz", 10), ("Democracia Cristiana", "Sueldo", 4),
             ("UCRP", "", 3), ("UDELPA", "Aramburu", 1), ("MIR", "Frondizi", 0)]
    datos = [(f'{n}<small>{c}</small>' if c else n, v) for n, c, v in datos]
    css = ".lab{line-height:1.1}.lab small{display:block;font-size:18px;color:var(--color-muted)}"
    cuerpo = (f'<div style="--alto:44px;--gap:12px">'
              f'{filas(datos, 80, lambda i: ["var(--color-pj)", "var(--color-ucri)", "var(--color-ps)", "var(--color-dc)", "var(--color-ucr)", "var(--color-udelpa)", "var(--color-otros)"][i])}</div>')
    return pagina("Si Perón diera libertad de acción",
                  "Voto de los peronistas si su partido siguiera proscripto, noviembre de 1964", cuerpo,
                  "Primera Plana nº 106, 17 de noviembre de 1964, p. 9. 963 peronistas de barrios obreros de "
                  "Capital y el Gran Buenos Aires.", css)


# Tercer tuit: más de la misma encuesta a peronistas de 1964 (nº 106, p. 9) ---------
PIE106 = ("Primera Plana nº 106, 17 de noviembre de 1964, p. 9. 963 peronistas de barrios obreros de "
          "Capital y el Gran Buenos Aires.")


def destacada(datos, escala, color, otro="var(--color-otros)", alto=48, gap=18, lab=330):
    return (f'<div style="--alto:{alto}px;--gap:{gap}px;--lab:{lab}px">'
            f'{filas(datos, escala, lambda i: color if i == 0 else otro)}</div>')


def fuerte1964():
    partes = [("Un gobernante fuerte", 80, "var(--color-rojo)", "var(--color-paper)"),
              ("Gobiernos democráticos", 20, "var(--color-otros)", "var(--color-ink)")]
    seg = "".join(f'<div style="flex:{v};background:{c};color:{t}" class="seg"><b class="n">{v} %</b></div>'
                  for _, v, c, t in partes)
    nom = "".join(f'<div style="flex:{v}" class="nom">{n}</div>' for n, v, _, _ in partes)
    css = """
    .apil{display:flex;height:150px;gap:3px}
    .seg{display:flex;align-items:center;justify-content:center;font-size:52px}
    .seg b{font-weight:600}
    .noms{display:flex;gap:3px;margin-top:16px;font-size:28px;color:var(--color-ink-2)}
    .nom{text-align:center;white-space:nowrap}
    """
    return pagina("Un gobernante fuerte", "¿Cómo se resuelven los problemas argentinos? Peronistas, noviembre de 1964",
                  f'<div class="apil">{seg}</div><div class="noms">{nom}</div>', PIE106, css)


def origen1964():
    datos = [("Sindicalista", 45), ("Militar", 23), ("Político", 15), ("Universitario", 15), ("Empresario", 2)]
    return pagina("¿De dónde, el gobernante fuerte?", "Origen que preferían los peronistas, noviembre de 1964",
                  destacada(datos, 55, "var(--color-rojo)", alto=56, gap=22), PIE106)


def militares1964():
    datos = [("Onganía", 39), ("Rauch", 18), ("Rosas", 18), ("Lanusse", 8), ("Guevara", 7),
             ("Osiris Villegas", 5), ("López Aufranc", 3), ("Reimundes", 2)]
    return pagina("Simpatía por Onganía", "Militares que preferían los peronistas, dos años antes del golpe de 1966",
                  destacada(datos, 48, "var(--color-rojo)", alto=40, gap=14), PIE106)


def sucesor1964():
    datos = [("Andrés Framini", 34), ("Raúl Matera", 34), ("Augusto Vandor", 15), ("Delia Parodi", 12),
             ("Miguel Iñíguez", 2), ("John William Cooke", 2), ("Alberto Iturbe", 1), ("Héctor Villalón", 0)]
    return pagina("¿Quién sucede a Perón?", "Líder del movimiento que preferían los peronistas, noviembre de 1964",
                  f'<div style="--alto:40px;--gap:14px;--lab:360px">'
                  f'{filas(datos, 42, lambda i: "var(--color-pj)" if i < 2 else "var(--color-pj-2)")}</div>', PIE106)


def collage(rutas, salida):
    ims = [Image.open(r).convert("RGB") for r in rutas]
    g = 2
    out = Image.new("RGB", (2 * W + g, 2 * H + g), REGLA)
    for k, im in enumerate(ims):
        out.paste(im, ((k % 2) * (W + g), (k // 2) * (H + g)))
    out.save(salida, optimize=True)


if __name__ == "__main__":
    rutas, rutas3 = [], []
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=2)
        for nombre, f in [("1_side1972", side1972), ("2_golpes1969", golpes1969),
                          ("3_mayo1969", mayo1969), ("4_proscripcion1964", proscripcion1964),
                          ("5_fuerte1964", fuerte1964), ("6_origen1964", origen1964),
                          ("7_militares1964", militares1964), ("8_sucesor1964", sucesor1964)]:
            pg.set_content(f()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(200)
            im = Image.open(io.BytesIO(pg.screenshot())).convert("RGB").resize((W, H), Image.LANCZOS)
            r = IMG / f"{nombre}.png"
            im.save(r, optimize=True)
            (rutas if len(rutas) < 4 else rutas3).append(r)
            print(r)
        b.close()
    collage(rutas, IMG / "collage.png")
    print(IMG / "collage.png")
    collage(rutas3, IMG / "collage_1964.png")
    print(IMG / "collage_1964.png")
