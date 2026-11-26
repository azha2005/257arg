"""Coteja la pérdida y el gradiente contra call.difp, y replica el ejemplo de 2019."""
import argparse
import io
import json
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np
import pandas as pd
from scipy.optimize import least_squares
from scipy.special import softmax

import patagonia
import rxc_calvo
from estudio import cv_fit


def residual(g, x, y, w, penalty, center):
    """call.difp del R sin covariable, evaluada directamente sobre las unidades."""
    free = np.exp(g.reshape(x.shape[1], y.shape[1] - 1))
    prob = free / (1 + free.sum(axis=1, keepdims=True))
    margins = (x @ prob - y[:, :-1]) * np.sqrt(w[:, None])
    return np.r_[margins.ravel(), np.sqrt(penalty) * (g - center)]


def logits(prob):
    return np.log(prob[:, :-1] / prob[:, -1:]).ravel()


def compare(x, y, w, penalty, rng, use_center=False, reference_fit=True):
    count = x.shape[1] * (y.shape[1] - 1)
    center = rng.normal(0, .3, count) if use_center else np.zeros(count)

    def direct(g):
        return residual(g, x, y, w, penalty, center)

    minimize = rxc_calvo.minimize
    errors = []

    def check(fun, start, *args, **kwargs):
        for _ in range(6):
            g = rng.normal(0, .7, count)
            v = rng.normal(size=count)
            v /= np.linalg.norm(v)
            loss, gradient = fun(g)
            rr = direct(g)
            eps = 1e-5
            right, left = direct(g + eps * v), direct(g - eps * v)
            numerical = (right @ right - left @ left) / (2 * eps)
            errors.append((abs(loss - rr @ rr), abs(gradient @ v - numerical)))
        return minimize(fun, start, *args, **kwargs)

    with patch.object(rxc_calvo, "minimize", check):
        local = rxc_calvo.fit(x, y, const=penalty, w=w, g0=center)
    loss_error, gradient_error = np.max(errors, axis=0)
    np.testing.assert_allclose(local.sum(axis=1), 1, atol=1e-12)
    assert loss_error < 1e-8 and gradient_error < 1e-5
    rr = direct(logits(local))
    stats = dict(objetivo_python=float(rr @ rr), discrepancia_perdida=float(loss_error),
                 error_derivada_direccional=float(gradient_error))
    if reference_fit:
        runs = [least_squares(direct, start, ftol=1e-11, gtol=1e-11, xtol=1e-11)
                for start in (center, rng.normal(0, .3, count))]
        best = min(runs, key=lambda fit: fit.cost)
        assert best.success
        p = best.x.reshape(x.shape[1], y.shape[1] - 1)
        reference = softmax(np.c_[p, np.zeros(len(p))], axis=1)
        stats.update(objetivo_independiente=float(2 * best.cost),
                     diferencia_max_celda_pp=float(100 * abs(reference - local).max()))
    return local, stats


def as_proportions(counts):
    return counts.div(counts.sum(axis=1), axis=0).to_numpy()


def check_case(a, b, rng):
    x, y = as_proportions(a), as_proportions(b)
    w = b.sum(axis=1).to_numpy()
    w = w / w.mean()
    lam, _ = cv_fit(x, y, w)
    unweighted, r = compare(x, y, np.ones(len(x)), .001, rng)
    main, weighted = compare(x, y, w, lam * len(x), rng)
    alt_order = [*range(1, y.shape[1]), 0]
    alt = rxc_calvo.fit(x, y[:, alt_order], const=.001)
    return dict(R_sin_covariable=r, ponderado=weighted,
                residual_margen_calvo_pp=float(100 * abs(np.average(x @ unweighted - y, weights=w, axis=0)).max()),
                residual_margen_principal_pp=float(100 * abs(np.average(x @ main - y, weights=w, axis=0)).max()),
                cambio_base_calvo_max_pp=float(100 * abs(unweighted - alt[:, np.argsort(alt_order)]).max()))


def benchmark_2019(archivo, rng):
    with ZipFile(archivo) as z:
        data = pd.read_stata(io.BytesIO(z.read(next(n for n in z.namelist() if n.endswith(".dta")))),
                             convert_categoricals=False)
        text = z.read(next(n for n in z.namelist() if n.startswith("TransferenciasResultados"))).decode("latin1")
    electors = data.iloc[:, 5].to_numpy(dtype=float)
    xp = data.iloc[:, 6:16].to_numpy(dtype=float) / electors[:, None]
    yp = data.iloc[:, 16:22].to_numpy(dtype=float) / electors[:, None]
    x = np.c_[xp, 1 - xp.sum(axis=1)]
    y = np.c_[yp, 1 - yp.sum(axis=1)]
    weights = np.ones(len(x))
    fitted, stats = compare(x, y, weights, .001, rng, reference_fit=False)
    counts_r = np.array([[int(v) for v in line.split()[-7:]]
                         for line in text.splitlines()[1:] if line.strip()])
    reconstructed = np.maximum(counts_r, .5)
    reconstructed /= reconstructed.sum(axis=1, keepdims=True)
    assert reconstructed.shape == fitted.shape
    rr = residual(logits(reconstructed), x, y, weights, .001, np.zeros(fitted[:, :-1].size))
    mass = (x * electors[:, None]).sum(axis=0)
    assert np.max(abs(counts_r.sum(axis=1) - mass)) <= y.shape[1] / 2
    return dict(stats, mesas=len(x), filas_residual_negativo_origen=int((x[:, -1] < -1e-12).sum()),
                filas_residual_negativo_destino=int((y[:, -1] < -1e-12).sum()),
                minimo_residual_origen=float(x[:, -1].min()), objetivo_R_reconstruido=float(rr @ rr),
                masa_con_distinto_destino_pct=float(50 * (mass @ abs(fitted - reconstructed).sum(axis=1)) / mass.sum()))


def main(archivo):
    rng = np.random.default_rng(84)
    x = rng.dirichlet([1, 1, 1], size=40)
    known = rng.dirichlet([2, 2, 2, 2], size=x.shape[1])
    synthetic, diag = compare(x, x @ known, rng.uniform(.3, 1.8, len(x)), 1e-9, rng, use_center=True)
    diag["error_recuperacion_pp"] = float(abs(synthetic - known).max() * 100)
    assert diag["error_recuperacion_pp"] < .001
    result = {"sintetico_ponderado_y_centrado": diag, "calvo_2019": benchmark_2019(archivo, rng)}
    result["patagonia"] = {key: check_case(a, b, rng) for key, (a, b, _) in patagonia.bases().items()}
    path = patagonia.HERE / "AUDITORIA_CALVO.json"
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(path)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--calvo", type=Path,
                        default=Path.home() / "Downloads" / "Codigo y Data Transferencias PASO-General para R-2019.zip")
    main(parser.parse_args().calvo)
