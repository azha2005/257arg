"""Salta, electores de 1916. Cotejo de 41-P con 58-D. No modifica el atlas."""
import csv
import json
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
DIP = BASE.parents[1] / '1916dip'


def leer(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def guardar(nombre, filas):
    with (BASE / nombre).open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=filas[0], lineterminator='\n')
        w.writeheader()
        w.writerows(filas)


colegios = leer(BASE / 'salta_colegios.csv')
referencia = leer(DIP / 'electores_proclamacion_1mayo.csv')
nombres = dict(zip(list(colegios[0])[5:-2], (r['candidato'] for r in referencia), strict=True))
assert len(nombres) == len(set(nombres.values())) == 30
assert [int(r['numero']) for r in colegios] == list(range(1, 39))
assert all(r['archivo'] == '41-p-1916.pdf' and r['paginas_pdf'] == '9-11' for r in colegios)
cruce = leer(DIP / 'correspondencias_colegios.csv')
depto = {r['colegio_numero']: r['departamento_candidato'] for r in cruce}
assert len(cruce) == len(depto) == 38 and len(set(depto.values())) == 21
comp = [r for r in leer(BASE.parent / 'revision_13dic/rivadavia_mesa5.csv') if r['cargo'] == 'elector']
extra = {r['candidato']: int(r['votos']) for r in comp}
assert len(comp) == 8 and all(r['colegio'] == '11' and r['mesa'] == '5' for r in comp)
assert extra == dict.fromkeys(list(nombres.values())[:8], 82)


def suma(filas, k):
    # Guion en columnas escrutadas = sin sufragios anotados. Nunca suplir el corte.
    return sum(0 if r[k] == '-' else int(r[k]) for r in filas)


assert suma(colegios[:20], 'votantes') == 10786
assert suma(colegios, 'votantes') == 18229
assert suma(colegios, 'blancos') == 360 and suma(colegios, 'anulados') == 99
pie = [10825,10799,10827,10827,10826,10825,10825,10825,
       6767,6769,6768,None,None,6765,6765,6767,27] + [120]*8 + [1]*5
control = []
diferencias = {}
for (k, nombre), ref, total in zip(nombres.items(), referencia, pie, strict=True):
    filas = [r for r in colegios if r[k] not in ('corte', 'borde')]
    nominal = int(ref['votos'])
    ajuste = extra.get(nombre, 0)
    assert (total is None) == (len(filas) != 38)
    if total is not None:
        assert total + ajuste == nominal
        lectura = suma(filas, k)
        if lectura != total:
            diferencias[k] = lectura - total
    control.append(dict(archivo='41-p-1916.pdf', paginas_pdf='10-11, 17-19', campo=k,
                        candidato_58D=nombre, colegios_completos=len(filas),
                        suma_abril=lectura if total is not None else '',
                        pie_abril=total, complementaria=ajuste, proclamacion_58D=nominal,
                        diferencia_suma_final_menos_proclamacion= diferencias.get(k, 0) if total is not None else ''))
guardar('control_candidatos.csv', control)
print('Diferencias por nombre', diferencias)
assert diferencias == {'Saravia': -1, 'Monico_C': -24}

atlas = json.loads((BASE.parents[2] / 'mapas/mapa1916/dataset_1916.json').read_bytes())
salta = {t['n']: u for t, u in zip(atlas['territories'], atlas['modes'][0]['units'], strict=True)
         if t['p'] == 'Salta' and u.get('fill') != '#cfcfcf'}
assert set(salta) == set(depto.values())
print('En el atlas actual', sum(u.get('fill') == '#9e9e9e' for u in salta.values()), 'grises de', len(salta))
resultado = []
for d in sorted(salta):
    filas = [r for r in colegios if depto[r['numero']] == d]
    c = '11' in [r['numero'] for r in filas]
    fila = dict(archivo='41-p-1916.pdf', paginas_pdf='9-11, 17-19', departamento_propuesto=d,
                colegios=' + '.join(r['numero'] for r in filas), votantes_15abril=suma(filas,'votantes'),
                blancos=suma(filas,'blancos'), anulados=suma(filas,'anulados'))
    for k, nombre in nombres.items():
        if k not in ('Navamuel','Diez'):
            fila[k] = suma(filas,k) + (extra.get(nombre,0) if c else 0)
    resultado.append(fila)
guardar('salta_departamentos.csv', resultado)
for k, total in [('Uriburu',10909),('Outes',6768),('Alarcon',120)]:
    assert sum(r[k] for r in resultado) == total
    print(k, total)

if '--atlas' in sys.argv:
    for fila in resultado:
        u = salta[fila['departamento_propuesto']]
        assert u['nominal'] and '41-P-1916' in u['note']
        votos = {atlas['candidates'][k]['n']: v for k, v, _ in u['lines']}
        assert votos == {'Unión Provincial': fila['Uriburu'], 'Unión Cívica Radical': fila['Outes'],
                         'Partido Socialista': fila['Alarcon']}
        met = dict(u['metrics'])
        assert (int(met['En blanco']), int(met['Anulados'])) == (fila['blancos'], fila['anulados'])
        if fila['departamento_propuesto'] == 'Rivadavia':
            assert 'Votantes' not in met and fila['Uriburu'] == 202
        else:
            assert int(met['Votantes'].replace('.', '')) == fila['votantes_15abril']
    print('21 fichas de Salta cotejadas con el acta y la complementaria')
