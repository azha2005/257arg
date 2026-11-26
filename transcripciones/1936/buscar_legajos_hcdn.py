"""Busca menciones de anexos y referencias a 1936 en todas las fechas del catálogo.

Usa consultas públicas, caché, diario y pausas del relevamiento existente.
No enumera nombres de archivos ni modifica el catálogo electoral previo.
"""
import math
import requests
from catalogar_hcdn import obtener, parsear
from descargar_hcdn import UA

consultas=[(0,'1936'),(1936,'anex'),(1936,'legaj'),(1936,'adjunt'),
           (0,'libro de actas'),(0,'legajos electorales'),(0,'legajo de planillas')]
sesion=requests.Session()
sesion.headers.update({'User-Agent':UA})
for anio,palabra in consultas:
    vistos=set()
    for pagina in range(1,9):
        params={'anio':str(anio),'procedencia':'0','comisiones':'0','nro':'','keyWords':palabra}
        params['submit' if pagina==1 else 'submitBtn']='BUSCAR' if pagina==1 else str(pagina)
        archivo=f'comparables_{anio:04d}_{palabra}_p{pagina:03d}.html'
        html=obtener(archivo,params,sesion)
        total,registros=parsear(html,archivo,anio or None)
        if total and not registros:
            raise RuntimeError(f'Catálogo declara {total} pero no se pudieron leer registros: {archivo}')
        nuevos={r['id'] for r in registros}-vistos
        if registros and not nuevos:
            raise RuntimeError('Paginación repetida; detener.')
        vistos.update(nuevos)
        print(f'{archivo}: {len(vistos)}/{total}',flush=True)
        if pagina >= math.ceil(total/20):
            if len(vistos)!=total:
                raise RuntimeError('Cobertura no coincide con el total declarado.')
            break
    else:
        print(f'Consulta parcial: se alcanzó el límite de ocho páginas para {anio}/{palabra}',flush=True)
