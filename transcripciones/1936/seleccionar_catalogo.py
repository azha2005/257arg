"""Selecciona expedientes electorales/antecedentes y conserva los descartes del catálogo."""
import csv
import json
import re
from pathlib import Path
from urllib.parse import urlparse

BASE=Path(__file__).resolve().parent

def clasificar(r):
    t=r['campos'].get('SÍNTESIS','')
    if re.search(r'pensi[oó]n|jubilaci[oó]n',t,re.I) and not re.search(r'elecc|elector|escrut|comici|diploma',t,re.I):
        return 'fuera_del_recorte','Pensión/jubilación; una coincidencia como el apellido Padrones no establece materia electoral.'
    if re.search(r'elecc|elector|\belect[oa]s?\b|escrut|comici|sufragio|registro c[ií]vic|padr[oó]n',t,re.I):
        return 'electoral','Materia electoral explícita en la síntesis del catálogo.'
    if re.search(r'diploma',t,re.I) and re.search(r'diputad|senador',t,re.I):
        return 'electoral','Diploma de legislador: antecedente del examen de poderes.'
    if re.search(r'intervenc|interventor|situaci[oó]n pol[ií]tica',t,re.I) and re.search(r'provincia|provincial|gobernador',t,re.I) and not re.search(r'banco|aduan|ferrocarr|sociedad|aduana|mercado|cereal|trabajo',t,re.I):
        return 'antecedente_politico','Intervención/situación política provincial; relación concreta pendiente de lectura.'
    if r['id']=='158-d-1936':
        return 'antecedente_reglamentario','Procedimiento reglamentario remitido a Peticiones y Poderes; revisar alcance.'
    if r['id']=='379-d-1936':
        return 'antecedente_politico','Proyecto de ley orgánica de intervenciones federales: contexto institucional, no tabla de votos.'
    return 'fuera_del_recorte','La síntesis no establece relación electoral: no descargar por coincidencia de palabra.'

def main():
    registros=json.loads((BASE/'catalogo_electoral_1936.json').read_text(encoding='utf-8'))
    seleccion=[]
    descartes=[]
    cola=[]
    for r in registros:
        categoria,razon=clasificar(r)
        ident_archivo=r.get('id_archivo') or r['id']
        local=BASE/'expedientes_hcdn'/f'{ident_archivo}.pdf'
        fila={'id_catalogo':r['id'],'id_archivo':ident_archivo,'categoria':categoria,
              'razon_seleccion':razon,'sintesis':r['campos'].get('SÍNTESIS',''),
              'comision':r['campos'].get('COMISIÓN CABECERA',''),
              'fecha_ingreso':r['campos'].get('FECHA DE INGRESO',''),
              'paginas_catalogo':r['campos'].get('CANTIDAD DE PÁGINAS',''),
              'url_pdf':r['url_pdf'] or '',
              'estado':'PDF local' if local.exists() else ('PDF enlazado; pendiente de descarga' if r['url_pdf'] else 'Sin PDF enlazado en catálogo'),
              'fuentes_catalogo':' | '.join(r['fuentes_catalogo'])}
        if categoria=='fuera_del_recorte':
            descartes.append(fila)
            continue
        seleccion.append(fila)
        if r['url_pdf'] and not local.exists():
            if Path(urlparse(r['url_pdf']).path).stem != ident_archivo:
                raise ValueError('URL de catálogo y nombre de archivo no coinciden.')
            prioridad=0 if re.search(r'escrut|acta|c[oó]mput|documentos electorales|impugna',fila['sintesis'],re.I) else (1 if categoria=='electoral' else 2)
            cola.append({'id':ident_archivo,'url_pdf':r['url_pdf'],'id_catalogo':r['id'],
                         'prioridad':prioridad,'procedencia':' | '.join(r['fuentes_catalogo']),
                         'sintesis':fila['sintesis']})
    cola.sort(key=lambda r:(r['prioridad'],int(re.match(r'\d+',r['id'])[0]),r['id']))
    (BASE/'cola_electoral_hcdn.json').write_text(json.dumps(cola,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    for nombre,filas in [('inventario_electoral_hcdn.csv',seleccion),('descartes_catalogo_hcdn.csv',descartes)]:
        if filas:
            with (BASE/nombre).open('w',encoding='utf-8-sig',newline='') as f:
                w=csv.DictWriter(f,fieldnames=list(filas[0]))
                w.writeheader()
                w.writerows(filas)
    print(json.dumps({'catalogados':len(registros),'seleccionados':len(seleccion),
                      'descartados_por_materia':len(descartes),'pdf_por_descargar':len(cola),
                      'sin_pdf_en_catalogo':sum(r['estado']=='Sin PDF enlazado en catálogo' for r in seleccion)},ensure_ascii=False))

if __name__=='__main__':
    main()
