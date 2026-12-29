"""Compare the four selected motifs in each field, using the archived years."""
import argparse
import csv
import importlib.util
import json
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
ASPECTS = "PNFE"
MEMBERS = {"1": "NP", "2": "PE", "3": "NE", "4": "FE", "5": "NF", "6": "PF"}
TRIALS = 1999
EPS = 1e-12


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


prior = load_module("tetrad_periods", HERE.parent / "tetrad-periods-1526-2025/check.py")
archive = prior.archive
START, PERIODS, FIELDS = prior.START, prior.PERIODS, prior.FIELDS


def flags(codes):
    """An unknown pair has no observed indicators, even for unselected aspects."""
    return np.array([[int(a in MEMBERS[c]) for a in ASPECTS] if c != "?" else [np.nan]*4
                     for c in codes], dtype=float)


def agreed_flags(a, b):
    left, right = flags(a), flags(b)
    if left.shape != right.shape:
        raise ValueError("Expected one rating per card from each pass")
    return np.where(left == right, left, np.nan)


def samples(dates, codes):
    known = [i for i, c in enumerate(codes) if c != "?"]
    return np.asarray(dates)[known], flags(codes)[known]


def least_squares(x, y):
    coef, _, rank, _ = np.linalg.lstsq(x, y, rcond=None)
    if rank < x.shape[1]:
        return None, np.inf
    return coef, float(np.square(y - x @ coef).sum())


def estimate(dates, y, test_dates, linear=False, periods=PERIODS):
    """Choose wave and fit all coefficients using the supplied training rows only."""
    if not len(y):
        raise ValueError("An empty training set cannot define the reference share")
    cols = [0, 1, 2, 3] if linear else [0, 2, 3]
    x = prior.predictors(dates, periods)[:, :, cols]
    xt = prior.predictors(test_dates, periods)[:, :, cols]
    train_ref, test_ref = x[:, 0, :-2], xt[:, 0, :-2]
    ref, error = least_squares(train_ref, y)
    if ref is None:
        ref, error = least_squares(train_ref[:, :1], y)
        test_ref = test_ref[:, :1]
    base = test_ref @ ref
    gains = [None]*len(periods)
    chosen = None
    pred = base.copy()
    if error > EPS:
        best = np.inf
        for i, period in enumerate(periods):
            beta, residual = least_squares(x[:, i, :], y)
            if beta is None:
                continue
            gains[i] = 1 - residual/error
            if residual < best - EPS:
                chosen, best = period, residual
                pred = xt[:, i, :] @ beta
    peak = None if chosen is None else gains[periods.index(chosen)]
    return dict(period=chosen, improvement=peak, curve=gains), base, pred


def comparison(baseline, wave, n):
    return dict(base_loss=baseline/n, wave_loss=wave/n, gain=(baseline-wave)/n,
                relative=(baseline-wave)/baseline if baseline > EPS else None)


def forward_check(dates, y, split=1776):
    """Supplementary chronological split. Never refit on the later half."""
    test = dates >= split
    fit, base, wave = estimate(dates[~test], y[~test], dates[test])
    n = int(test.sum())
    b = float(np.square(y[test]-base).sum())
    w = float(np.square(y[test]-wave).sum())
    return dict(period=fit["period"], n=n, positive=int(y[test].sum()), **comparison(b, w, n))


def series(dates, y, linear=False, periods=PERIODS, full=False):
    """Positive change means a smaller pooled out-of-century squared error."""
    valid = np.isfinite(y)
    dates, y = np.asarray(dates)[valid], np.asarray(y)[valid]
    peak, _, _ = estimate(dates, y, dates[:0], linear, periods)
    block = (dates-START)//100
    total_base = total_wave = 0.
    folds = []
    for j in range(5):
        test = block == j
        n = int(test.sum())
        item = dict(start=START+100*j, n=n, positive=int(y[test].sum()))
        if n:
            model, base, pred = estimate(dates[~test], y[~test], dates[test], linear, periods)
            b = float(np.square(y[test] - base).sum())
            w = float(np.square(y[test] - pred).sum())
            item.update(period=model["period"], **comparison(b, w, n))
            total_base += b
            total_wave += w
        folds.append(item)
    support = min(int(y.sum()), int(len(y)-y.sum()))
    coverage = min(len(set(block[y == v])) for v in (0, 1))
    obs = dict(n=len(y), positive=int(y.sum()), minority=support, coverage=coverage,
               sparse=support < 10 or coverage < 3, period=peak["period"],
               improvement=peak["improvement"], **comparison(total_base, total_wave, len(y)))
    if full:
        obs.update(curve=peak["curve"], folds=folds)
    return obs


def holm(probabilities):
    """Keep constant series in the family, but leave their results unreported."""
    out = {k: None for k in probabilities}
    valid = sorted((v, k) for k, v in probabilities.items() if v is not None)
    previous = 0.
    for i, (p, k) in enumerate(valid):
        previous = max(previous, min(1., (len(out)-i)*p))
        out[k] = previous
    return out


def controls(rows, inputs, trials):
    simulator = load_module("aspect_controls", HERE / "controls.py")
    maps = {}
    for i, width in enumerate((10, 20)):
        orders = prior.block_orders(width, trials, prior.SEED + i)
        results = {}
        for d in FIELDS:
            years, y = inputs[d]
            draws = simulator.transfer(years, y, orders, PERIODS)
            if draws.shape != (trials, 4) or not np.all(np.isfinite(draws)):
                raise ValueError("Expected a finite gain in each simulated row")
            for j, a in enumerate(ASPECTS):
                key = d + "_" + a
                obs = rows[key]
                if obs["period"] is None:
                    results[key] = dict(hits=None, p=None)
                    continue
                hits = int(np.count_nonzero(draws[:, j] >= obs["gain"] - EPS))
                results[key] = dict(hits=hits, p=(1+hits)/(trials+1))
        adjusted = holm({key: value["p"] for key, value in results.items()})
        for key, v in results.items():
            v["holm"] = adjusted[key]
        maps[width] = results
    worst = {key: max(maps[10][key]["p"], maps[20][key]["p"])
             if v["period"] is not None else None for key, v in rows.items()}
    adjusted = holm(worst)
    for key, obs in rows.items():
        obs.update(control10=maps[10][key], control20=maps[20][key], robust_holm=adjusted[key],
                   passes=bool(adjusted[key] is not None and adjusted[key] <= .05
                               and obs["gain"] > 0 and not obs["sparse"]))


def report(trials=TRIALS):
    dates, modes = archive.read_data()
    strict = modes["strict"]
    inputs = {d: samples(dates[d], strict[d]) for d in FIELDS}
    exclusions = {"no_shared": archive.mask(strict, archive.SHARED),
                  "no_ranges": archive.mask(strict, archive.ART_RANGES)}
    rows = {}
    for d, (times, fields) in inputs.items():
        variants = dict(A=flags(modes["A"][d]), B=flags(modes["B"][d]),
                        agreed=agreed_flags(modes["A"][d], modes["B"][d]),
                        **{k: flags(v[d]) for k, v in exclusions.items()})
        for j, a in enumerate(ASPECTS):
            y = fields[:, j]
            row = series(times, y, full=True)
            row["forward"] = forward_check(times, y)
            row["trend"] = series(times, y, linear=True)
            row["variants"] = {k: series(dates[d], values[:, j]) for k, values in variants.items()}
            if d == "SC":
                quarter = (times-START) % 76 // 19
                row["fixed76"] = series(times, y, periods=(76,))
                row["quarters"] = [dict(n=int((quarter == q).sum()), positive=int(y[quarter == q].sum()))
                                   for q in range(4)]
            rows[d + "_" + a] = row
    if trials:
        controls(rows, inputs, trials)
    return dict(periods=list(PERIODS), trials=trials, rows=rows)


def write_curve(result, stream):
    writer = csv.writer(stream, lineterminator="\n")
    rows = result["rows"]
    writer.writerow(["period_years", *rows])
    for i, period in enumerate(result["periods"]):
        values = [v["curve"][i] for v in rows.values()]
        writer.writerow([period, *["" if x is None else f"{x:.9f}" for x in values]])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--curve", action="store_true", help="Write the in-sample gain grid as CSV")
    args = parser.parse_args()
    if args.curve:
        write_curve(report(0), sys.stdout)
    else:
        print(json.dumps(report(), allow_nan=False, indent=2))
