"""Restas de partes de abril de 1916. Las salidas no alimentan el atlas."""
import csv
from itertools import product
from pathlib import Path

BASE = Path(__file__).resolve().parent
FUERZAS = ("UCR", "CON", "PDP", "PS")


def leer(nombre):
    with (BASE / nombre).open(encoding="utf-8-sig", newline="") as f:
        filas = list(csv.DictReader(f))
    assert filas and all(None not in r and None not in r.values() for r in filas)
    return filas


def guardar(nombre, filas):
    with (BASE / nombre).open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, filas[0], lineterminator="\n")
        w.writeheader()
        w.writerows(filas)


def votos(r):
    return {k: int(r[k]) for k in FUERZAS if r[k]}


def resta(fin, *previos):
    return {k: v - sum(x[k] for x in previos) for k, v in fin.items()
            if all(k in x for x in previos)}


cortes = leer("cortes.csv") + leer("../revision_13dic/cortes_adicionales.csv")
c = {r["id"]: votos(r) for r in cortes}
prov = {r["id"]: r["provincia"] for r in cortes}
assert len(c) == len(cortes)
tramos = []


def anotar(zona, tipo, fin, inicio="", descontar=None):
    descontar = descontar or {}
    assert not inicio or prov[fin] == prov[inicio]
    v = resta(c[fin], *([c[inicio]] if inicio else []), *descontar.values())
    assert v and (min(v.values()) >= 0 or tipo == "control")
    tramos.append(dict(provincia=prov[fin], zona=zona, tipo=tipo, fin=fin, inicio=inicio,
                       descontar=" + ".join(descontar), **{k: v.get(k) for k in FUERZAS}))
    return v


base = leer("../laprensa_departamentos.csv")
cb = {r["departamento"]: votos(r) for r in base if r["provincia"] == "Córdoba"}
grupo = lambda dias: {r["departamento"]: cb[r["departamento"]] for r in base
                      if r["provincia"] == "Córdoba" and int(r["fecha"].split()[0]) in dias}
a, b, resto = grupo([7]), grupo([8]), grupo([9, 11])
assert (len(a), len(b), len(resto)) == (7, 6, 10)
assert resta(c["CB7"], c["CB7LN"]) == dict(UCR=0, PDP=0, PS=-119)
cruz = anotar("Cruz del Eje", "residuo", "CB6", descontar=a)
rio = anotar("Río Seco", "residuo", "CB7", "CB6", b)
assert cruz == dict(UCR=2113, PDP=303) and rio == dict(UCR=304, PDP=66)
for n in (524, 824):
    alt = {**a, "Juárez Célman": {**a["Juárez Célman"], "PDP": n}}
    anotar("Cruz del Eje", f"variante Juárez Célman {n}", "CB6", descontar=alt)
anotar("Cruz del Eje y Río Seco", "cierre alternativo", "CBfin", descontar=cb)
anotar("Tras Río IV si solo quedaban los tres Ríos", "control", "CB7", "CB7LV",
       {k: b[k] for k in ("Río Primero", "Río Segundo")})
pruebas = []


def probar(p, nombre, v, observado, rival):
    u, d = v["UCR"], v[rival]
    r, s = observado["UCR"], observado[rival]
    signo = lambda z: (z > 0) - (z < 0)
    pruebas.append(dict(provincia=p, departamento=nombre, rival=rival,
                        UCR_publicado=r, rival_publicado=s, UCR_estimado=u, rival_estimado=d,
                        error_UCR=u-r, error_rival=d-s, coincide=signo(u-d) == signo(r-s)))


for nom, publicado in resto.items():
    oculto = resta(c["CBfin"], c["CB7"], *(v for k, v in resto.items() if k != nom))
    probar("Córdoba", nom, oculto, publicado, "PDP")
assert [p["departamento"] for p in pruebas if not p["coincide"]] == ["Sobremonte"]
# LN 5 p. 11. Tras la primera sección de Rosario de la Frontera y luego La Caldera.
# El último parte abarca también la segunda sección, publicada por separado.
sal = next(r for r in leer("../apym_1916/salta_departamentos.csv")
           if r["departamento_propuesto"] == "La Caldera")
caldera = resta(dict(UCR=2738, UP=3056), dict(UCR=2570, UP=2562), dict(UCR=49, UP=277))
probar("Salta", "La Caldera", caldera, dict(UCR=int(sal["Outes"]), UP=int(sal["Uriburu"])), "UP")
assert caldera == dict(UCR=119, UP=217)
guardar("controles.csv", pruebas)

for ini in ("SLrencaCuadro", "SLrenca"):
    for fin in ("SLdol", "SLtarde"):
        anotar("Chacabuco después de Renca", "parcial condicional", fin, ini)
anotar("Chacabuco y San Martín", "mixto", "SLnoche", "SLdol")
for medio in ("SLmerlo", "SLmerloAlt"):
    anotar("San Martín y Junín", "mixto", medio, "SLnoche")
    anotar("Junín y Ayacucho", "mixto", "SLsal", medio)
for fin in ("SL6", "SL6LN", "SL7"):
    anotar("Ayacucho después de Salinas", "parcial" if fin != "SL7" else "control", fin, "SLsal")
for ini in ("SL6", "SL6LN"):
    anotar("Belgrano", "control", "SLfin", ini)

for ini in ("SJ5", "SJ5alt"):
    anotar("Santa Lucía pendiente y 9 de Julio", "mixto", "SJ9", ini)
for fin, ini in (("SJsur", "SJcau"), ("SJsurAlt", "SJcau"), ("SJsurLN", "SJcauLN")):
    anotar("25 de Mayo, Angaco Sud y Albardón", "mixto", fin, ini)
for ini in ("SJsur", "SJsurAlt"):
    anotar("Angaco Norte contradice las crónicas", "control", "SJnor", ini)
for fin in ("SJvf", "SJvfLN"):
    anotar("Jáchal restante, Rodeo y Valle Fértil", "mixto", fin, "SJ13")
anotar("Aguirre, Atamisqui y posible diferencia de Capital", "mixto", "SEmixto", "SE23")
anotar("Incompatibilidad socialista", "control", "SE26", "SE23")
serie = ["SE26", "SE68", "SE97", "SE155", "SEpre", "SEpos", "SEfin"]
for x, y in zip(serie, serie[1:]):
    tipo = {"SEpos": "complementarias", "SEfin": "rectificación"}.get(y, "mixto")
    anotar("Santiago del Estero", tipo, y, x)
guardar("diferencias.csv", tramos)

# Escenario exploratorio para el tramo continuo posterior a Renca.
# En cada bloque mixto se conserva el total de cada fuerza al redondear.
zonas = ["Chacabuco desde Dolores", "San Martín", "Junín", "Ayacucho"]
partidos = FUERZAS[:3]


def repartir(ids, pesos):
    urna = [{k: 0 for k in partidos} for _ in zonas]
    for j, (ini, fin) in enumerate(zip(ids, ids[1:])):
        v = resta(c[fin], c[ini])
        for k in partidos:
            if j in (0, 4):
                urna[0 if j == 0 else -1][k] += v[k]
            else:
                izq = round(v[k] * pesos[j-1])
                urna[j-1][k] += izq
                urna[j][k] += v[k] - izq
    assert all(sum(u[k] for u in urna) == c[ids[-1]][k] - c[ids[0]][k] for k in partidos)
    return urna


def fracciones(a, b):
    return [a*w/(a*w+b) for w in (0.5, 1, 2)]


def escenarios():
    for inicio, dol, mer, fin in product(("SLrencaCuadro", "SLrenca"), ("SLdol", "SLtarde"),
                                         ("SLmerlo", "SLmerloAlt"), ("SL6", "SL6LN")):
        ids = [inicio, dol, "SLnoche", mer, "SLsal", fin]
        # El topónimo dudoso puede ir a uno u otro lado o quedar fuera del conteo de nombres.
        for a, b in ((1, 3), (1, 2), (2, 2)):
            for pesos in product(fracciones(2, 3), fracciones(a, b), fracciones(1, 2)):
                yield repartir(ids, pesos)


principal = repartir(["SLrencaCuadro", "SLdol", "SLnoche", "SLmerlo", "SLsal", "SL6"],
                     (2/5, 1/4, 1/3))
variantes = list(escenarios())
assert len(variantes) == 1296
salida = []
for i, zona in enumerate(zonas):
    muestras = [e[i] for e in variantes]
    m = [v["CON"] - v["PDP"] for v in muestras]
    assert all(v["UCR"] < max(v["CON"], v["PDP"]) for v in muestras)
    salida.append(dict(tramo=zona, **principal[i], UP_menos_dem_min=min(m), UP_menos_dem_max=max(m),
                       escenarios=len(m), tipo="simulación por localidades"))
guardar("san_luis_simulacion.csv", salida)
# Sensibilidad a composición distinta por localidad. Mantener el tamaño del
# subgrupo e intercambiar un voto popular por uno demócrata en la otra zona.
fragilidad = []
for i, zona in enumerate(zonas):
    u = principal[i]
    margen = u["CON"] - u["PDP"]
    ganador, segundo = ("CON", "PDP") if margen > 0 else ("PDP", "CON")
    cambios = abs(margen)//2 + 1
    # Cada fila es una perturbación separada. Las dos zonas pueden permutar votos.
    vecino = (1, 0, 3, 2)[i]
    assert principal[vecino][segundo] >= cambios and u[ganador] >= cambios
    fragilidad.append(dict(tramo=zona, margen_UP=margen, intercambios_para_invertir=cambios,
                           con=zonas[vecino]))
guardar("sensibilidad.csv", fragilidad)

sl = next(votos(r) for r in base if r["provincia"] == "San Juan" and r["departamento"] == "Santa Lucía")
sj = []
for ini, factor in product(("SJ5", "SJ5alt"), (0, 0.5, 1, 1.5)):
    v = resta(c["SJ9"], c[ini], {k: round(factor*x/4) for k,x in sl.items()})
    sj.append(dict(corte_inicial=ini, peso_mesa_pendiente=factor, **v))
guardar("nueve_de_julio.csv", sj)
print(len(tramos), "restas;", len(pruebas), "controles;", len(variantes), "escenarios de San Luis")
