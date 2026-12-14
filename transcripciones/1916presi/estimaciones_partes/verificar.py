"""Contraste independiente con programación lineal. Requiere SciPy."""
import numpy as np
from scipy.optimize import linprog
from calibrar import cadena, bandas, puntas, c, resta, repartir, proporcion, desplazamiento, centro


def extremos(ids, pesos, banda):
    # Dos variables por cada uno de los cinco tramos, incluida la porción
    # asignada a la izquierda de los tres tramos compartidos.
    v = repartir(ids,pesos)
    n = np.array([u["CON"]+u["PDP"] for u in v])
    flujos = [resta(c[y],c[x]) for x,y in zip(ids,ids[1:])]
    cotas = []
    for j,x in enumerate(flujos):
        if j in (0,4):
            cotas.extend([(x[k], x[k]) for k in ("CON","PDP")])
        else:
            cotas.extend([(0,x[k]) for k in ("CON","PDP")])
    f = np.zeros((4,2,10))
    a = np.zeros((4,2))
    for j in range(5):
        for k,partido in enumerate(("CON","PDP")):
            f[max(0,j-1),k,2*j+k] = 1
            if 0<j<4:
                f[j,k,2*j+k] = -1
                a[j,k] = flujos[j][partido]
    p = np.array(proporcion) + desplazamiento
    maximo = np.floor(n*(p+banda/100)+1e-9)
    minimo = np.ceil(n*(p-banda/100)-1e-9)
    mat = np.vstack([f[:,0], -f[:,0]])
    rhs = np.r_[maximo-a[:,0],a[:,0]-minimo]
    salida = []
    for j in range(4):
        par = []
        for s in (1,-1):
            r = linprog(s*f[j,0],mat,rhs,f.sum(axis=1),n-a.sum(axis=1),cotas,method="highs")
            if r.status==2:
                return None
            assert r.success and np.max(abs(r.x-r.x.round()))<1e-6
            par.append(round(2*(s*r.fun+a[j,0])-n[j]))
        salida.append(tuple(par))
    return salida


if __name__=="__main__":
    n = 0
    for ids in (puntas, ("SLrenca","SLtarde","SLnoche","SLmerloAlt","SLsal","SL6LN")):
        for pesos in ((2/5,1/4,1/3),(1/4,1/7,1/5),(4/7,2/3,1/2)):
            for banda in bandas.values():
                assert cadena(ids,pesos,banda) == extremos(ids,pesos,banda)
                n += 1
    assert [sum(r[k] for r in centro) for k in ("UCR","UP","DEM")] == [820,2383,2321]
    print(n, "controles de extremos coincidentes y suma de los tres partidos verificada")
