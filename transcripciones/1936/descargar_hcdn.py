"""Descarga secuencial, reanudable y sin reintentos de bloqueo del archivo HCDN.

No enumera números por sí solo: recibe una cola de identificadores o emplea
los 200 del sondeo histórico que todavía no están guardados. Un 403/429
detiene el proceso y deja estado de pausa. No cambia UA, IP ni cookies.
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import random
import re
import shutil
import time
from pathlib import Path

import pymupdf
import requests

BASE = Path(__file__).resolve().parent
ORIGEN = 'https://apym.hcdn.gob.ar'
UA = 'DataElecc1936Research/1.0 (sequential archival retrieval)'
JOURNAL = BASE / 'descargas_hcdn.jsonl'
ESTADO = BASE / 'estado_descarga_hcdn.json'

def ahora():
    return dt.datetime.now(dt.timezone.utc).isoformat()

def registrar(r):
    with JOURNAL.open('a', encoding='utf-8') as f:
        f.write(json.dumps(r, ensure_ascii=False) + '\n')

def pausa(motivo, codigo, retry_after=None):
    ESTADO.write_text(json.dumps({'pausado': True, 'fecha_utc': ahora(),
                      'motivo': motivo, 'codigo': codigo, 'retry_after': retry_after},
                      ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cola', type=Path, help='JSON con lista de IDs o de objetos id/procedencia')
    p.add_argument('--max-pedidos', type=int, default=20)
    p.add_argument('--intervalo', type=float, default=12)
    p.add_argument('--anio-adicional', type=int, action='append', default=[], help='Año de archivo adicional, solo con URL observada en catálogo')
    args = p.parse_args()
    if args.intervalo < 10:
        p.error('Intervalo mínimo de 10 segundos para este relevamiento.')
    if ESTADO.exists() and json.loads(ESTADO.read_text(encoding='utf-8')).get('pausado'):
        print('PAUSA PERSISTENTE: ver estado_descarga_hcdn.json; no se hicieron pedidos.', flush=True)
        return
    if args.cola:
        cola = json.loads(args.cola.read_text(encoding='utf-8-sig'))
    else:
        cola = [{'id': s[0], 'procedencia': 'sondeo_raw.txt, HTTP200 del 5-nov-2026'}
                for line in (BASE/'sondeo_raw.txt').read_text(encoding='utf-8').splitlines()
                if (s := line.split()) and len(s) >= 2 and s[1] == '200']
    historico = [json.loads(s) for s in JOURNAL.read_text(encoding='utf-8').splitlines()] if JOURNAL.exists() else []
    consultados = {r['id'] for r in historico if r.get('http_status') in (200,404,410) and r.get('estado') != 'invalido'}
    ultima = max((dt.datetime.fromisoformat(r['fecha_utc']).timestamp() for r in historico), default=0)
    session = requests.Session()
    session.headers.update({'User-Agent': UA})
    contador = 0
    for item in cola:
        item = {'id': item} if isinstance(item, str) else item
        ident = item['id']
        coincidencia=re.fullmatch(r'[1-9][\d_]{0,12}-(?:d|ov|p|pe|s|aa|jgm)-(\d{4})', ident)
        if not coincidencia or int(coincidencia[1]) not in {1936,*args.anio_adicional}:
            raise ValueError(f'Identificador fuera de los años autorizados: {ident}')
        if int(coincidencia[1]) != 1936 and not item.get('url_pdf'):
            raise ValueError(f'Otro año requiere URL observada en catálogo: {ident}')
        destino = BASE/'expedientes_hcdn'/f'{ident}.pdf'
        if destino.exists() or ident in consultados:
            continue
        if contador >= args.max_pedidos:
            break
        if shutil.disk_usage(BASE).free < 1024**3:
            pausa('Menos de 1 GiB libre; descargar detenido para conservar espacio','espacio')
            print('ALTO: menos de 1 GiB libre.',flush=True)
            break
        espera = max(0, ultima + args.intervalo + random.uniform(0,2) - time.time())
        if espera:
            time.sleep(espera)
        url = f'{ORIGEN}/uploads/expedientes/pdf/{ident}.pdf'
        if item.get('url_pdf') and item['url_pdf'] != url:
            raise ValueError(f'La URL observada en catálogo no coincide con el ID: {ident}')
        registro = {'id': ident, 'url': url, 'fecha_utc': ahora(),
                    'procedencia': item.get('procedencia', 'cola explícita'), 'user_agent': UA}
        ultima = time.time()
        contador += 1
        temporal = destino.with_suffix('.pdf.part')
        try:
            with session.get(url, stream=True, timeout=(20,150), allow_redirects=False) as r:
                registro.update({'http_status': r.status_code, 'content_type': r.headers.get('Content-Type'),
                                 'content_length': r.headers.get('Content-Length'),
                                 'retry_after': r.headers.get('Retry-After'), 'etag': r.headers.get('ETag'),
                                 'last_modified': r.headers.get('Last-Modified')})
                if r.status_code in (403,429):
                    registro['estado'] = 'bloqueo; lote detenido sin reintento'
                    registrar(registro)
                    pausa(registro['estado'], r.status_code, r.headers.get('Retry-After'))
                    print(f'ALTO {ident}: HTTP {r.status_code}; sin más pedidos.', flush=True)
                    break
                if r.status_code in (404,410):
                    registro['estado'] = 'no disponible en esta URL'
                    registrar(registro)
                    print(f'{ident}: HTTP {r.status_code}', flush=True)
                    continue
                if r.status_code != 200:
                    registro['estado'] = 'respuesta inesperada; lote detenido'
                    registrar(registro)
                    pausa(registro['estado'], r.status_code, r.headers.get('Retry-After'))
                    print(f'ALTO {ident}: HTTP {r.status_code}', flush=True)
                    break
                h = hashlib.sha256()
                tamano = 0
                with temporal.open('wb') as f:
                    for chunk in r.iter_content(1024*1024):
                        if not chunk:
                            continue
                        tamano += len(chunk)
                        if tamano > 768*1024*1024:
                            raise ValueError('Documento excede 768 MiB; detenido para revisión.')
                        h.update(chunk)
                        f.write(chunk)
            with temporal.open('rb') as f:
                if not f.read(5).startswith(b'%PDF-'):
                    raise ValueError('HTTP200 sin cabecera PDF; no se guarda como expediente.')
            with pymupdf.open(temporal) as doc:
                paginas = len(doc)
                if not paginas:
                    raise ValueError('PDF sin páginas.')
            os.replace(temporal, destino)
            registro.update({'estado': 'descargado y PDF validado', 'bytes': tamano,
                             'sha256': h.hexdigest(), 'paginas': paginas,
                             'archivo': str(destino.relative_to(BASE)), 'fin_utc': ahora()})
            registrar(registro)
            print(f'{ident}: {paginas} pp; {tamano:,} bytes; PDF validado', flush=True)
        except (requests.RequestException, OSError, ValueError, RuntimeError) as e:
            registro.update({'estado': 'error; lote detenido sin reintento', 'detalle': str(e)[:500]})
            registrar(registro)
            pausa(registro['estado'], 'error')
            print(f'ALTO {ident}: {e}', flush=True)
            break
    print(f'Pedidos de esta ejecución: {contador}; proceso finalizado.', flush=True)

if __name__ == '__main__':
    main()
