"""Validación por bloques espaciales de variantes RxC, sobre unidades observadas."""
from pathlib import Path
import json
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")

import geopandas as gpd
import numpy as np
import pandas as pd
from scipy.cluster.vq import kmeans2
from scipy.spatial.distance import cdist

HERE = Path(__file__).resolve().parent
TR = HERE.parent
ROOT = TR.parent
sys.path[:0] = [str(TR), str(TR / "provinciales")]
from estimar import DISTRITOS, prepare
from estudio import cv_fit
from rxc_calvo import fit

AEA = "+proj=aea +lat_1=-28 +lat_2=-45 +lat_0=-35 +lon_0=-64 +datum=WGS84 +units=m"
DISTRICTS = ("01", "02", "04", "07", "16", "20", "21")
PAT = TR / "provinciales"
RADIOS = ROOT / "analisis" / "uninominal" / "shp_radios"
SEEDS = (73, 817)


def coordinates():
    # Localización aproximada con los puntos interiores de los radios,
    # ponderados por población. Se usa solo para calcular distancias.
    result = {}
    filename = "geometria/circuitos_serie/por_anio/{}/aproximada/shp/circuitos_argentina.shp"
    for year in (2023, 2025):
        source = gpd.read_file(ROOT / filename.format(year), columns=["dist", "seccion", "circuito"])
        source = source[source.dist.isin(DISTRICTS) & source.seccion.str.isdecimal().fillna(False)].to_crs(AEA)
        for r in source.itertuples():
            if r.geometry is not None and not r.geometry.is_empty:
                point = r.geometry.representative_point()
                result[(r.dist, int(r.seccion), r.circuito.lstrip("0"))] = (point.x, point.y)
    census = {}
    for dist in DISTRICTS:
        radios = gpd.read_file(next(RADIOS.glob(f"{dist}_*.shp")), columns=["circ", "population"]).to_crs(AEA)
        points = radios.geometry.representative_point()
        for key, part in radios[radios.population.gt(0)].groupby("circ"):
            _, section, circuit = key.split("-", 2)
            if section.isdecimal():
                xy = np.c_[points.loc[part.index].x, points.loc[part.index].y]
                census[(dist, int(section), circuit)] = np.average(xy, axis=0, weights=part.population)
    return result | census


def patagonia_geocodes(coords):
    maps = {
        "chubut": pd.read_csv(PAT / "patagonia_chubut_circuitos.csv").rename(
            columns={"seccion_id": "seccion", "circuito_id": "circuito"}),
        "santacruz": pd.read_csv(PAT / "patagonia_santacruz_circuitos.csv").query("anio == 2025"),
    }
    # Las escuelas 2025 del sigE sirven de respaldo para circuitos sin
    # polígonos georreferenciados en el inventario de 2025.
    schools = PAT.parent / "provinciales2023" / "fuentes"
    for dist in ("07", "20"):
        path = schools / f"sige_locales_2025_{dist}.geojson"
        if path.exists():
            g = gpd.read_file(path).to_crs(AEA)
            g["seccion"] = g.secc.str.split("_").str[-1]
            for (section, code), rows in g.groupby(["seccion", "circu"]):
                if section.isdecimal() and str(code):
                    coords.setdefault((dist, int(section), str(code).lstrip("0")),
                                      (rows.geometry.x.mean(), rows.geometry.y.mean()))
    for province, dist in [("chubut", "07"), ("santacruz", "20")]:
        weights = pd.read_pickle(TR / "circ_2025.pkl")[1].loc[dist]
        ans = {}
        for unit, group in maps[province].drop_duplicates(["seccion", "circuito"]).groupby("unidad"):
            keys = [(int(r.seccion), str(r.circuito)) for r in group.itertuples()
                    if (dist, int(r.seccion), str(r.circuito)) in coords]
            if keys:
                values = weights.reindex(keys, fill_value=0).to_numpy()
                if values.sum():
                    ans[unit] = np.average([coords[(dist, *key)] for key in keys], axis=0, weights=values)
        yield province, ans


def cross_validation(a, b, coords):
    matched = a.index.isin(coords)
    cohort = b.to_numpy().sum()
    a, b = a.loc[matched], b.loc[matched]
    if len(a) < 20:
        return
    ycols = b.columns[b.sum() > 0]
    x = a.div(a.sum(axis=1), axis=0).to_numpy()
    y = b[ycols].div(b.sum(axis=1), axis=0).to_numpy()
    w = b.sum(axis=1).to_numpy()
    pos = np.asarray([c not in ("Blanco y nulo", "No votó") for c in ycols])
    xy = np.array([coords[key] for key in a.index]) / 1000
    results = []
    for seed in SEEDS:
        centers, fold = kmeans2(xy, 5, minit="++", seed=seed)
        for block in np.unique(fold):
            train, test = fold != block, fold == block
            xi, yi, wi = x[train], y[train], w[train]
            wi = wi / wi.mean()
            lam, _ = cv_fit(xi, yi, wi)
            global_fit = fit(xi, yi, w=wi, const=lam * len(xi))
            center = np.log(global_fit[:, :-1] / global_fit[:, -1:]).ravel()
            distance = cdist(centers[[block]], xy[train])[0]
            pred = {
                "RxC provincial": x[test] @ global_fit,
                "Media provincial": np.broadcast_to(np.average(yi, axis=0, weights=wi), (test.sum(), y.shape[1])),
            }
            h = {}
            for frac in (.25, .5):
                tag = str(int(100 * frac))
                h[tag] = bandwidth = max(1., float(np.quantile(distance, frac)))
                nearby = np.exp(-(distance / bandwidth) ** 2)
                weights = wi * nearby
                if weights.sum() == 0:
                    weights = wi.copy()
                weights /= weights.mean()
                # Encoge los logits locales hacia los provinciales y evita
                # un ajuste casi libre con pocas unidades de peso efectivo.
                local = fit(xi, yi, w=weights, const=max(lam, 1e-4) * len(xi), g0=center)
                pred[f"RxC espacial {tag}"] = x[test] @ local
                if frac == .5:
                    mean = np.average(yi, axis=0, weights=weights)
                    pred["Media espacial 50"] = np.broadcast_to(mean, (test.sum(), y.shape[1]))
            for model, prediction in pred.items():
                error = (prediction - y[test]) ** 2
                pred_pos, true_pos = prediction[:, pos], y[test][:, pos]
                pred_pos = pred_pos / pred_pos.sum(axis=1, keepdims=True)
                ok = true_pos.sum(axis=1) > 0
                share = true_pos[ok] / true_pos[ok].sum(axis=1, keepdims=True)
                ww = w[test]
                results.append(dict(semilla=seed, bloque=int(block), modelo=model,
                                    n_entrenamiento=int(train.sum()), n_prueba=int(test.sum()),
                                    electores=int(ww.sum()), electores_positivos=int(ww[ok].sum()),
                                    sse_pp2=float(10_000 * (ww @ error.mean(axis=1))),
                                    sse_positivos_pp2=float(10_000 * (ww[ok] @ ((pred_pos[ok] - share)**2).mean(axis=1))),
                                    h25_km=h["25"], h50_km=h["50"]))
    return results, len(a), w.sum() / cohort


def main():
    coords = coordinates()
    cases = []
    for src, dst in (("2019p", "2023p"), ("2023p", "2023b"), ("2023p", 2025)):
        a, b, *_ = prepare(src, dst)
        for dist in DISTRICTS:
            mask = a.index.get_level_values(0) == dist
            x, y = a.loc[mask], b.loc[mask]
            cases.append((f"{src}_{dst}", DISTRITOS[dist], x.loc[:, x.sum() > 0], y, coords))
    for province, locations in patagonia_geocodes(dict(coords)):
        prefix = f"{province}_gob2023_dn2025"
        for variant in ("", "_sublemas") if province == "santacruz" else ("",):
            path = PAT / "resultados" / (prefix + variant)
            a = pd.read_csv(path / "origen_observado.csv", index_col=0)
            b = pd.read_csv(path / "destino_observado.csv", index_col=0)
            cases.append(("gob2023_dn2025" + variant, "Santa Cruz" if province == "santacruz" else "Chubut",
                          a, b, locations))
    records, coverage = [], []
    for case, district, a, b, geometry in cases:
        checked = cross_validation(a, b, geometry)
        if checked is None:
            print(case, district, "sin suficientes unidades georreferenciadas", flush=True)
            continue
        runs, n, share = checked
        records.extend(dict(par=case, distrito=district, **o) for o in runs)
        coverage.append(dict(par=case, distrito=district, unidades=n, unidades_originales=len(a),
                             proporcion_padron=float(share)))
        print(case, district, n, f"{share:.2%}", flush=True)
    data = pd.DataFrame(records)
    data.to_csv(HERE / "bloques.csv", index=False, encoding="utf-8-sig")
    summary = data.groupby(["par", "distrito", "modelo"])[
        ["electores", "electores_positivos", "sse_pp2", "sse_positivos_pp2"]].sum().reset_index()
    summary["rmse_pp"] = np.sqrt(summary.sse_pp2 / summary.electores)
    summary["rmse_positivos_pp"] = np.sqrt(summary.sse_positivos_pp2 / summary.electores_positivos)
    summary[["par", "distrito", "modelo", "rmse_pp", "rmse_positivos_pp"]].to_csv(
        HERE / "resultados.csv", index=False, encoding="utf-8-sig", float_format="%.4f")
    (HERE / "cobertura.json").write_text(json.dumps(coverage, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
