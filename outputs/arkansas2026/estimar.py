"""Estima la tabla gobernador × Senado con los márgenes de cada precinto."""
import csv
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "transferencias"))
from rxc_calvo import fit

ORIGEN = ("sanders", "love", "shelby", "governor_no_valid_vote")
DESTINO = ("cotton", "shoffner", "wadlin", "senate_no_valid_vote")


def ajustar(matriz, origen, destino):
    """Ajuste biproporcional de una matriz inicial a cada par de márgenes."""
    soporte = (origen[:, :, None] > 0) & (destino[:, None, :] > 0)
    flujos = np.where(soporte, matriz[None, :, :], 0.0)
    for _ in range(5000):
        filas = flujos.sum(axis=2)
        flujos *= np.divide(origen, filas, out=np.zeros_like(filas), where=filas > 0)[:, :, None]
        columnas = flujos.sum(axis=1)
        flujos *= np.divide(destino, columnas, out=np.zeros_like(columnas), where=columnas > 0)[:, None, :]
        if np.max(np.abs(flujos.sum(axis=2) - origen)) < 1e-7:
            np.testing.assert_allclose(flujos.sum(axis=1), destino, atol=1e-7, rtol=0)
            return flujos
    raise RuntimeError("El ajuste biproporcional no convergió")


def main():
    with (HERE / "arkansas_2026_precintos.csv").open(encoding="utf-8", newline="") as archivo:
        datos = list(csv.DictReader(archivo))
    assert len({(r["county_fips"], r["precinct_id"]) for r in datos}) == len(datos) == 2768
    assert len({r["county_fips"] for r in datos}) == 75
    n = np.array([int(r["ballots_cast"]) for r in datos])
    origen, destino = (
        np.array([[int(r[c]) for c in columnas] for r in datos])
        for columnas in (ORIGEN, DESTINO)
    )
    for lado in (origen, destino):
        assert np.all(lado >= 0)
        np.testing.assert_array_equal(lado.sum(axis=1), n)
    assert n.sum() == 894896
    validos = n > 0
    x = origen[validos] / n[validos, None]
    y = destino[validos] / n[validos, None]
    modelos = {
        "ponderado": n[validos] / n[validos].mean(),
        "sin_ponderar": None,
    }
    flujos = {
        k: ajustar(fit(x, y, w=w), origen, destino)
        for k, w in modelos.items()
    }
    minimo = np.maximum(0, origen[:, :, None] + destino[:, None, :] - n[:, None, None])
    maximo = np.minimum(origen[:, :, None], destino[:, None, :])
    for flujo in flujos.values():
        assert np.all(flujo >= minimo - 1e-7)
        assert np.all(flujo <= maximo + 1e-7)
    zonas = {
        "Arkansas": np.ones(len(datos), dtype=bool),
        "Franklin County": np.array([r["county_fips"] == "05047" for r in datos]),
    }
    salida = {}
    for nombre, filtro in zonas.items():
        salida[nombre] = {
            "flujos": {k: v[filtro].sum(axis=0).tolist() for k, v in flujos.items()},
            "minimo": minimo[filtro].sum(axis=0).tolist(),
            "maximo": maximo[filtro].sum(axis=0).tolist(),
            "origen": origen[filtro].sum(axis=0).tolist(),
            "destino": destino[filtro].sum(axis=0).tolist(),
            "minimo_shelby_mayores": int(np.maximum(
                0, origen[filtro, 2] + destino[filtro, :2].sum(axis=1) - n[filtro]
            ).sum()),
        }
    (HERE / "flujos.json").write_text(json.dumps(salida, indent=2) + "\n", encoding="utf-8")
    for nombre, zona in salida.items():
        print(nombre, {k: np.round(f[2], 1).tolist() for k, f in zona["flujos"].items()})
        print("Límites Shelby", zona["minimo"][2], zona["maximo"][2])


if __name__ == "__main__":
    main()
