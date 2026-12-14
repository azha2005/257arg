"""Capa separada de inferencias para el atlas de 1916."""
from pathlib import Path
import csv


def integrar(ds, patrones):
    def leer(nombre):
        with Path(__file__).with_name(nombre+'.csv').open(encoding='utf-8-sig') as f:
            return list(csv.DictReader(f))
    datos = {}
    for r,b in zip(leer('san_luis_calibrado'),[b for b in leer('bandas') if b['banda']=='P95'],strict=True):
        n=b['departamento']
        nombre={'Junín':'Junin','San Martín':'Libertador Gral.Sn Martín'}.get(n,n)
        nota=('Solo después de Renca. ' if n=='Chacabuco' else '')+(
            'Simulación sobre partes del 9 al 11 de abril, antes de complementarias. Diputados de Cantón y actas 47-D, 58-D y 41-P. '
            f'Margen posible de Unión Popular frente a demócratas con ±5,03 puntos: {b["margen_min"]} a {b["margen_max"]} votos. ')
        nota+=('Ventaja demócrata estable en esta banda.' if n=='San Martín' else 'Puede cambiar el ganador.')
        datos['San Luis',nombre]=('Estimación',None,nota,dict(UCR=int(r['UCR']),CON=int(r['UP']),PDP=int(r['DEM'])))
    for r in leer('diferencias'):
        if r['tipo']=='residuo':
            datos['Córdoba',r['zona']]=('Ventaja probable','UCR',f'La Prensa del 7 y 8 de abril. La resta deja {r["UCR"]} radicales y {r["PDP"]} demócratas. Diverge en más de 23 puntos de diputados. Solo se representa el signo.',{})
    def rayar(color):
        pid='est'+color[1:]
        patrones[pid]=f'<pattern id="{pid}" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><rect width="5" height="5" fill="#fff"/><rect width="3.5" height="5" fill="{color}"/></pattern>'
        return f'url(#{pid})'
    cod={v['n']:k for k,v in ds['candidates'].items() if k.startswith('P_')}
    indices=[]
    for i,t in enumerate(ds['territories']):
        p,n=t['p'],t['n']
        if (p,n) not in datos: continue
        indices.append(i)
        assert not ds['modes'][0]['units'][i]['lines']
        tipo,w,nota,v=datos[p,n]
        labels=dict(UCR='Radicales (UCR)',CON='Unión Popular (Rojas)' if p=='San Luis' else 'Concentración (Rojas)',PDP='Demócratas (De la Torre)',PS='Socialistas')
        lineas=[[cod[labels[k]],x,round(100*x/sum(v.values()),2)] for k,x in sorted(v.items(),key=lambda z:-z[1])]
        for m in ds['modes']:
            modo=m['id']
            fill='#e6dcc3'
            if modo=='gan':
                fill=rayar(ds['candidates'][w or max(v,key=v.get)]['base'])
            elif modo.upper() in v:
                pct=100*v[modo.upper()]/sum(v.values())
                fill=rayar(m['legend']['stops'][min(6,int(pct//10))][0])
            m['units'][i]=dict(fill=fill,lines=lineas,estimacion=tipo,note=tipo+'. '+nota)
    assert len(indices)==6
    ds.pop('solidExcept', None)
    for m in ds['modes']:
        m['legend']['keys']=list(m['legend']['keys'])
        if m['id']!='par':
            m['legend']['keys'].append([rayar('#526576'),'Rayado · estimación o indicio parcial'])
        se=m['prov']['Santiago del Estero']
        se['note']='Toda la provincia se colorea por el resultado provincial. El parcial urbano de Capital se conserva en la ficha.'
        if m['id']=='gan':
            se['fill']=ds['candidates']['UCR']['base']
    return indices
