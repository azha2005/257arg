"""Inventario local separado de búsquedas de actas; no modifica el catálogo de 1936."""
import json
import re
from pathlib import Path
from catalogar_hcdn import parsear

BASE = Path(__file__).resolve().parent
salida=[]
for archivo in sorted(BASE.glob('comparables_*.html')):
    if not re.match(r'comparables_\d{4}_',archivo.name):
        continue
    anio=int(archivo.name.split('_')[1])
    total, registros=parsear(archivo.read_text(encoding='utf-8'), archivo.name, anio or None)
    print(archivo.name, 'total=',total, 'en esta página=',len(registros))
    salida.append({'consulta':archivo.name,'total_catalogo':total,'registros':registros})
(BASE/'BUSQUEDA_COMPARABLES.json').write_text(json.dumps(salida,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
ids={'1-aa-1937','43-aa-1937','54-aa-1937','51-aa-1938','52-aa-1938','53-aa-1938','54-aa-1938',
     '20-aa-1939','7-aa-1941','69-aa-1941'}
cola=list({r['id']:dict(r,id=r['id_archivo'],procedencia=q['consulta']) for q in salida for r in q['registros'] if r['id'] in ids and r['url_pdf']}.values())
(BASE/'cola_comparables.json').write_text(json.dumps(cola,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
