"""Tarjeta social (og:image, 1200x630) e imágenes del post del editor uninominal (24-nov-2026).
    python analisis/uninominal/editor_local/portada.py
Abre el editor empaquetado (outputs/editor_uninominal) con Playwright y el Chrome del sistema. El mapa
de la tarjeta es una exportación real del editor: CABA + Buenos Aires con el plan de la base,
coloreado por margen en Diputados 2025 y recortado al AMBA. Las cifras salen de la página.
Salidas en analisis/uninominal/editor_local/: portada.png (se publica en la raíz del editor) e
img/post_editor_*.png para el hilo."""
import io
import os

from PIL import Image
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
# Carpeta del editor empaquetado: por defecto outputs/editor_uninominal; EDITOR_257 apunta a otra
# (por ejemplo, un clon de azha2005/editor257 con la versión publicada).
PAGE = "file:///" + os.path.join(os.environ.get("EDITOR_257", os.path.join(ROOT, "outputs", "editor_uninominal")),
                                 "index.html").replace(os.sep, "/")
IMG = os.path.join(HERE, "img")

ESPERAR = "() => typeof plan !== 'undefined' && plan && !switching && document.fonts.status === 'loaded'"

# Exporta el plan abierto y recorta el SVG alrededor de CABA (factor = cuántas veces el tamaño de CABA).
RECORTE = r"""
([size, factor]) => {
  const svg = exportarPlan({plan, map, fill: exportFill(), size});
  const scale = size / Math.max(plan.base.ancho, plan.base.alto);
  const caba = plan.base.miembros.find(m => m.id === "01");
  let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
  for (let i = caba.desde; i < caba.hasta; i++) {
    const b = map.bounds[i];
    x0 = Math.min(x0, b[0]); y0 = Math.min(y0, b[1]); x1 = Math.max(x1, b[2]); y1 = Math.max(y1, b[3]);
  }
  const cx = (x0 + x1) / 2 * scale, cy = (y0 + y1) / 2 * scale;
  const side = Math.max(x1 - x0, y1 - y0) * scale * factor;
  const box = [cx - side * .55, cy - side / 2, side, side];
  // El recorte agranda el trazo y los números de la exportación entera: se reescalan para que en la
  // tarjeta (630 px de alto) el borde mida 1 px, el relleno no deje costuras y el número no pase de 18 px.
  const px = side / 630;
  const doc = new DOMParser().parseFromString(svg, "image/svg+xml");
  const root = doc.documentElement;
  root.setAttribute("viewBox", box.map(v => v.toFixed(1)).join(" "));
  root.setAttribute("width", "1000");
  root.setAttribute("height", "1000");
  doc.getElementById("boundaries").setAttribute("stroke-width", (1 * px).toFixed(2));
  doc.querySelectorAll("#districts path").forEach(path => path.setAttribute("stroke-width", (.6 * px).toFixed(2)));
  const labels = doc.getElementById("labels");
  const top = 18 * px, floor = 4.5 * px;
  labels.setAttribute("font-size", top.toFixed(1));
  labels.querySelectorAll("text").forEach(text => {
    const own = Number(text.getAttribute("font-size") ?? Infinity);
    const x = Number(text.getAttribute("x")), y = Number(text.getAttribute("y"));
    const margin = 12 * px;
    const inside = x > box[0] + margin && x < box[0] + box[2] - margin && y > box[1] + margin && y < box[1] + box[3] - margin;
    if (!inside) { text.remove(); return; }
    text.setAttribute("font-size", Math.max(floor, Math.min(own, top)).toFixed(1));
  });
  const cropped = new XMLSerializer().serializeToString(doc);
  const ganadores = [...document.querySelectorAll("#seat-summary span")].map(s => s.textContent);
  return {svg: cropped, ganadores, distritos: plan.base.bancas, unidades: plan.units.length};
}
"""

TARJETA = r"""
([svg, w, h]) => {
  const ink = 'oklch(16% 0 0)', mut = 'oklch(44% 0 0)', fondo = 'oklch(99.5% 0.003 100)',
        regla = 'oklch(89% 0.004 100)', acento = 'oklch(50% 0.095 188)';
  const url = URL.createObjectURL(new Blob([svg], {type: 'image/svg+xml'}));
  document.body.innerHTML = `
  <div id="tarjeta" style="position:fixed;inset:0;width:${w}px;height:${h}px;background:${fondo};color:${ink};
       display:grid;grid-template-columns:${h}px 1fr;font-family:Epilogue,system-ui,sans-serif;overflow:hidden">
    <div style="background:#101213;display:flex;align-items:center;justify-content:center">
      <img src="${url}" style="width:${h}px;height:${h}px;display:block">
    </div>
    <div style="display:flex;flex-direction:column;justify-content:center;gap:16px;padding:40px 52px 40px 46px">
      <div style="font-size:16px;font-weight:600;letter-spacing:.07em;text-transform:uppercase;color:${acento}">Distrito 257 · editor</div>
      <div style="font-size:52px;font-weight:700;letter-spacing:-.04em;line-height:.98">Dibujá tus propios distritos uninominales</div>
      <div style="font-size:19px;line-height:1.38;color:${mut}">Radios censales o circuitos de las 24 jurisdicciones, con población del censo 2022 y votos de 2023 y 2025.</div>
      <ul style="margin:6px 0 0;padding:14px 0 0;border-top:1px solid ${regla};list-style:none;display:grid;gap:7px;font-size:18px;line-height:1.25">
        <li>Repartos Bignone o propios, y la cantidad de distritos que quieras</li>
        <li>Uní provincias o armá tu propio AMBA</li>
        <li>Exportá el mapa en SVG o PNG</li>
      </ul>
      <div style="font-size:18px;font-weight:600;margin-top:4px">azha2005.github.io/editor257</div>
    </div>
  </div>`;
  document.documentElement.style.overflow = 'hidden';
  return new Promise(resolve => { const img = document.querySelector('#tarjeta img'); img.decode().then(resolve, resolve); });
}
"""


def abrir(pg, fragmento, w, h, tema="light"):
    pg.set_viewport_size({"width": w, "height": h})
    pg.emulate_media(color_scheme=tema)
    pg.goto("about:blank")
    pg.goto(PAGE + fragmento)
    pg.wait_for_function(ESPERAR, timeout=60000)
    pg.wait_for_timeout(800)


def captura(pg, w, h):
    return Image.open(io.BytesIO(pg.screenshot(clip={"x": 0, "y": 0, "width": w, "height": h}))).convert("RGB")


def main():
    os.makedirs(IMG, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        pg = browser.new_page(device_scale_factor=2)
        pg.add_init_script("try { localStorage.clear(); } catch {}")

        # Tarjeta: exportación del AMBA a la izquierda, texto a la derecha.
        abrir(pg, "#provincia=01%2B02&unidad=radios&eleccion=25&vista=lean&estimacion=geo", 1200, 630)
        datos = pg.evaluate(RECORTE, [2400, 6])
        print("unión CABA + Buenos Aires:", datos["distritos"], "distritos,", datos["unidades"], "radios;",
              " / ".join(datos["ganadores"]))
        pg.evaluate(TARJETA, [datos["svg"], 1200, 630])
        pg.wait_for_timeout(500)
        captura(pg, 1200, 630).resize((1200, 630), Image.LANCZOS).save(os.path.join(HERE, "portada.png"), optimize=True)

        # Imagen 1 del hilo: el editor abierto en el AMBA, tema oscuro, acercado al conurbano.
        abrir(pg, "#provincia=01%2B02&unidad=radios&eleccion=25&vista=lean&estimacion=geo", 1440, 900, "dark")
        pg.evaluate("""() => {
          const caba = plan.base.miembros.find(m => m.id === "01");
          const r = map.canvas.getBoundingClientRect();
          let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
          for (let i = caba.desde; i < caba.hasta; i++) { const b = map.bounds[i];
            x0 = Math.min(x0, b[0]); y0 = Math.min(y0, b[1]); x1 = Math.max(x1, b[2]); y1 = Math.max(y1, b[3]); }
          const z = Math.min(r.width, r.height) / (Math.max(x1 - x0, y1 - y0) * 4.2);
          chooseDistrict(plan.base.bancas);   // el resaltado del distrito activo queda fuera de cuadro
          map.camera = {x: r.width / 2 - (x0 + x1) / 2 * z, y: r.height / 2 - (y0 + y1) / 2 * z, z};
          map.request();
        }""")
        pg.wait_for_timeout(900)
        captura(pg, 1440, 900).save(os.path.join(IMG, "post_editor_amba.png"), optimize=True)

        # Imagen 2 del hilo: exportación de CABA (15 distritos, margen en Diputados 2025), estilo redistritador.
        abrir(pg, "#provincia=01&unidad=radios&eleccion=25&vista=lean&estimacion=geo", 1200, 1200)
        svg = pg.evaluate("() => exportarPlan({plan, map, fill: exportFill(), size: 1600})")
        pg.evaluate("""(svg) => {
          const url = URL.createObjectURL(new Blob([svg], {type: 'image/svg+xml'}));
          document.body.innerHTML = `<div style="position:fixed;inset:0;background:#101213;display:flex;align-items:center;justify-content:center">
            <img src="${url}" style="max-width:96%;max-height:96%"></div>`;
          return document.querySelector('img').decode();
        }""", svg)
        pg.wait_for_timeout(400)
        captura(pg, 1200, 1200).save(os.path.join(IMG, "post_editor_caba.png"), optimize=True)

        # Imagen 3 del hilo: «Armá tu propio AMBA», con CABA y los radios a menos de 25 km de su centro
        # como provincia 1 (un ejemplo, no una propuesta). Las bancas salen de la tabla de la página.
        abrir(pg, "#provincia=01%2B02&unidad=radios&eleccion=25&vista=assignment&estimacion=geo&armar=provincias", 1440, 900)
        ejemplo = pg.evaluate("""() => {
          const caba = plan.base.miembros.find(m => m.id === "01"), b = map.bounds;
          let cx = 0, cy = 0;
          for (let i = caba.desde; i < caba.hasta; i++) { cx += (b[i][0] + b[i][2]) / 2; cy += (b[i][1] + b[i][3]) / 2; }
          const n = caba.hasta - caba.desde; cx /= n; cy /= n;
          const radio = 25000 / plan.base.escala, sumar = [];
          plan.units.forEach((_, i) => {
            if (i >= caba.desde && i < caba.hasta) return;
            if (Math.hypot((b[i][0] + b[i][2]) / 2 - cx, (b[i][1] + b[i][3]) / 2 - cy) < radio) sumar.push(i);
          });
          plan.begin(); plan.paint(sumar, 1); plan.end();
          chooseDistrict(1); paintRows(); paintSummary(); paintApportion();
          const r = map.canvas.getBoundingClientRect(), z = Math.min(r.width, r.height) / (radio * 3.2);
          map.camera = {x: r.width / 2 - cx * z, y: r.height / 2 - cy * z, z}; map.request();
          return [...document.querySelectorAll("#districts tr")].slice(0, 2)
            .map(tr => [...tr.cells].map(td => td.textContent.replace("Bloq.", "").trim()));
        }""")
        print("ejemplo AMBA a 25 km:", ejemplo)
        pg.wait_for_timeout(900)
        captura(pg, 1440, 900).save(os.path.join(IMG, "post_editor_provincias.png"), optimize=True)
        browser.close()
    print("portada.png e img/post_editor_*.png listos")


if __name__ == "__main__":
    main()
