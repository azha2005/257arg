"""Sensibilidad legislativa condicionada a la serie de electores. Python 3.10+."""
from math import ceil, floor
from statistics import quantiles
import json
import unicodedata
from itertools import product
from estimar import BASE, leer, guardar, c, cb, cruz, rio, zonas, principal, repartir, fracciones, resta


def cuota(a, b):
    return a/(a+b)


def percentil(x, p):
    return quantiles(x, n=100, method="inclusive")[p-1]


def entero(x):
    return 0 if x == "-" else int(x)


# Mismo colegio, fecha y escrutinio previo a la complementaria en los dos expedientes.
dep = leer("../../1916dip/colegios_diputados_15abril.csv")
pre = leer("../apym_1916/salta_colegios.csv")
assert len(pre) == len(dep) == 38
salta = []
for x, y in zip(dep, pre, strict=True):
    assert x["colegio_numero"] == y["numero"] and x["sufragantes"] == y["votantes"]
    de = cuota(entero(y["Outes"]), entero(y["Uriburu"]))
    fila = dict(colegio=y["numero"], nombre=x["colegio_nombre"], votantes=x["sufragantes"],
                electores_pct=100*de)
    for nombre, a, b in (("principal", "Carlos Outes", "Agustín Usandivaras"),
                         ("alternativa", "Abraham Echazú", "Julio Cornejo")):
        dd = cuota(entero(x[a]), entero(x[b]))
        fila["dip_"+nombre] = 100*dd
        fila["error_"+nombre] = abs(de-dd)*100
    salta.append(fila)
guardar("salta_pares.csv", salta)
assert sum(int(r["votantes"]) for r in salta) == 18229
errores = [r["error_principal"] for r in salta]
otros = [r["error_alternativa"] for r in salta]
bandas = {f"P{p}":percentil(errores,p) for p in (90,95)}
bandas["P95 alternativo"] = percentil(otros,95)
bandas["máximo"] = max(errores)
print("Salta", bandas, "P90 alternativo",percentil(otros,90))

def normal(s):
    return unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode()


d = json.loads((BASE.parents[2]/"mapas/mapa1916dip/dataset_1916.json").read_text(encoding="utf8"))
votos = {}
for t,u in zip(d["territories"],d["modes"][0]["units"],strict=True):
    if t["p"] in ("San Luis","Córdoba"):
        votos[t["p"], normal(t["n"])] = ({d["candidates"][k]["n"]:v for k,v,_ in u["lines"]},u.get("note",""))
cordoba = []
for nombre, v in {**cb, "Cruz del Eje":cruz, "Río Seco":rio}.items():
    if nombre in ("General Roca","Juárez Célman"):
        continue  # Cantón da el mismo dato en ambos.
    w, nota = votos["Córdoba",normal(nombre)]
    el = 100*cuota(v["UCR"], v["PDP"])
    leg = 100*cuota(w["Unión Cívica Radical"], w["Demócrata"])
    cordoba.append(dict(departamento=nombre, electores_pct=el, diputados_pct=leg, distancia_pp=abs(el-leg),
                        tipo="prensa" if nombre in cb else "estimado", nota_diputados=nota))
guardar("cordoba_pares.csv", cordoba)
dif = [r["distancia_pp"] for r in cordoba if r["tipo"]=="prensa"]
assert len(dif)==21
print("Córdoba",len(dif),percentil(dif,90),percentil(dif,95),max(dif),cordoba[-2:])

nombres = ["Chacabuco", "San Martín", "Junín", "Ayacucho"]
legis = [votos["San Luis",normal(n)] for n in nombres]
proporcion = [cuota(v["Unión Popular"],v["Demócrata"]) for v,_ in legis]
acta = {(r["categoria"],r["bloque"]):int(r["votos"]) for r in leer("acta_47d.csv")}
def cuota_acta(categoria):
    return cuota(acta[categoria,"UP"],acta[categoria,"DEM"])
desplazamiento = cuota_acta("electores") - cuota_acta("diputados")
print("Desplazamiento San Luis en puntos",100*desplazamiento)
puntas = ("SLrencaCuadro","SLdol","SLnoche","SLmerlo","SLsal","SL6")


def cadena(ids, pesos, banda, sesgo=desplazamiento):
    # xi = populares enviados a la izquierda del bloque mixto i.
    # La primera y la última entrega son fijas. Los márgenes internos de
    # cada fuerza se acotan tanto por el telegrama como por su capacidad.
    urnas = repartir(ids, pesos)
    tramos = [resta(c[y],c[x]) for x,y in zip(ids,ids[1:])]
    n = [v["CON"]+v["PDP"] for v in urnas]
    b = [v["CON"] for v in tramos]
    limites = [(0,0)]
    for j, v in enumerate(tramos[1:4]):
        tam = round(pesos[j]*v["CON"]) + round(pesos[j]*v["PDP"])
        limites.append((max(0,tam-v["PDP"]),min(tam,v["CON"])))
    limites.append((b[-1],b[-1]))
    # Populares del departamento j = b[j] - x[j] + x[j+1].
    cupos = [(max(0,ceil((p+sesgo-banda/100)*m-1e-9)),min(m,floor((p+sesgo+banda/100)*m+1e-9)))
             for p,m in zip(proporcion,n)]
    antes = [limites[0]]
    for j,(minimo,maximo) in enumerate(cupos):
        lo, hi = antes[-1]
        a, z = limites[j+1]
        antes.append((max(a,lo+minimo-b[j]),min(z,hi+maximo-b[j])))
        if antes[-1][0]>antes[-1][1]:
            return None
    despues = [limites[-1]]
    rangos = []
    for j in reversed(range(4)):
        l, h = cupos[j]
        a, z = despues[-1]
        lo, hi = antes[j]
        rangos.append((max(l,b[j]-hi+a),min(h,b[j]-lo+z)))
        u,v = limites[j]
        despues.append((max(u,b[j]+a-h),min(v,b[j]+z-l)))
    margenes = [(2*l-m,2*h-m) for (l,h),m in zip(reversed(rangos),n)]
    assert all(x<=y for x,y in margenes)
    assert all(u["UCR"]*2 < m for u,m in zip(urnas,n))
    return margenes


def central():
    # Minimiza en continuo la suma de desvíos cuadrados ponderados por tamaño
    # de cada par. Se redondean por restos mayores y se verifica la secuencia.
    n = [v["CON"]+v["PDP"] for v in principal]
    total = sum(v["CON"] for v in principal)
    referencia = [p+desplazamiento for p in proporcion]
    corr = (total-sum(m*p for m,p in zip(n,referencia)))/sum(n)
    real = [(p+corr)*m for m,p in zip(n,referencia)]
    est = [floor(x) for x in real]
    for j in sorted(range(4), key=lambda j:real[j]-est[j],reverse=True)[:total-sum(est)]:
        est[j] += 1
    anterior = dict.fromkeys(("UCR","CON","PDP"),0)
    sal = []
    for j,(nom,u,m,pop) in enumerate(zip(nombres,principal,n,est)):
        v = dict(UCR=u["UCR"], CON=pop, PDP=m-pop)
        parte = resta(c[puntas[j+1]], c[puntas[j]])
        izquierda = resta(v,anterior)
        if j<3:
            siguiente = resta(c[puntas[j+2]], c[puntas[j+1]])
            asignado = resta(izquierda,parte)
            assert min(asignado.values()) >= 0
            resto = resta(siguiente,asignado)
            assert min(resto.values()) >= 0
            anterior = {k:-asignado[k] for k in asignado}
        else:
            ultimo = resta(c[puntas[-1]], c[puntas[-2]])
            assert resta(izquierda, ultimo) == parte
        sal.append(dict(tramo=zonas[j],UCR=v["UCR"],UP=pop,DEM=m-pop,margen_UP=2*pop-m,
                        UP_sobre_par_dip_pct=100*proporcion[j],nota_diputados=legis[j][1]))
    assert sum(est)==total
    return sal


centro = central()
salidas = []
for clave, amplitud in bandas.items():
    base = cadena(puntas,(2/5,1/4,1/3),amplitud)
    assert base
    for j,(lo,hi) in enumerate(base):
        assert lo <= centro[j]["margen_UP"] <= hi
        centro[j][clave+"_min"] = lo
        centro[j][clave+"_max"] = hi
    familia = []
    for inicio,dol,mer,fin in product(("SLrencaCuadro","SLrenca"), ("SLdol","SLtarde"),
                                      ("SLmerlo","SLmerloAlt"), ("SL6","SL6LN")):
        ids = (inicio,dol,"SLnoche",mer,"SLsal",fin)
        for a,b in ((1,3),(1,2),(2,2)):
            for pesos in product(fracciones(2,3),fracciones(a,b),fracciones(1,2)):
                familia.append(cadena(ids,pesos,amplitud))
    compatibles = [r for r in familia if r]
    assert len(familia)==1296
    for i,nom in enumerate(nombres):
        salidas.append(dict(departamento=nom,banda=clave,puntos=amplitud,compatibles=len(compatibles),
                            examinadas=len(familia),margen_min=min(v[i][0] for v in compatibles),
                            margen_max=max(v[i][1] for v in compatibles)))
guardar("san_luis_calibrado.csv",centro)
guardar("bandas.csv",salidas)
