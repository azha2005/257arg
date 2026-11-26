"""GIF año por año del póster de votantes de la campaña de Buenos Aires, 1815-1860 (pedido del usuario, 26-nov-2026).

Captura cada modo del póster (atlas_ba1815_1860.html, uno por año) con Edge sin cabeza y los junta en un GIF. Correr después del
build:
    python mapas/mapaBA1815_1860/gif_ba1815_1860.py
"""
import json
import subprocess
import tempfile
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
EDGE = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
HTML = HERE / 'atlas_ba1815_1860.html'
ANIOS = json.loads((HERE / 'CONTROL_ba1815_1860.json').read_text(encoding='utf-8'))['anios']
ANCHO = 960          # el póster mide 1920 de ancho: el GIF va a la mitad
ALTO_POSTER = 1649   # alto útil del póster (sin la barra de abajo)

cuadros = []
with tempfile.TemporaryDirectory() as tmp:
    for a in ANIOS:
        png = Path(tmp) / f'{a}.png'
        subprocess.run([EDGE, '--headless=new', '--hide-scrollbars', '--window-size=1920,1700', '--virtual-time-budget=6000',
                        f'--screenshot={png}', HTML.as_uri() + f'#bare-white-m-y{a}'], check=True, capture_output=True)
        im = Image.open(png).convert('RGB').crop((0, 0, 1920, ALTO_POSTER))
        cuadros.append(im.resize((ANCHO, round(ALTO_POSTER * ANCHO / 1920)), Image.LANCZOS))
# paleta propia de cada cuadro (una común corría el celeste de la caja del año y los grises)
q = [c.quantize(colors=256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE) for c in cuadros]
dur = [1400] * len(q)
dur[-1] = 3000       # el último año queda más tiempo antes de volver a empezar
out = HERE / 'votantes_campana_1815_1860.gif'
q[0].save(out, save_all=True, append_images=q[1:], duration=dur, loop=0, optimize=True)
print(out, len(q), 'cuadros', round(out.stat().st_size / 1024), 'KB')
