"""Diputados 1930 → diputados o presidente 1931 en Capital, a partir de Cantón y Jorrat."""
import argparse
from pathlib import Path

import estimar
import pandas as pd


HERE = Path(__file__).resolve().parent
FUENTE = HERE.parent / "datos/canton_ciudad/cd_largo.csv"
SALIDA = HERE / "1930d_1931d_capital"
SALIDA_PRESIDENTE = HERE / "1930d_1931p_capital"
RESTO = "Sin voto de lista desglosado"
PRESIDENTE = {
    "De la Torre (Alianza)": ["ALIANZA DEMÓCRATA SOCIALISTA"],
    "Justo (Concordancia)": ["SOCIALISTA IND.", "DEMÓCRATA NAC.", "UCR ANTIPERSONALISTA"],
    "Giacobini (Salud Pública)": ["SALUD PÚBLICA"],
}


def leer(cd, planilla, padron, listas):
    datos = cd.loc[cd.n.eq(planilla)].pivot(
        index="unidad_num", columns="columna", values="valor"
    ).sort_index()
    datos.index = datos.index.astype(int)
    columnas = {c for grupo in listas.values() for c in grupo}
    if set(datos.columns) != columnas | {padron, "VOTANTES"}:
        raise ValueError(f"Cambió el formato de la planilla {planilla}")
    if datos.isna().any().any() or (datos < 0).any().any():
        raise ValueError(f"Hay valores ausentes o negativos en la planilla {planilla}")
    votos = pd.DataFrame({
        nombre: datos[grupo].sum(axis=1) for nombre, grupo in listas.items()
    }).astype(int)
    votos[RESTO] = datos[padron].astype(int) - votos.sum(axis=1)
    if (votos[RESTO] < 0).any():
        raise ValueError(f"Votos de lista por encima del padrón en {planilla}")
    inconsistencias = datos.index[datos[list(columnas)].sum(axis=1) > datos.VOTANTES]
    return votos, inconsistencias.tolist()


def listas_diputados(otras):
    return {
        "Partido Socialista": ["SOCIALISTA"],
        "Socialistas independientes": ["SOCIALISTA INDEPENDIENTE"],
        "Salud Pública": ["SALUD PÚBLICA"],
        "Otras listas": otras,
    }


def preparar(*, presidente=False):
    cd = pd.read_csv(FUENTE)
    origen = {
        "UCR (yrigoyenista)": ["UCR"],
        **listas_diputados(["POPULAR", "COMUNISTA DE LA REP. ARG.", "COMUNISTA"]),
    }
    destino = PRESIDENTE if presidente else listas_diputados([
        "POPULAR", "CONCENTR. NAC. REPUBLICANA", "CONCENTRACIÓN OBRERA", "REPUBLICANO",
    ])
    planilla = 47 if presidente else 46
    A, inc1930 = leer(cd, 45, "INSCRIPTOS", origen)
    B, inc1931 = leer(cd, planilla, "ELECTORES HÁBILES", destino)
    if A.index.tolist() != list(range(1, 21)) or not A.index.equals(B.index):
        raise ValueError("Se esperaban las mismas 20 circunscripciones en ambos comicios")
    for tabla in (A, B):
        tabla.index = pd.MultiIndex.from_arrays(
            [["01"] * len(tabla), tabla.index], names=["distrito_id", "circunscripcion"]
        )
    ea, eb = A.sum(axis=1), B.sum(axis=1)
    ctl = {
        "fuente": f"Cantón y Jorrat, CD de Elecciones en la ciudad, planillas 45 y {planilla}",
        "base_medida": "Padrón; residual = inscriptos menos el voto de las listas desglosadas",
        "comunes": len(A),
        "usados": len(A),
        "unidades_por_provincia": {"01": {"circuitos": 0, "grupos_circuitos": 0, "departamentos": len(A)}},
        "electores_origen_usados": int(ea.sum()),
        "electores_origen_total": int(ea.sum()),
        "electores_destino_usados": int(eb.sum()),
        "electores_destino_total": int(eb.sum()),
        "votos_de_lista_superan_votantes": {"1930": inc1930, "1931": inc1931},
    }
    return A, B, A.div(ea, axis=0), B.div(eb, axis=0), eb / eb.mean(), A.columns, B.columns, ctl


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--presidente", action="store_true", help="Usar la presidencial como destino")
    args = parser.parse_args()
    estimar.main(
        "1930d", "1931p" if args.presidente else "1931d",
        out=SALIDA_PRESIDENTE if args.presidente else SALIDA,
        preparado=preparar(presidente=args.presidente),
    )
