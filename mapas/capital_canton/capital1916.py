"""Presidente 1916 en el visor de Capital: votos de las listas de electores por circunscripción de La Prensa y La Vanguardia.

La planilla 36 del CD de Cantón y Jorrat invierte UCR y socialistas en las circunscripciones 2, 4 y 8 y yerra los
socialistas de la 15 y la 19 (ver mapas/mapa1916 y transcripciones/1916presi/capital_laprensa.csv). Se reemplazan los
votos de las dos listas con esa transcripción; inscriptos y votantes siguen siendo los del CD.
"""
import csv
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(AQUI, "..", "..", "transcripciones", "1916presi", "capital_laprensa.csv")


def para_visor(e):
    filas = {r["circ"]: r for r in csv.DictReader(open(CSV, encoding="utf-8"))}
    assert [c["n"] for c in e["cols"]] == ["U.C.R", "SOCIALISTA"], e["cols"]
    U = e["u"]["T"]
    assert set(filas) == set(U), (sorted(filas), sorted(U))
    cambios = []
    for c, r in filas.items():
        nuevo = [float(r["radicales"]), float(r["socialistas"])]
        if U[c]["p"] != nuevo:
            cambios.append({"circ": int(c), "cd": U[c]["p"], "prensa": nuevo})
        U[c]["p"] = nuevo
    e["tot"]["p"] = [sum(U[c]["p"][i] for c in U) for i in range(2)]
    e["notas"] = [
        "Votos para las listas de electores por circunscripción: La Prensa, 7 y 12 de abril de 1916, p. 11 "
        "(circunscripciones 1 a 14) y La Vanguardia, 13 y 14 de abril de 1916, p. 2 (15 a 20), como el atlas presidencial "
        "de 1916. Inscriptos y votantes: CD de Cantón y Jorrat, planilla 36.",
        "La planilla 36 del CD invierte UCR y socialistas en las circunscripciones 2, 4 y 8 y yerra los socialistas de "
        "la 15 y la 19; acá se usan las cifras de los diarios.",
        "El Partido Demócrata Progresista no presentó lista de electores en la Capital (acta de proclamación de la "
        "Junta Escrutadora, expediente 21-P-1916, pp. 6-7)."] + e["notas"]
    e["fuente"] = "La Prensa y La Vanguardia, abril de 1916 (votos); CD de Cantón y Jorrat (inscriptos y votantes)"
    return e, {"n": e["n"], "circunscripciones_cambiadas": cambios, "total": e["tot"]["p"]}
