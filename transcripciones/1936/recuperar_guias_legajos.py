"""Recupera dos publicaciones oficiales observadas; no prueba rutas ni reintenta bloqueos."""
import datetime as dt
import hashlib
import json
import time
import requests
import pymupdf
from descargar_hcdn import BASE, UA, JOURNAL, ESTADO, registrar, ahora, pausa

fuentes={
 'guia_archivos_congreso_2025.pdf':'https://digitales.bcn.gob.ar/files/textos/ArchivosdelCongreso2025.pdf',
 'guillot_indice_intervenciones.pdf':'https://www4.hcdn.gob.ar/intervenciones/IE_112%20Intervenciones%20Guillot/Intervenciones-diputado-Guillot.pdf',
}
for nombre,url in fuentes.items():
    destino=BASE/'expedientes_hcdn'/nombre
    if destino.exists():
        continue
    if ESTADO.exists() and json.loads(ESTADO.read_text(encoding='utf-8')).get('pausado'):
        raise RuntimeError('Pausa persistente activa; no se hacen pedidos.')
    historial=[json.loads(s) for s in JOURNAL.read_text(encoding='utf-8').splitlines()]
    ultima=max(dt.datetime.fromisoformat(r['fecha_utc']).timestamp() for r in historial)
    time.sleep(max(0,ultima+12-time.time()))
    reg={'id':'guia:'+nombre,'url':url,'fecha_utc':ahora(),'user_agent':UA}
    try:
        r=requests.get(url,headers={'User-Agent':UA},timeout=(20,90),allow_redirects=False)
        reg['http_status']=r.status_code
        if r.status_code!=200:
            reg['estado']='detenido sin reintentos'
            registrar(reg)
            pausa(reg['estado'],r.status_code,r.headers.get('Retry-After'))
            break
        if not r.content.startswith(b'%PDF-'):
            raise ValueError('No es PDF')
        with pymupdf.open(stream=r.content,filetype='pdf') as doc:
            paginas=len(doc)
        destino.write_bytes(r.content)
        reg.update(estado='descargado y PDF validado',paginas=paginas,bytes=len(r.content),sha256=hashlib.sha256(r.content).hexdigest(),archivo=str(destino.relative_to(BASE)))
        registrar(reg)
        print(nombre,paginas,'páginas',len(r.content),'bytes',flush=True)
    except (requests.RequestException,ValueError) as e:
        reg.update(estado='error; detenido sin reintento',detalle=str(e))
        registrar(reg)
        pausa(reg['estado'],'error')
        break

archivo=BASE/'expedientes_hcdn'/'guillot_indice_intervenciones.pdf'
if archivo.exists():
    with pymupdf.open(archivo) as doc:
        enlaces=[dict(pagina_pdf=n+1,**l) for n,p in enumerate(doc) for l in p.get_links() if '1936' in str(l)]
    (BASE/'enlaces_guillot_1936.json').write_text(json.dumps(enlaces,default=list,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('Enlaces a 1936:',len(enlaces),flush=True)
