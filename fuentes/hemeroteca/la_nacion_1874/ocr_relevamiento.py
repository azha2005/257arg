from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import os, subprocess, tempfile
root=Path(__file__).resolve().parent
ocr=root/'ocr'
ocr.mkdir(exist_ok=True)
os.environ['OMP_THREAD_LIMIT']='1'
prior={'18740414','18740415','18740416','18740417','18740419','18740517','18740807','18740614','18740616'}
def leer(pdf):
    with tempfile.TemporaryDirectory() as temp:
        prefix=Path(temp)/'p'
        subprocess.run(['pdftoppm','-r','135','-gray','-png',str(pdf),str(prefix)],check=True)
        for i,img in enumerate(sorted(Path(temp).glob('p-*.png')),1):
            dest=ocr/f'{pdf.stem}_p{i:02}.txt'
            if not dest.exists():
                subprocess.run(['tesseract',str(img),str(dest.with_suffix('')),'-l','eng','--psm','3'],check=True,stderr=subprocess.DEVNULL)
    print(pdf.stem,flush=True)
pdfs=sorted(root.glob('*.pdf'),key=lambda p:(p.stem[:8] not in prior,p.name))
with ThreadPoolExecutor(max_workers=min(8,os.cpu_count() or 1)) as pool:
    list(pool.map(leer,pdfs))
