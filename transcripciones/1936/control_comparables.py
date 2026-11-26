"""Control de las fuentes nuevas y de las búsquedas públicas de anexos de 1936."""
import hashlib
import json
from pathlib import Path
import pymupdf

BASE=Path(__file__).resolve().parent
IDS=['1-aa-1937','43-aa-1937','54-aa-1937','51-aa-1938','52-aa-1938','53-aa-1938',
     '54-aa-1938','20-aa-1939','7-aa-1941','69-aa-1941']
journal=[json.loads(s) for s in (BASE/'descargas_hcdn.jsonl').read_text(encoding='utf-8').splitlines()]
filas=[]
for ident in IDS:
    ruta=BASE/'expedientes_hcdn'/f'{ident}.pdf'
    sha=hashlib.sha256(ruta.read_bytes()).hexdigest()
    reg=next(r for r in reversed(journal) if r.get('id')==ident and r.get('sha256')==sha)
    with pymupdf.open(ruta) as doc:
        paginas=len(doc)
    assert paginas==reg['paginas']
    filas.append({'id':ident,'archivo':str(ruta.relative_to(BASE)),'url':reg['url'],
                  'paginas':paginas,'bytes':ruta.stat().st_size,'sha256':sha,
                  'revision':'Todas las páginas en hojas de contacto; sin transcripción de cifras'})
consultas=json.loads((BASE/'BUSQUEDA_COMPARABLES.json').read_text(encoding='utf-8'))
grupos={}
for q in consultas:
    etiqueta=q['consulta'].rsplit('_p',1)[0]
    grupo=grupos.setdefault(etiqueta,{'total_declarado':q['total_catalogo'],'ids':set(),'paginas':[]})
    assert grupo['total_declarado']==q['total_catalogo']
    grupo['ids'].update(r['id'] for r in q['registros'])
    grupo['paginas'].append(q['consulta'])
for etiqueta,g in grupos.items():
    g['ids']=sorted(g['ids'])
    g['completa']=len(g['ids'])==g['total_declarado']
    assert g['completa'],etiqueta
salida={'pdf_nuevos':len(filas),'paginas_nuevas':sum(r['paginas'] for r in filas),
        'bytes_nuevos':sum(r['bytes'] for r in filas),'fuentes':filas,'consultas':grupos,
        'resultado':'No se recuperaron planillas de resultados territoriales de diputados nacionales de 1936.',
        'limite':'Se identificaron remisiones y devoluciones históricas. No se verificó la conservación actual de los anexos.'}
(BASE/'CONTROL_COMPARABLES.json').write_text(json.dumps(salida,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:salida[k] for k in ['pdf_nuevos','paginas_nuevas','bytes_nuevos']},ensure_ascii=False))
print('Consultas completas:',len(grupos))
