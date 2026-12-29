"""Descriptive controls for a directional difference of two binary correlations."""

import numpy as np


def _pairs(x, y, k):
    """Keep one row per calendar position, including gaps, with no endpoint wrap."""
    return np.column_stack((x[:-k], y[:-k], x[k:], y[k:]))


def _contrasts(samples):
    """Compute both directions on the same complete rows of each sample."""
    complete = np.isfinite(samples).all(axis=-1)
    n = complete.sum(axis=1, dtype=float)
    xt, yt, xlate, ylate = np.moveaxis((samples > 0) & complete[..., None], -1, 0)

    def phi(a, b):
        # Pearson correlation of the two flags, using their 2x2 table margins.
        na, nb = a.sum(axis=1), b.sum(axis=1)
        both = (a & b).sum(axis=1)
        denominator = np.sqrt(na * (n - na) * nb * (n - nb))
        return np.divide(
            n * both - na * nb,
            denominator,
            out=np.full(n.shape, np.nan),
            where=(n >= 2) & (denominator > 0),
        )

    return phi(xt, ylate) - phi(yt, xlate)


def _bootstrap(rows, trials, seed, block):
    """Resample pre-aligned rows so no new lag comparisons cross block joins."""
    size = len(rows)
    width = min(size, block)
    count = (size + width - 1) // width
    starts = np.random.default_rng(seed).integers(size, size=(trials, count))
    indices = (starts[..., None] + np.arange(width)) % size
    values = _contrasts(rows[indices.reshape(trials, -1)[:, :size]])
    return values[np.isfinite(values)]


def assess(x, y, k=1, trials=9999, seed=15262025, block=5):
    """Assess phi(X now, Y later) minus phi(Y now, X later) on positive changes.

    Inputs are aligned changes with nonfinite entries marking missing periods.
    The rotation fraction includes the observed alignment once. It describes
    sensitivity to timing and is not a calibrated significance probability.
    """
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    if x.ndim != 1 or x.shape != y.shape:
        raise ValueError("x and y must be one-dimensional series of equal length")
    for name, value in (("k", k), ("trials", trials), ("block", block)):
        if isinstance(value, bool) or not isinstance(value, (int, np.integer)) or value < 1:
            raise ValueError(f"{name} must be a positive integer")
    k, trials, block = int(k), int(trials), int(block)

    bootstrap = {"defined": 0, "lo": None, "hi": None}
    rotations = {"defined": 0, "hits": 0, "fraction": None}
    result = {"observed": None, "bootstrap": bootstrap, "rotations": rotations}
    if len(x) < k + 2:
        return result

    rows = _pairs(x, y, k)
    observed = _contrasts(rows[None, ...])[0]
    shifted = np.stack([_pairs(x, np.roll(y, s), k) for s in range(1, len(y))])
    values = _contrasts(shifted)
    defined = values[np.isfinite(values)]
    rotations["defined"] = len(defined)
    if not np.isfinite(observed):
        # Repeating existing rows cannot restore a missing margin.
        return result

    result["observed"] = float(observed)
    if len(defined):
        hits = int(np.count_nonzero(np.abs(defined) >= abs(observed) - 1e-12))
        rotations.update(hits=hits, fraction=(hits + 1) / (len(defined) + 1))
    draws = _bootstrap(rows, trials, seed, block)
    if len(draws):
        lo, hi = np.percentile(draws, [2.5, 97.5])
        bootstrap.update(defined=len(draws), lo=float(lo), hi=float(hi))
    return result
