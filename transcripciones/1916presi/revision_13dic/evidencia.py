"""Arma una copia local autocontenida con PyMuPDF y Pillow, sin tocar los atlas."""
from pathlib import Path
from base64 import b64encode
from io import BytesIO
from html import escape
import pymupdf as pdf
from PIL import Image, ImageOps

base = Path(__file__).resolve().parents[3] / "_local" / "mas1916"
html = ["""<!doctype html><html lang="es"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Escrutinio de 1916 · Cinco distritos</title>
<style>
body{background:#f7f4ed;color:#1c2834;font:18px/1.55 system-ui;margin:auto;max-width:970px;padding:3vw}
h1,h2{font: bold 2.1em/1.14 Georgia,serif;margin:.6em 0}
h2{font-size:1.5em;border-top:2px solid #374657;padding-top:.8em}
summary,a{cursor:pointer;color:#164b77}summary{padding:9px 0}img{display:block;width:100%;height:auto;margin:10px auto}
p{max-width:78ch}small{letter-spacing:.08em;color:#87392b;font-weight:bold}
details{border-bottom:1px solid #cec9bc}a{margin-right:1em}
</style><small>ARGENTINA · 2 DE ABRIL DE 1916</small><h1>El escrutinio de cinco distritos</h1>
<p>Actas y recortes para cotejar los votos de electores de presidente y vice. Las cifras personales no se suman. Abrí cada referencia para ver el documento.</p>
<nav><a href="#nuevos">Nuevos parciales</a><a href="#sde">Santiago</a><a href="#sal">Salta</a><a href="#sl">San Luis</a><a href="#sj">San Juan</a><a href="#cba">Córdoba</a></nav>"""]


def titulo(id_, titulo, nota):
    html.append(f'<h2 id="{id_}">{titulo}</h2><p>{nota}</p>')


def foto(im, leyenda, abierta=False):
    buf = BytesIO()
    im.convert("L").save(buf, "JPEG", quality=91)
    data = b64encode(buf.getvalue()).decode()
    html.append(f'<details {"open" if abierta else ""}><summary>{escape(leyenda)}</summary>'
                f'<img alt="{escape(leyenda)}" src="data:image/jpeg;base64,{data}"></details>')


def paginas(archivo, nums, primera=False):
    with pdf.open(base / archivo) as doc:
        for n in nums:
            p = doc[n-1]
            pix = p.get_pixmap(matrix=pdf.Matrix(1550/p.rect.width, 1550/p.rect.width), colorspace=pdf.csGRAY)
            im = Image.frombytes("L", (pix.width, pix.height), pix.samples)
            foto(ImageOps.autocontrast(im, cutoff=1), f"{Path(archivo).name} · página PDF {n}", primera and n == nums[0])


def prensa(dia, hoja, ancho, coords, rotulo):
    with Image.open(base / f"191604{dia:02}_{hoja}.jpg") as im:
        foto(im.crop(tuple(round(x * im.width / ancho) for x in coords)), rotulo)


def corte_pdf(archivo, pagina, ancho, caja, texto):
    with pdf.open(base / archivo) as doc:
        p = doc[pagina-1]
        f = p.rect.width / ancho
        escala = 640 / ((caja[2] - caja[0]) * f)
        pix = p.get_pixmap(matrix=pdf.Matrix(escala, escala), colorspace=pdf.csGRAY,
                           clip=pdf.Rect(*(x*f for x in caja)))
        foto(ImageOps.autocontrast(Image.frombytes("L", (pix.width,pix.height),pix.samples),cutoff=1),texto)


def rosario(dia, pagina, caja, texto):
    corte_pdf(f"../provinciales1916/lareaccion/LaReaccion191604{dia:02}.pdf", pagina, 490, caja,
              f"La Reacción · {dia} de abril, p. {pagina} · " + texto)


def nacion(dia, pagina, caja, texto):
    with Image.open(base / f"../crl1916/LN/LN_1916-04-{dia:02}_p{pagina:04}.tif") as im:
        foto(im.crop(tuple(round(x*im.width/1150) for x in caja)),f"La Nación · {dia} de abril, p. {pagina} · " + texto)


titulo("nuevos","Tres parciales para los huecos del atlas","Cada fila representa una parte del departamento. En San Luis se restaron acumulados. Los dos resultados puntanos dejan sin cifra al socialismo. En Santiago se leen las cuatro listas en un solo despacho.")
html.append("""<div style="overflow:auto"><table style="text-align:right;width:100%;white-space:nowrap;border-spacing:12px 5px">
<tr><th style="text-align:left">Zona cubierta</th><th>UCR</th><th>Popular / UD</th><th>Dem. / PDP</th><th>PS</th></tr>
<tr><td style="text-align:left">Centro de Santiago</td><td>1.798</td><td>818</td><td>141</td><td>163</td></tr>
<tr><td style="text-align:left">Pringles, primera tanda</td><td>250</td><td>119</td><td>281</td><td>—</td></tr>
<tr><td style="text-align:left">Pedernera, tramo del 7</td><td>300</td><td>335</td><td>434</td><td>—</td></tr>
</table></div>""")
prensa(9,11,724,(10,718,117,887),"Capital de Santiago · La Prensa, 9 de abril, p. 12 · 19.54 y 22.06")
rosario(9,9,(205,288,266,359),"Santiago, corte anterior")
nacion(9,13,(0,529,173,650),"Santiago, ya incluye Aguirre y Atamisqui")
html.append("<h3>Pringles</h3><p>Al corte de las 19.15 se le resta el cierre de Capital publicado por La Vanguardia. Las 20 mesas urbanas más la tanda de Balde a Paso del Rey permiten controlar la resta.</p>")
prensa(7,11,1032,(157,843,317,1088),"La Prensa · 7 de abril, p. 12 · de 27 a 31 mesas")
nacion(7,9,(808,610,976,985),"orden de recuento de Capital, Pringles y Mercedes")
rosario(7,5,(379,209,445,316),"Capital, 20 mesas y cierre")
for dia,caja,ley in [(6,(499,216,634,298),"20 mesas urbanas según el cotejo con La Reacción"),
                     (7,(498,407,625,537),"cierre de Capital"),(8,(493,389,621,512),"Balde a Paso del Rey")]:
    corte_pdf("../lv1916/LV-Abril-1916.pdf",8*dia-2,740,caja,f"La Vanguardia · {dia} de abril, p. 2 · {ley}")
html.append("<h3>General Pedernera</h3><p>La Reacción permite restar el corte con la segunda mesa de Paso del Rey ya escrutada del cierre de esa noche. Dentro de ese tramo, La Prensa da dos acumulados que aíslan Buena Esperanza.</p>")
rosario(8,8,(124,136,184,187),"ya se escrutó Paso del Rey y se siguió con Mercedes")
rosario(9,9,(261,327,322,449),"cierre de la noche anterior y conflicto en Renca")
nacion(8,11,(0,24,171,430),"orden de recuento hasta Buena Esperanza")
prensa(8,5,1028,(1,402,156,711),"La Prensa · 8 de abril, p. 6 · de 59 a 63 mesas")
nacion(9,12,(164,900,344,1070),"Nueva Galia, Fortuna y el tramo mixto posterior")
prensa(9,11,724,(113,672,217,850),"La Prensa · 9 de abril, p. 12 · cortes del día 8")
titulo("sde","Santiago del Estero · Acta 88","El 20 de abril la Junta proclamó diez radicales y cuatro demócratas. El radical menos votado obtuvo 15.100 votos y el demócrata más votado 15.096. Los máximos son 15.102 y 15.096. El acta también incluye al PDP y al PS.")
paginas("7-d-1916.pdf",[11,12,13,7,8,9,10,14],True)
prensa(7,11,1032,(308,890,457,1029),"La Prensa · 7 de abril, p. 12 · primeras siete mesas de la capital")
titulo("sal","Salta · Una mesa recuperada","El acta del 1 de mayo identifica el colegio 11, mesa 5 de Rivadavia. Cada uno de los ocho candidatos a elector que figuran obtuvo 82 votos. La Poma tuvo dos mesas. En la primera se distinguieron nueve sobres comunes de color.")
paginas("../congreso1916/58-d-1916.pdf",[11,12,13,15,42,44,45,46],True)
paginas("601.pdf",[2])
titulo("sl","San Luis · De 27 a 31 mesas","Al terminar Capital, La Prensa da 625 radicales y La Vanguardia 715. La diferencia altera el cálculo del parcial de Pringles. El acta del 23 de abril reúne ambas jornadas.")
prensa(7,11,1032,(160,850,317,1087),"La Prensa · 7 de abril, p. 12 · dos cortes")
with Image.open(base / "../crl1916/crops/ln-8a11/ln19160408_p11_sl_parciales.png") as im:
    foto(im.crop((0,0,im.width,740)),"La Nación · 8 de abril, p. 11 · Mercedes")
paginas("../exp1916/27-d-1916.pdf",[5,6,8])
titulo("sj","San Juan · Angaco Norte","El relato da ventaja radical. La resta entre los acumulados impresos apunta en sentido contrario. El expediente enumera los colegios y la complementaria de Alto de Sierra.")
prensa(7,11,1032,(455,1184,605,1390),"La Prensa · 7 de abril, p. 12")
prensa(8,5,1028,(155,220,302,488),"La Prensa · 8 de abril, p. 6")
paginas("53-d-1916.pdf",[5,6,7,8,9,10])
titulo("cba","Córdoba · El libro de escrutinio","La página 5 identifica el libro con el resultado por mesa. La copia digital contiene el acta general. El libro mencionado no figura en las seis páginas del PDF.")
paginas("../exp1916/36-d-1916.pdf",[5,6])
html.append("</html>")
(base/"evidencia.html").write_text("\n".join(html), encoding="utf8")
