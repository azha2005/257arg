"""Guarda una consulta pública de catálogo con el mismo ritmo y freno del descargador."""
import argparse
import datetime as dt
import json
import time
from pathlib import Path
from urllib.parse import urlsplit

import requests
from descargar_hcdn import BASE, ORIGEN, UA, JOURNAL, ESTADO, ahora, registrar, pausa

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('ruta', help='Ruta pública observada en el sitio, sin dominio')
    p.add_argument('archivo', help='Nombre de archivo local en esta carpeta')
    p.add_argument('--parametro', action='append', default=[])
    p.add_argument('--post', action='store_true', help='Solo formularios públicos de búsqueda')
    args=p.parse_args()
    if not args.ruta.startswith('/') or args.ruta.startswith('//') or urlsplit(args.ruta).netloc:
        p.error('La ruta debe permanecer en apym.hcdn.gob.ar.')
    destino=(BASE/args.archivo).resolve()
    if destino.parent != BASE.resolve():
        p.error('Guardar la consulta directamente en transcripciones/1936.')
    if ESTADO.exists() and json.loads(ESTADO.read_text(encoding='utf-8')).get('pausado'):
        print('PAUSA PERSISTENTE. No se hicieron pedidos.')
        return
    historial=[json.loads(s) for s in JOURNAL.read_text(encoding='utf-8').splitlines()] if JOURNAL.exists() else []
    ultima=max((dt.datetime.fromisoformat(r['fecha_utc']).timestamp() for r in historial),default=0)
    time.sleep(max(0,ultima+12-time.time()))
    parametros=dict(x.split('=',1) for x in args.parametro)
    url=ORIGEN+args.ruta
    reg={'id':'consulta:'+args.archivo,'url':url,'fecha_utc':ahora(),
         'metodo':'POST' if args.post else 'GET','parametros':parametros,'user_agent':UA}
    try:
        r=requests.request(reg['metodo'],url,**({'data':parametros} if args.post else {'params':parametros}),
                           headers={'User-Agent':UA},timeout=(20,90),allow_redirects=False)
        reg.update({'http_status':r.status_code,'content_type':r.headers.get('Content-Type'),
                    'retry_after':r.headers.get('Retry-After'),'location':r.headers.get('Location'),
                    'estado':'consulta pública de catálogo'})
        registrar(reg)
        destino.write_bytes(r.content)
        if r.status_code in (403,429) or r.status_code >= 500:
            pausa('Respuesta del catálogo; no insistir ni cambiar identidad',r.status_code,r.headers.get('Retry-After'))
        print(json.dumps(reg,ensure_ascii=False))
        print(f'Guardados {len(r.content)} bytes en {destino.name}')
    except requests.RequestException as e:
        reg.update({'estado':'error; detenido sin reintentos','detalle':str(e)[:500]})
        registrar(reg)
        pausa(reg['estado'],'error')
        print(json.dumps(reg,ensure_ascii=False))

if __name__=='__main__':
    main()
