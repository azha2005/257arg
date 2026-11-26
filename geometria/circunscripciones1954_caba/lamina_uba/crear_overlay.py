"""Cotejo visual, sin asignación de números oficiales ni cambios al SHP."""
from pathlib import Path
import base64, json
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import shapely
from shapely.geometry import box
from shapely.ops import unary_union
from scipy.ndimage import distance_transform_edt

D = Path(__file__).resolve().parent
gray = cv2.imread(str(D.parent/'fuente_aportada.png'), 0)[120:225,130:249]
white = (gray>190).astype('uint8')
n,labels,stats,centers=cv2.connectedComponentsWithStats(white,connectivity=4)
chosen=sorted([i for i in range(1,n) if stats[i,4]>=100 and stats[i,0]>0 and stats[i,1]>0 and stats[i,0]+stats[i,2]<119 and stats[i,1]+stats[i,3]<105],key=lambda i:(centers[i,1],centers[i,0]))
assert len(chosen)==14
seed=np.zeros_like(labels,dtype='int16')
for j,i in enumerate(chosen,1):seed[labels==i]=j
contours,_=cv2.findContours(1-white,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
mask=np.zeros_like(white);cv2.drawContours(mask,[max(contours,key=cv2.contourArea)],-1,1,cv2.FILLED)
_,nearest=distance_transform_edt(seed==0,return_indices=True)
partition=seed[tuple(nearest)]*mask
regions=[]
for j in range(1,15):
    rect=[]
    for y in range(105):
        edges=np.flatnonzero(np.diff(np.r_[0,(partition[y]==j).astype('int8'),0]))
        rect.extend(box(a,y,b,y+1) for a,b in zip(edges[::2],edges[1::2]))
    regions.append(unary_union(rect))
regions=list(shapely.coverage_simplify(regions,2,simplify_boundary=False))
font=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',24)
small=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',22)
base=Image.new('RGBA',(1190,1050),'white');draw=ImageDraw.Draw(base)
positions=[]
for j,g in enumerate(regions,1):
    for poly in [g] if g.geom_type=='Polygon' else g.geoms:
        draw.line([(round(x*10),round(y*10)) for x,y in poly.exterior.coords],fill='#087ca7',width=3)
    p=g.representative_point();positions.append([round(p.x*10),round(p.y*10)])
base.save(D/'trazado_vector_azul.png')
uba=Image.open(D/'lamina_distritos_capitalinos_1951_1954.png').convert('L').crop((430,1500,1540,2510))
uba.save(D/'uba_1954_recorte.png')
# Referencias visuales aproximadas. Ajuste afín global, sin deformación local.
# Son puntos de control del dibujo, NO correspondencias de números oficiales.
src=np.array([[250,32],[449,35],[609,245],[545,285],[625,415],[1090,425],[435,980],[102,215]],float)
dst=np.array([[400,45],[495,45],[640,205],[555,255],[655,390],[1130,500],[430,1000],[170,285]],float)
A=np.linalg.lstsq(np.c_[src,np.ones(len(src))],dst,rcond=None)[0].T
ink=255-np.asarray(uba)
warped=cv2.warpAffine(ink,A,(1190,1050),flags=cv2.INTER_LINEAR)
layer=np.zeros((1050,1190,4),dtype='uint8');layer[:,:,:3]=[190,25,105];layer[:,:,3]=(warped*.85).astype('uint8')
overlay=Image.alpha_composite(base,Image.fromarray(layer))
def ids(im):
    dr=ImageDraw.Draw(im)
    for j,(x,y) in enumerate(positions,1):
        text=f'T{j}';bb=dr.textbbox((x,y),text,font=font,anchor='mm');dr.rectangle((bb[0]-4,bb[1]-3,bb[2]+4,bb[3]+3),fill='white');dr.text((x,y),text,font=font,fill='#006a98',anchor='mm')
ids(overlay)
sheet=Image.new('RGB',(1270,1200),'white');sheet.paste(overlay.convert('RGB'),(40,95))
dr=ImageDraw.Draw(sheet);dr.text((35,20),'Capital 1954: superposición para cotejar',font=font,fill='#111111');dr.text((35,55),'Azul: nuestro trazado e ID T1–T14. Magenta: tinta original de Derecho UBA.',font=small,fill='#333333');dr.text((35,1157),'Ajuste afín aproximado. Los desplazamientos no prueban equivalencias oficiales.',font=small,fill='#555555')
sheet.save(D/'overlay_1954_uba_trazado.png')
def uri(p):return 'data:image/png;base64,'+base64.b64encode(p.read_bytes()).decode()
payload=dict(base=uri(D/'trazado_vector_azul.png'),uba=uri(D/'uba_1954_recorte.png'),matrix=A.tolist(),positions=positions)
(D/'overlay_ajuste_inicial.json').write_text(json.dumps(dict(matrix=A.tolist(),referencias_uba=src.tolist(),referencias_trazado=dst.tolist(),advertencia='Ajuste visual aproximado; no asigna circ_of'),indent=2),encoding='utf-8')
template='''<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Cotejo Capital 1954</title>
<style>body{font:16px system-ui;margin:20px;color:#15222e;background:#f4f3ef}h1{font-size:24px;margin:0 0 8px}p{max-width:1000px}button,input,select{font:inherit}button{padding:7px 12px;cursor:pointer} .bar{display:flex;gap:12px;flex-wrap:wrap;align-items:center;margin:12px 0}label{display:flex;gap:6px;align-items:center}input[type=number]{width:74px}canvas{display:block;max-width:100%;height:auto;background:white;touch-action:none;cursor:move}details{margin:12px 0}.grid{display:flex;gap:10px;flex-wrap:wrap}.grid label{width:120px}.grid input{width:45px}.blue{color:#006a98}.pink{color:#be1969}</style>
<h1>Capital 1954: cotejar la numeración</h1><p><b class="blue">Azul: nuestro trazado, T1–T14.</b> <b class="pink">Magenta: lámina de Derecho UBA, números originales incluidos.</b> El encaje es aproximado. Arrastrá la capa UBA o ajustá los controles; no todos los límites coinciden con un único ajuste.</p>
<div class="bar"><label>UBA <input id="alpha" type="range" min="0" max="1" step=".05" value=".85"></label><label><input id="showbase" type="checkbox" checked> Trazado azul</label><label><input id="showids" type="checkbox" checked> IDs T</label><button id="blink">Alternar UBA</button><button id="reset">Restablecer</button><button id="save">Descargar PNG</button></div>
<div class="bar"><label>X <input id="x" type="number" value="0" step="5"></label><label>Y <input id="y" type="number" value="0" step="5"></label><label>Ancho % <input id="sx" type="number" value="100" step="1"></label><label>Alto % <input id="sy" type="number" value="100" step="1"></label><label>Giro ° <input id="angle" type="number" value="0" step=".5"></label></div>
<details><summary>Anotar correspondencias para probarlas (sin asignarlas al SHP)</summary><div class="grid" id="numbers"></div><div class="bar"><button id="json">Guardar notas JSON</button></div></details>
<canvas id="c" width="1190" height="1050" aria-label="Superposición del trazado con la lámina numerada"></canvas>
<p>Fuente: Sanguinetti, <i>El voto uninominal por circunscripciones y su aplicación en la Argentina</i>, Lecciones y Ensayos 46-4, última página del PDF. Las etiquetas T identifican nuestros polígonos; no son números oficiales. Los huecos del escaneo se conservan.</p>
<script>const D=PAYLOAD; const c=document.getElementById('c'),ctx=c.getContext('2d'),$=id=>document.getElementById(id);let visible=true;const b=new Image(),u=new Image();b.src=D.base;u.src=D.uba;let ink;
const ns=[];for(let i=1;i<=14;i++){const l=document.createElement('label');l.textContent='T'+i+' →';const n=document.createElement('input');n.type='number';n.min=1;n.max=14;n.setAttribute('aria-label','Número oficial propuesto para T'+i);n.oninput=render;l.append(n);$('numbers').append(l);ns.push(n)}
u.onload=()=>{const t=document.createElement('canvas');t.width=u.width;t.height=u.height;const q=t.getContext('2d');q.drawImage(u,0,0);const im=q.getImageData(0,0,t.width,t.height);for(let i=0;i<im.data.length;i+=4){const a=255-im.data[i];im.data[i]=190;im.data[i+1]=25;im.data[i+2]=105;im.data[i+3]=a}q.putImageData(im,0,0);ink=t;render()};b.onload=render;
function render(){ctx.setTransform(1,0,0,1,0,0);ctx.globalAlpha=1;ctx.fillStyle='white';ctx.fillRect(0,0,1190,1050);if($('showbase').checked&&b.complete)ctx.drawImage(b,0,0);if(ink&&visible){ctx.save();ctx.globalAlpha=+$('alpha').value;ctx.translate(595+(+$('x').value),525+(+$('y').value));ctx.rotate(+$('angle').value*Math.PI/180);ctx.scale(+$('sx').value/100,+$('sy').value/100);ctx.translate(-595,-525);const m=D.matrix;ctx.transform(m[0][0],m[1][0],m[0][1],m[1][1],m[0][2],m[1][2]);ctx.drawImage(ink,0,0);ctx.restore()}D.positions.forEach(([x,y],i)=>{const n=ns[i].value;if(!$('showids').checked&&!n)return;const text=($('showids').checked?'T'+(i+1):'')+(n?' → '+n:'');ctx.font='bold 24px Arial';const w=ctx.measureText(text).width;ctx.fillStyle='white';ctx.fillRect(x-w/2-4,y-17,w+8,31);ctx.fillStyle='#006a98';ctx.textAlign='center';ctx.fillText(text,x,y+8)})}
['alpha','x','y','sx','sy','angle','showbase','showids'].forEach(id=>$(id).oninput=render);$('blink').onclick=()=>{visible=!visible;render()};$('reset').onclick=()=>{['x','y','angle'].forEach(id=>$(id).value=0);['sx','sy'].forEach(id=>$(id).value=100);visible=true;$('alpha').value=.85;render()};
let drag=null;c.onpointerdown=e=>{drag=[e.clientX,e.clientY,+$('x').value,+$('y').value];c.setPointerCapture(e.pointerId)};c.onpointermove=e=>{if(!drag)return;const s=1190/c.getBoundingClientRect().width;$('x').value=Math.round(drag[2]+(e.clientX-drag[0])*s);$('y').value=Math.round(drag[3]+(e.clientY-drag[1])*s);render()};c.onpointerup=c.onpointercancel=()=>drag=null;
function download(url,name){const a=document.createElement('a');a.href=url;a.download=name;a.click()}$('save').onclick=()=>download(c.toDataURL('image/png'),'overlay_1954_marcado.png');$('json').onclick=()=>{const data={estado:'Propuestas del usuario, sin incorporar',correspondencias:ns.map((n,i)=>({id_trazo:i+1,circ_of_propuesto:n.value?+n.value:null})),ajuste:Object.fromEntries(['x','y','sx','sy','angle','alpha'].map(k=>[k,+$(k).value]))};const url=URL.createObjectURL(new Blob([JSON.stringify(data,null,2)],{type:'application/json'}));download(url,'notas_numeracion_1954.json');setTimeout(()=>URL.revokeObjectURL(url),1000)};
</script></html>'''
(D/'overlay_1954_interactivo.html').write_text(template.replace('PAYLOAD',json.dumps(payload)),encoding='utf-8')
print('Generados PNG, visor y parámetros de ajuste; sin modificar geometrías.')
