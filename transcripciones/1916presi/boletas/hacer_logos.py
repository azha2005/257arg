"""Logos sacados de las boletas de los expedientes HCDN (pedido del usuario, 14-dic-2026).

- Concentración Cívica (San Juan, 1916): la bandera del encabezado de la boleta de la mesa 2 de
  Rivadavia, 19-P-1916 p. 40.
- Partido Demócrata (Córdoba, 1919): las letras «P. D.» de la boleta limpia de 167-OV-1919 p. 26.

Se renderiza la página a 600 dpi, se separa la tinta negra (el sello de la Junta es violeta y se
descarta), se borran las motas y se vectoriza el contorno de la tinta tal cual está impresa (sin
redibujar). Salidas en logos/: SVG vectorial y PNG transparente.

La bandera tiene además una versión en color (pedido del usuario): el rayado de las franjas de
arriba y abajo se reemplaza por celeste, como la bandera nacional, y el mástil y la franja del
medio van en blanco; el contorno sigue siendo la tinta de la boleta.

    python transcripciones/1916presi/boletas/hacer_logos.py
"""
import pathlib, sys
import numpy as np, cv2, pymupdf

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = ROOT / 'logos'

LOGOS = [
    dict(nombre='Boleta_Concentracion_Civica_San_Juan_1916',
         pdf='_local/mas1916/apym/19-p-1916.pdf', pag=40, caja=(3030, 960, 3820, 1620),
         umbral=120, mota=60, cierre=0, borrar=[(60, 290, 108, 490)]),   # motas a la izquierda del mástil
    dict(nombre='Boleta_Partido_Democrata_Cordoba_1919',
         pdf='_local/boletas_hcdn/167-ov-1919.pdf', pag=26, caja=(330, 240, 1430, 1160),
         umbral=150, mota=150, cierre=9, borrar=[(228, 150, 286, 470)]),   # manchas dentro del ojo de la P
]


def pagina(pdf, pag, dpi=600):
    p = pymupdf.open(ROOT / pdf)[pag - 1]
    pix = p.get_pixmap(dpi=dpi)
    return np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, pix.n)[:, :, :3].copy()


def tinta(rgb, umbral):
    gris = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    r, g, b = [rgb[:, :, i].astype(int) for i in range(3)]
    violeta = (b > g + 12) & (r > g + 5)          # sello de la Junta
    return (gris < umbral) & ~violeta


def limpiar(m, mota, cierre):
    m = m.astype(np.uint8)
    if cierre:   # las letras del PD vienen moteadas por el entintado: se cierran sus huecos chicos
        k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (cierre, cierre))
        m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, k)
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    keep = np.zeros(n, bool); keep[1:] = st[1:, cv2.CC_STAT_AREA] >= mota
    m = keep[lab].astype(np.uint8)
    if cierre:   # huecos interiores chicos (motas claras dentro de las letras)
        inv = 1 - m
        n, lab, st, _ = cv2.connectedComponentsWithStats(inv, 4)
        for i in range(1, n):
            x, y, w, h, a = st[i]
            if a < 400 and x > 0 and y > 0 and x + w < m.shape[1] and y + h < m.shape[0]:
                m[lab == i] = 1
    return m


def svg(m, eps=1.2, k=4):
    """Contorno de la tinta. Se agranda k veces con suavizado antes de trazar: si no, los trazos
    finos (la driza y el rayado de la bandera) quedan con ancho cero y salen huecos."""
    ys, xs = np.nonzero(m)
    x0, y0, x1, y1 = xs.min() - 4, ys.min() - 4, xs.max() + 5, ys.max() + 5
    m = m[y0:y1, x0:x1]
    big = cv2.resize(m.astype(np.float32), None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
    big = (cv2.GaussianBlur(big, (0, 0), k * 0.5) > 0.5).astype(np.uint8)
    cs, _ = cv2.findContours(big, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    d = []
    for c in cs:
        c = cv2.approxPolyDP(c, eps, True)[:, 0, :]
        if len(c) < 3:
            continue
        d.append('M' + ' '.join(f'{x / k:g},{y / k:g}' for x, y in c) + 'Z')
    h, w = m.shape
    small = cv2.resize(big, (w, h), interpolation=cv2.INTER_AREA)
    return small, (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
                   f'<path fill="#000" fill-rule="evenodd" d="{"".join(d)}"/></svg>\n')

for L in LOGOS:
    x0, y0, x1, y1 = L['caja']
    rgb = pagina(L['pdf'], L['pag'])[y0:y1, x0:x1]
    t = tinta(rgb, L['umbral'])
    for a, b, c, d in L.get('borrar', []):   # cajas en coordenadas del recorte
        t[b:d, a:c] = False
    m = limpiar(t, L['mota'], L['cierre'])
    m, s = svg(m)
    (OUT / (L['nombre'] + '.svg')).write_text(s, encoding='utf-8')
    rgba = np.zeros(m.shape + (4,), np.uint8); rgba[..., 3] = m * 255
    cv2.imwrite(str(OUT / (L['nombre'] + '.png')), rgba)
    print(L['nombre'], m.shape[1], 'x', m.shape[0], 'ar', round(m.shape[1] / m.shape[0], 3), len(s) // 1024, 'KB')


# --- Bandera de Concentración Cívica en color ---------------------------------------------------
# Coordenadas en el recorte ya ajustado (686 x 610): líneas del marco medidas sobre la máscara
# (arriba 26-36, entre franjas 119-126 y 223-231, abajo 319-325; borde derecho 666-679;
# mástil 82-93 y 116-123, ondas de la tela hasta x ~150).
CELESTE = '#74acdf'
m = (cv2.imread(str(OUT / 'Boleta_Concentracion_Civica_San_Juan_1916.png'), cv2.IMREAD_UNCHANGED)[..., 3] > 127).astype(np.uint8)
h, w = m.shape
borra = m.copy()
for y0, y1 in ((38, 118), (233, 318)):          # el rayado (tinta dentro de las franjas)
    borra[y0:y1, 152:665] = 0


def trazo(mask, k=4, eps=1.2):
    """Como svg() pero sin recortar: devuelve el atributo d en las coordenadas de la máscara."""
    big = cv2.resize(mask.astype(np.float32), None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
    big = (cv2.GaussianBlur(big, (0, 0), k * 0.5) > 0.5).astype(np.uint8)
    cs, _ = cv2.findContours(big, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    return ''.join('M' + ' '.join(f'{x / k:g},{y / k:g}' for x, y in c) + 'Z'
                   for c in (cv2.approxPolyDP(c, eps, True)[:, 0, :] for c in cs) if len(c) >= 3)


# Fondo según el dibujo de la boleta: las franjas de arriba y abajo (las rayadas), celeste; la del medio,
# el mástil, blanco; las ondas de la tela enrollada en el mástil (sin rayado en la boleta), el lazo de
# la driza y el resto, transparentes (pedido del usuario). Cada franja es lo que no es tinta dentro de su caja y conectado con
# su centro (la caja cierra las rendijas del marco por donde se escaparía el relleno).
def region(x0, y0, x1, y1, semilla):
    caja = np.zeros_like(m); caja[y0:y1, x0:x1] = 1
    libre = ((1 - borra) & caja).astype(np.uint8)
    n, lab, _, _ = cv2.connectedComponentsWithStats(libre, 4)
    return (lab == lab[semilla[1], semilla[0]]).astype(np.uint8)


cel = region(120, 33, 668, 121, (400, 80)) | region(120, 228, 668, 322, (400, 275))
bla = region(120, 120, 668, 229, (400, 175))
# Mástil: la franja entre sus dos líneas, que están inclinadas (interior 93-112 en y=100 y 105-124 en y=520).
# No se puede tomar como hueco porque la tinta del mástil tiene rendijas por las que se escapa el relleno.
for yy in range(18, 596):
    xl = int(round(93 + (yy - 100) * 12 / 420)); xr = int(round(112 + (yy - 100) * 12 / 420))
    bla[yy, xl:xr + 1] = 1
cel[bla == 1] = 0
dil = lambda q: cv2.dilate(q, np.ones((5, 5), np.uint8))   # se meten bajo la tinta: sin rendijas
fondo = (f'<path fill="{CELESTE}" d="{trazo(dil(cel))}"/>'
         f'<path fill="#fff" d="{trazo(dil(bla))}"/>')
d = trazo(borra)
(OUT / 'Boleta_Concentracion_Civica_San_Juan_1916_color.svg').write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{fondo}'
    f'<path fill="#000" fill-rule="evenodd" d="{d}"/></svg>\n', encoding='utf-8')
print('Boleta_Concentracion_Civica_San_Juan_1916_color.svg')

# El «P. D.» en blanco, para la barra azul del PDP en la leyenda (en negro no se lee)
pd = (OUT / 'Boleta_Partido_Democrata_Cordoba_1919.svg').read_text(encoding='utf-8')
(OUT / 'Boleta_Partido_Democrata_Cordoba_1919_blanco.svg').write_text(pd.replace('fill="#000"', 'fill="#fff"'), encoding='utf-8')
