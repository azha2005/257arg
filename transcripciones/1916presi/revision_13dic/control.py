"""Controles del relevamiento del 13 de diciembre. Solo biblioteca estándar."""
import csv
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent


def leer(nombre):
    with (BASE / nombre).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


sde = leer("santiago_acta88.csv")
assert len(sde) == len({(r["lista"], r["orden"]) for r in sde}) == 40
rangos = {}
for partido, cantidad in (("UD", 4), ("UCR", 10), ("PDP", 0), ("PS", 0)):
    filas = [r for r in sde if r["lista"] == partido]
    assert sorted(int(r["orden"]) for r in filas) == list(range(1, 11))
    assert sum(r["proclamado_p13"] == "sí" for r in filas) == cantidad
    votos = [int(r["votos_nominales"]) for r in filas]
    rangos[partido] = min(votos), max(votos)
u, d = rangos["UCR"], rangos["UD"]
assert (u[0] - d[1], u[1] - d[1]) == (4, 6)
wiki = json.loads((BASE.parent / "wiki_provincias_1916.json").read_text("utf8"))
w = wiki["Santiago del Estero"]
assert w["UCR"] < u[0] and w["CON"] < d[0] and w["PDP"] is None

mesa = leer("rivadavia_mesa5.csv")
assert len(mesa) == len({r["candidato"] for r in mesa}) == 10
assert all((r["colegio"], r["mesa"], r["votos"]) == ("11", "5", "82") for r in mesa)
electores = [r for r in mesa if r["cargo"] == "elector"]
assert len(electores) == 8
provincia = leer("../../1916dip/electores_proclamacion_1mayo.csv")
assert {r["candidato"] for r in electores} == {r["candidato"] for r in provincia[:8]}

parciales = leer("parciales.csv")
assert len(parciales) == len({(r["archivo"], r["unidad"], r["alcance"]) for r in parciales}) == 8
cortes = [r for r in parciales if r["provincia"] == "San Luis" and r["categoria"] == "electores"]
assert len(cortes) == 3
lp27, lv, lp31 = cortes


def salto(origen):
    return {k: int(lp31[k]) - int(origen[k]) for k in ("UCR", "UP_popular", "Demócratas")}


assert list(salto(lv).values()) == [250, 119, 281]
assert list(salto(lp27).values()) == [340, 119, 281]
print(json.dumps(dict(rangos_santiago=rangos, margen_extremos=u[0]-d[1],
                      margen_maximos=u[1]-d[1], electores_mesa5=len(electores),
                      tramo_pringles_LV_LP=salto(lv), tramo_pringles_LP=salto(lp27)),
                 ensure_ascii=False, indent=2))
