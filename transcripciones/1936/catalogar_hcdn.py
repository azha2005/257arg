"""Reúne búsquedas públicas de 1936 sin enumerar URLs de PDF por fuerza bruta."""
import argparse
import datetime as dt
import html
import json
import math
import re
import time
from pathlib import Path
from urllib.parse import urlparse
import requests

from descargar_hcdn import BASE, ORIGEN, UA, JOURNAL, ESTADO, ahora, registrar, pausa

ETIQUETAS = ['PROCEDENCIA','COMISIÓN CABECERA','SÍNTESIS','FECHA DE INGRESO',
             'FECHA DE CIERRE','NÚMERO DE CAJA','CANTIDAD DE PÁGINAS','AUTORES','ORDEN DEL DÍA']

def limpiar(s):
    s=re.sub(r'</?(?:span|strong|b|i|a)\b[^>]*>','',s)
    return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]*>',' ',s))).strip()

def parsear(texto, archivo, anio=1936):
    patron_anio=re.escape(str(anio)) if anio is not None else r'\d{4}'
    m=re.search(r'Mostrando\s+(\d+)\s+a\s+(\d+)\s+de\s+(\d+)\s+expedientes',texto)
    unico=re.search(r'Mostrando\s+(\d+)\s+expedientes?',texto)
    total=int(m[3]) if m else (int(unico[1]) if unico else 0)
    registros=[]
    for bloque in re.split(r'<div\s+class="nombre">',texto)[1:]:
        ident=re.search(r'<span>\s*([\d_/]+-[A-Za-z]+-'+patron_anio+r')\s*</span>',bloque)
        if not ident:
            continue
        ident=ident[1].lower()
        meta=limpiar(bloque.split('<div class="bio-wrapper"',1)[0])
        campos={}
        patron='|'.join(re.escape(x)+r'\s*:' for x in ETIQUETAS)
        marcas=list(re.finditer(patron,meta))
        for i,marca in enumerate(marcas):
            campos[marca[0].rstrip(':').strip()]=meta[marca.end():marcas[i+1].start() if i+1<len(marcas) else len(meta)].strip()
        enlaces=re.findall(r'href="([^"]+\.pdf)"',bloque)
        url=next((u for u in enlaces if re.search(r'/[\d_]+-[a-z]+-'+patron_anio+r'\.pdf$',u.lower())),None)
        if url:
            url=ORIGEN+url if url.startswith('/') else url.replace('http://apym.hcdn.gob.ar/','https://apym.hcdn.gob.ar/',1)
            if urlparse(url).netloc != 'apym.hcdn.gob.ar':
                raise ValueError(f'Enlace fuera del origen: {url}')
        registros.append({'id':ident,'id_archivo':Path(urlparse(url).path).stem if url else None,
                           'url_pdf':url,'campos':campos,
                           'estado_catalogo':'PDF enlazado' if url else 'sin PDF enlazado; revisar estado de digitalización',
                           'fuentes_catalogo':[archivo]})
    return total,registros

def obtener(archivo,params,session):
    ruta=BASE/archivo
    if ruta.exists():
        return ruta.read_text(encoding='utf-8')
    if ESTADO.exists() and json.loads(ESTADO.read_text(encoding='utf-8')).get('pausado'):
        raise RuntimeError('Descarga pausada; no se hicieron más pedidos.')
    historial=[json.loads(s) for s in JOURNAL.read_text(encoding='utf-8').splitlines()] if JOURNAL.exists() else []
    ultima=max((dt.datetime.fromisoformat(r['fecha_utc']).timestamp() for r in historial),default=0)
    time.sleep(max(0,ultima+12-time.time()))
    reg={'id':'consulta:'+archivo,'url':ORIGEN+'/expedientes','fecha_utc':ahora(),
         'metodo':'POST','parametros':params,'user_agent':UA}
    try:
        r=session.post(reg['url'],data=params,timeout=(20,90),allow_redirects=False)
        reg.update({'http_status':r.status_code,'retry_after':r.headers.get('Retry-After'),
                    'estado':'consulta pública de catálogo'})
        registrar(reg)
        if r.status_code != 200:
            pausa('Catálogo: respuesta no exitosa, sin reintentos',r.status_code,r.headers.get('Retry-After'))
            raise RuntimeError(f'HTTP {r.status_code}: detenido.')
        ruta.write_bytes(r.content)
        return r.content.decode('utf-8',errors='replace')
    except requests.RequestException as e:
        reg.update({'estado':'error de red; sin reintento','detalle':str(e)[:500]})
        registrar(reg)
        pausa(reg['estado'],'error')
        raise

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--consultas',type=Path,required=True,help='JSON: etiqueta, palabra y/o comision')
    args=p.parse_args()
    consultas=json.loads(args.consultas.read_text(encoding='utf-8-sig'))
    salida=BASE/'catalogo_electoral_1936.json'
    union={r['id']:r for r in json.loads(salida.read_text(encoding='utf-8'))} if salida.exists() else {}
    session=requests.Session()
    session.headers.update({'User-Agent':UA})
    for q in consultas:
        encontrados=set()
        params={'anio':'1936','procedencia':'0','comisiones':str(q.get('comision',0)),
                'nro':'','keyWords':q.get('palabra',''),'submit':'BUSCAR'}
        for numero in range(1,1000):
            archivo=f'catalogo_1936_{q["etiqueta"]}_p{numero:03d}.html'
            if numero>1:
                params.pop('submit',None)
                params['submitBtn']=str(numero)
            texto=obtener(archivo,params,session)
            total,registros=parsear(texto,archivo)
            if not registros and total:
                raise RuntimeError(f'Parser sin registros en {archivo}')
            if numero>1 and registros and all(r['id'] in encontrados for r in registros):
                raise RuntimeError(f'Paginación repetida en {archivo}; no seguir.')
            for r in registros:
                encontrados.add(r['id'])
                anterior=union.get(r['id'])
                if anterior:
                    r['fuentes_catalogo']=list(dict.fromkeys(anterior['fuentes_catalogo']+r['fuentes_catalogo']))
                union[r['id']]=r
            salida.write_text(json.dumps(list(union.values()),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
            print(f'{q["etiqueta"]}: página {numero}/{max(1,math.ceil(total/20))}, {len(encontrados)}/{total} registros',flush=True)
            if numero >= math.ceil(total/20):
                break
        if len(encontrados)!=total:
            raise RuntimeError(f'{q["etiqueta"]}: catálogo declara {total} y se reunieron {len(encontrados)}')
    print(f'Catálogo consolidado: {len(union)} expedientes distintos.',flush=True)

if __name__=='__main__':
    main()
