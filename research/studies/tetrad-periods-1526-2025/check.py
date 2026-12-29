"""Period searches on archived card ratings. Run with Python 3.11+ and NumPy."""
import importlib.util
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
START = 1526
PERIODS = tuple(range(40, 161))
FIELDS = ("PH", "RE", "AR", "SC", "TE")
CORE = FIELDS[:-1]
TRIALS = 1999
SEED = 15262025


def relative_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


archive = relative_module("decades", HERE.parent / "tetrad-decades-1526-2025/check.py")
calendar = relative_module("ordered_calendar", HERE / "calendar_order.py")


def observations(years, labels):
    """One row per classified example. Preserve multiple observations in a year."""
    pairs = [(year, int(c)-1) for year, c in zip(years, labels, strict=True) if c != "?"]
    dates, classes = np.array(pairs, dtype=int).T
    return dates, np.eye(6)[classes]


def predictors(years, periods):
    time = np.asarray(years) - START
    angle = (time[:, None] * (2 * np.pi)) / np.array(periods)
    result = np.empty((*angle.shape, 4))
    result[:, :, 0] = 1.
    result[:, :, 1] = (time[:, None] - 249.5) / 250
    result[:, :, 2] = np.sin(angle)
    result[:, :, 3] = np.cos(angle)
    return result


def fit(x, y):
    coef, _, rank, _ = np.linalg.lstsq(x, y, rcond=None)
    if rank < x.shape[1]:
        raise ValueError("Cannot fit a rank deficient model")
    return coef, np.square(y - x @ coef).sum()


def scan(years, y, periods=PERIODS, *, linear=True):
    designs = predictors(years, periods)
    if not linear:
        designs = designs[:, :, [0, 2, 3]]
    _, ref = fit(designs[:, 0, :-2], y)
    if ref <= 1e-12:
        raise ValueError("No variation beyond the trend")
    return np.array([1 - fit(x, y)[1]/ref for x in designs.transpose(1, 0, 2)])


def winner(scores, periods=PERIODS):
    i = int(np.argmax(scores))
    return dict(period=periods[i], gain=float(scores[i]))


def shared(scans, domains):
    return winner(np.mean([scans[d] for d in domains], axis=0))


def evaluate(train, test, choices):
    """Fit scores on the training years only. No clipping or renormalization."""
    times, obs = train
    future, target = test
    result = {}
    for model, period in choices.items():
        cols = {"constant": [0], "trend": [0, 1], "flat_wave": [0, 2, 3]}.get(model, [0, 1, 2, 3])
        x = predictors(times, [period or 1])[:, 0, :][:, cols]
        beta, _ = fit(x, obs)
        pred = predictors(future, [period or 1])[:, 0, :][:, cols] @ beta
        result[model] = float(np.square(target - pred).sum() / len(target))
    return result


def fold(data, block):
    train, test = {}, {}
    for d, (years, y) in data.items():
        hold = (years - START) // 100 == block
        train[d] = years[~hold], y[~hold]
        test[d] = years[hold], y[hold]
    scans = {d: scan(*train[d]) for d in FIELDS}
    common4 = shared(scans, CORE)["period"]
    common5 = shared(scans, FIELDS)["period"]
    rows = {}
    for d in FIELDS:
        local = winner(scans[d])["period"]
        flat = winner(scan(*train[d], linear=False))["period"]
        choices = dict(constant=None, trend=None, local=local, shared5=common5, flat_wave=flat)
        if d in CORE:
            choices["shared4"] = common4
        n = len(test[d][0])
        rows[d] = dict(n=n, period=local, flat_period=flat,
                       loss=evaluate(train[d], test[d], choices) if n else {})
    return dict(start=START + block * 100, shared4=common4, shared5=common5, fields=rows)


def validation(data):
    folds = [fold(data, block) for block in range(5)]
    losses = {}
    for d in FIELDS:
        rows = [f["fields"][d] for f in folds if f["fields"][d]["n"]]
        n = sum(r["n"] for r in rows)
        losses[d] = {m: sum(r["n"]*r["loss"][m] for r in rows)/n for m in rows[0]["loss"]}
    for label, fields in (("core", CORE), ("all", FIELDS)):
        losses[label] = {m: sum(losses[d][m] for d in fields)/len(fields)
                         for m in losses[fields[-1]]}
    return dict(folds=folds, loss=losses)


def contributions(years, y, period):
    """Post hoc shares of the in-sample reduction in squared error by category."""
    x = predictors(years, [period])[:, 0, :]
    base = x[:, :2]
    residual = y - base @ fit(base, y)[0]
    full = y - x @ fit(x, y)[0]
    drop = (residual**2 - full**2).sum(axis=0)
    return (drop/drop.sum()).tolist() if drop.sum() > 1e-12 else None


def science_example(years, y):
    """Illustrate the data-selected 76-year wave. Not a confirmatory test."""
    phase = ((years - START) % 76) // 19
    quarters = [y[phase == i].sum(axis=0).astype(int).tolist() for i in range(4)]
    windows = []
    for start in range(START+57, START+500-18, 76):
        subset = y[(years >= start) & (years < start+19)]
        windows.append(dict(start=start, n=len(subset), third=int(subset[:, 2].sum())))
    return dict(quarters=quarters, last_quarters=windows)


def decade_checks(codes):
    indices, profiles = [], []
    for i in range(50):
        row = archive.decade(codes[5*i:5*i+5], threshold=2)
        if row.profile is not None:
            indices.append(i)
            profiles.append(np.array(row.profile) / archive.UNIT)
    dates = START + np.asarray(indices)*10 + 4.5
    y = np.array(profiles)
    x = predictors(dates, [40])[:, 0, :2]
    beta, _ = fit(x, y)
    residual = np.zeros((50, 6))
    residual[indices] = y - x @ beta
    valid = np.zeros(50, dtype=bool)
    valid[indices] = True
    lags = {}
    for k in range(4, 17):
        keep = valid[:-k] & valid[k:]
        a, b = residual[:-k][keep], residual[k:][keep]
        scale = np.linalg.norm(a) * np.linalg.norm(b)
        score = float((a*b).sum()/scale) if len(a) >= 10 and scale > 1e-12 else None
        lags[k*10] = dict(n=len(a), similarity=score)
    best = winner(scan(dates, y)) if len(y) >= 20 and np.linalg.norm(residual) > 1e-12 else None
    return dict(n=len(y), peak=best, lags=lags)


def block_orders(width, trials, seed):
    """Indices of source years in each rearranged series, common to all fields."""
    if width not in (10, 20):
        raise ValueError("Use decades or 20-year blocks")
    blocks = np.arange(500).reshape(5, 100 // width, width)
    rng = np.random.default_rng(seed)
    order = rng.random((trials, 5, 100 // width)).argsort(axis=2)
    return blocks[np.arange(5)[None, :, None], order].reshape(trials, 500)


def permutation_scores(years, y, orders, periods=PERIODS):
    """Exact least squares from counts by year for batches of one-hot rows.

    Moving a block moves all dates and all repeated observations in those years.
    X'X uses count weights. X'Y uses the class counts. For indicator outcomes
    sum(Y**2) equals the number of observations, including repeated dates.
    """
    counts = np.zeros((500, 6))
    np.add.at(counts, years - START, y)
    if not np.all((y == 0) | (y == 1)) or not np.all(y.sum(axis=1) == 1):
        raise ValueError("Permutations require one-hot rows")
    x = predictors(np.arange(START, START + 500), periods)
    outer = (x[..., :, None] * x[..., None, :]).reshape(500, -1)
    result = []
    for start in range(0, len(orders), 96):
        group = counts[orders[start:start+96]]
        n = len(group)
        xtx = (group.sum(axis=2) @ outer).reshape(n, len(periods), 4, 4)
        xty = (group.transpose(0, 2, 1).reshape(n*6, 500) @ x.reshape(500, -1))
        xty = xty.reshape(n, 6, len(periods), 4).transpose(0, 2, 3, 1)
        full = np.linalg.solve(xtx, xty)
        ref = np.linalg.solve(xtx[:, 0, :2, :2], xty[:, 0, :2])
        error = len(y) - (full*xty).sum(axis=(2, 3))
        base = len(y) - (ref*xty[:, 0, :2]).sum(axis=(1, 2))
        result.append(1 - error/base[:, None])
    return np.concatenate(result)


def flat_transfer(years, y, orders, periods=PERIODS):
    """Refit no-trend frequencies on four centuries; pool the five test losses.

    Blocks never cross century boundaries, so the intercept-only predictions
    and their held-out errors are invariant. This statistic uses the per-card
    reduction relative to those errors, not the in-sample scan statistic.
    """
    counts = np.zeros((500, 6))
    np.add.at(counts, years - START, y)
    x = predictors(np.arange(START, START + 500), periods)[:, :, [0, 2, 3]]
    outer = x[..., :, None] * x[..., None, :]
    gains = []
    for start in range(0, len(orders), 64):
        group = counts[orders[start:start+64]]
        size = len(group)
        grams, rhs = [], []
        for i in range(5):
            century = slice(100*i, 100*i+100)
            block = group[:, century]
            grams.append((block.sum(axis=2) @ outer[century].reshape(100, -1))
                         .reshape(size, len(periods), 3, 3))
            cross = block.transpose(0, 2, 1).reshape(size*6, 100) @ x[century].reshape(100, -1)
            rhs.append(cross.reshape(size, 6, len(periods), 3).transpose(0, 2, 3, 1))
        total_x, total_y = sum(grams), sum(rhs)
        advantage = np.zeros(size)
        rows = np.arange(size)
        for hold_x, hold_y in zip(grams, rhs):
            train_x, train_y = total_x-hold_x, total_y-hold_y
            coefs = np.linalg.solve(train_x, train_y)
            best = (coefs*train_y).sum(axis=(2, 3)).argmax(axis=1)
            g, h = hold_x[rows, best], hold_y[rows, best]
            b = coefs[rows, best]
            baseline = np.zeros_like(b)
            baseline[:, 0, :] = train_y[:, 0, 0, :] / train_x[:, 0, 0, 0, None]
            # The held-out sum of squared indicator values cancels.
            advantage += ((2*h - g @ (b + baseline)) * (b - baseline)).sum(axis=(1, 2))
        gains.append(advantage/len(y))
    return np.concatenate(gains)


def control(data, scans, width, trials, seed, losses):
    orders = block_orders(width, trials, seed)
    results = {}
    for d, (years, y) in data.items():
        maxima = permutation_scores(years, y, orders).max(axis=1)
        hits = int(np.count_nonzero(maxima >= max(scans[d]) - 1e-12))
        fraction = (1+hits)/(1+trials)
        results[d] = dict(at_least=hits, adjusted_fraction=fraction,
                          bonferroni=min(1., len(data)*fraction), median=float(np.median(maxima)))
        gain = losses[d]["constant"] - losses[d]["flat_wave"]
        draws = flat_transfer(years, y, orders)
        ge = int(np.count_nonzero(draws >= gain - 1e-12))
        results[d]["flat_validation"] = dict(gain=gain, at_least=ge, fraction=(ge+1)/(trials+1))
    return dict(width=width, seed=seed, trials=trials, fields=results)


def report(trials=TRIALS):
    dates, modes = archive.read_data()
    codes = modes["strict"]
    data = {d: observations(dates[d], codes[d]) for d in FIELDS}
    scans = {d: scan(*data[d]) for d in FIELDS}
    core = shared(scans, CORE)
    all_fields = shared(scans, FIELDS)
    variants = dict(A=modes["A"], B=modes["B"], no_shared=archive.mask(codes, archive.SHARED),
                    no_ranges=archive.mask(codes, archive.ART_RANGES))
    rows = {}
    wide = tuple(range(30, 251))
    for d in FIELDS:
        years, y = data[d]
        checks = {k: winner(scan(*observations(dates[d], v[d]))) for k, v in variants.items()}
        peak = winner(scans[d])
        rows[d] = dict(n=len(years), counts=y.sum(axis=0).astype(int).tolist(),
                       best=peak, gains=scans[d].tolist(), flat=winner(scan(years, y, linear=False)),
                       contributions=contributions(years, y, peak["period"]),
                       wider=winner(scan(years, y, wide), wide), sensitivity=checks,
                       decades=decade_checks(codes[d]), calendar=calendar.analyze(dates[d], codes[d]))
    checks = validation(data)
    return dict(fields=rows, periods=list(PERIODS), shared4=core, shared5=all_fields,
                science_example=science_example(*data["SC"]),
                validation=checks, controls=[
                    control(data, scans, width, trials, SEED+i, checks["loss"])
                    for i, width in enumerate((10, 20))
                ])


if __name__ == "__main__":
    print(json.dumps(report(), allow_nan=False, indent=2))
