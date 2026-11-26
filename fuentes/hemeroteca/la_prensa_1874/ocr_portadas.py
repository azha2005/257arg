from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import os, subprocess, tempfile
import pymupdf
root=Path(__file__).resolve().parent
out=root/'ocr_portadas'
out.mkdir(exist_ok=True)
os.environ['OMP_THREAD_LIMIT']='1'
def leer(pdf):
    dest=out/f'{pdf.stem}_p01.txt'
    if dest.exists() and dest.stat().st_size:return
    with tempfile.TemporaryDirectory() as tmp, pymupdf.open(pdf) as doc:
        png=Path(tmp)/'p.png'
        doc[0].get_pixmap(dpi=95,colorspace=pymupdf.csGRAY).save(str(png))
        r=subprocess.run(['tesseract',str(png),'stdout','-l','eng','--psm','11'],check=True,capture_output=True)
        dest.write_bytes(r.stdout)
    print(pdf.stem,flush=True)
with ThreadPoolExecutor(max_workers=4) as pool:
    list(pool.map(leer,sorted(root.glob('*.pdf'),key=lambda p:(p.stem[:8] not in {'18740414','18740415','18740416','18740417','18740517','18740807'},p.name))))

