"""Hojas de contacto para verificar presencia de anexos, no para transcribir cifras."""
from pathlib import Path
import pymupdf
from PIL import Image, ImageDraw
BASE=Path(__file__).resolve().parent
dest=BASE/'revision'/'comparables'
dest.mkdir(parents=True,exist_ok=True)
ids=['1-aa-1937','43-aa-1937','54-aa-1937','51-aa-1938','52-aa-1938','53-aa-1938','54-aa-1938',
     '20-aa-1939','7-aa-1941','69-aa-1941',
     '23-ov-1936','25-ov-1936','30-ov-1936','38-ov-1936','39-ov-1936','40-ov-1936','28-ov-1936','33-ov-1936']
for ident in ids:
    archivo=BASE/'expedientes_hcdn'/f'{ident}.pdf'
    if not archivo.exists():
        continue
    with pymupdf.open(archivo) as doc:
        for ini in range(0,len(doc),8):
            out=dest/f'{ident}_{ini+1}.jpg'
            if out.exists():
                continue
            hojas=list(range(ini,min(len(doc),ini+8)))
            lienzo=Image.new('RGB',(1600,1100*((len(hojas)+3)//4)),'#dddddd')
            draw=ImageDraw.Draw(lienzo)
            for k,n in enumerate(hojas):
                pix=doc[n].get_pixmap(matrix=pymupdf.Matrix(1,1),alpha=False)
                im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
                im.thumbnail((395,1055))
                x=(k%4)*400; y=(k//4)*1100
                lienzo.paste(im,(x,y+30))
                draw.text((x+5,y+5),f'{ident} PDF {n+1}',fill='black')
            lienzo.save(out,quality=90)
            print(out.name)
