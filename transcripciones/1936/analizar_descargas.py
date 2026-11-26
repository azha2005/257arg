"""Inventario verificable de lo descargado; el texto OCR es solo localizador."""
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path
import pymupdf

BASE=Path(__file__).resolve().parent

def main():
    registros=[json.loads(s) for s in (BASE/'descargas_hcdn.jsonl').read_text(encoding='utf-8').splitlines()]
    descargas={r['id']:r for r in registros if r.get('estado')=='descargado y PDF validado'}
    catalogo=json.loads((BASE/'catalogo_electoral_1936.json').read_text(encoding='utf-8'))
    fichas={r.get('id_archivo') or r['id']:r for r in catalogo}
    salida=[]
    for ident,r in descargas.items():
        archivo=BASE/r['archivo']
        with pymupdf.open(archivo) as doc:
            textos=[p.get_text() for p in doc]
            paginas=len(doc)
        texto='\n'.join(textos)
        with archivo.open('rb') as f:
            digest=hashlib.file_digest(f,'sha256').hexdigest()
        if digest != r['sha256']:
            raise ValueError(f'Hash del archivo guardado distinto del registro: {ident}')
        ficha=fichas.get(ident,{})
        fila={'id_archivo':ident,'id_catalogo':ficha.get('id',ident),'url':r['url'],
              'archivo':r['archivo'],'paginas_pdf':paginas,'bytes':archivo.stat().st_size,
              'sha256':digest,'fecha_utc':r['fecha_utc'],
              'sintesis_catalogo':ficha.get('campos',{}).get('SÍNTESIS',''),
              'paginas_catalogo':ficha.get('campos',{}).get('CANTIDAD DE PÁGINAS',''),
              'caracteres_ocr':len(texto),
              'votos_ocr':len(re.findall(r'vot[oa]s?',texto,re.I)),
              'mesas_ocr':len(re.findall(r'mesas?',texto,re.I)),
              'circuitos_ocr':len(re.findall(r'circuit',texto,re.I)),
              'departamentos_ocr':len(re.findall(r'departament',texto,re.I)),
              'escrutinio_ocr':len(re.findall(r'escrut',texto,re.I)),
              'estado_lectura':'OCR como localizador; no demuestra contenido ni ausencia de tablas'}
        if paginas != r['paginas'] or archivo.stat().st_size != r['bytes']:
            raise ValueError(f'El PDF guardado no coincide con su registro: {ident}')
        salida.append(fila)
    if salida:
        with (BASE/'indice_nuevos_hcdn_20261106.csv').open('w',encoding='utf-8-sig',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(salida[0]))
            w.writeheader()
            w.writerows(salida)
    seleccion=[]
    with (BASE/'inventario_electoral_hcdn.csv').open(encoding='utf-8-sig',newline='') as f:
        seleccion=list(csv.DictReader(f))
    pendientes=[r for r in seleccion if r['estado']=='Sin PDF enlazado en catálogo']
    if pendientes:
        with (BASE/'pendientes_digitalizacion_hcdn.csv').open('w',encoding='utf-8-sig',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(pendientes[0]))
            w.writeheader()
            w.writerows(pendientes)
    resumen={'fecha_relevamiento':'2026-11-06','alcance':'Electorales y antecedentes, precisado por el usuario.',
             'catalogo_anual_declara':2437,'fichas_reunidas_busquedas':len(catalogo),
             'fichas_seleccionadas':len(seleccion),'estados_seleccion':dict(Counter(r['estado'] for r in seleccion)),
             'nuevos_pdf':len(salida),'nuevas_paginas_pdf':sum(r['paginas_pdf'] for r in salida),
             'nuevos_bytes':sum(r['bytes'] for r in salida),
             'sha256_nuevos_verificados':len(salida),
             'pdf_locales_total':len(list((BASE/'expedientes_hcdn').glob('*.pdf'))),
             'codigos_http_sesion':dict(Counter(str(r.get('http_status','error')) for r in registros)),
             'politica':'Una petición a la vez; intervalo mínimo12s en la sesión; misma identidad; sin reintentos tras403/429.',
             'reservas':['El catálogo puede enlazar un nombre distinto del identificador visible para expedientes fraccionarios.',
                         'Los PDF pueden tener reversos extra y diferir del número de páginas del catálogo.',
                         'Sin PDF enlazado no equivale a documento inexistente.',
                         'El índice OCR no sustituye revisión visual ni completa datos electorales.']}
    (BASE/'CONTROL_DESCARGAS_20261106.json').write_text(json.dumps(resumen,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(resumen,ensure_ascii=False,indent=2))

if __name__=='__main__':
    main()
