"""Descriptive paired comparison of two lag-one directional contrasts."""

import numpy as np


def _contrasts(samples):
    """Compute both definitions on the same complete rows within each draw."""
    complete = np.isfinite(samples).all(axis=-1)
    n = complete.sum(axis=1, dtype=float)
    a, b, y, a_next, b_next, y_next = np.moveaxis(
        (samples > 0) & complete[..., None], -1, 0
    )

    def phi(left, right):
        nl, nr = left.sum(axis=1), right.sum(axis=1)
        both = (left & right).sum(axis=1)
        denominator = np.sqrt(nl * (n - nl) * nr * (n - nr))
        return np.divide(
            n * both - nl * nr,
            denominator,
            out=np.full(n.shape, np.nan),
            where=denominator > 0,
        )

    return n, phi(a, y_next) - phi(y, a_next), phi(b, y_next) - phi(y, b_next)


def assess(narrow, broad, y, trials=9999, seed=15262025, block=5):
    """Compare D(narrow) - D(broad) using aligned successive changes.

    D(X) = phi(X now, Y next) - phi(Y now, X next) on positive-change flags.
    Each missing change excludes its adjacent windows from both definitions.
    Percentiles use only draws with both contrasts defined.
    """
    series = np.asarray((narrow, broad, y), dtype=float)
    if series.ndim != 2 or series.shape[1] < 3:
        raise ValueError("expected three equal-length series of at least three changes")
    for name, value in (("trials", trials), ("block", block)):
        if isinstance(value, bool) or not isinstance(value, (int, np.integer)) or value < 1:
            raise ValueError(f"{name} must be a positive integer")

    # Align before resampling. The last change never predicts the first.
    rows = np.column_stack((series.T[:-1], series.T[1:]))
    n, a, b = _contrasts(rows[None, ...])
    result = {
        "n": int(n[0]),
        "narrow": float(a[0]) if np.isfinite(a[0]) else None,
        "broad": float(b[0]) if np.isfinite(b[0]) else None,
        "delta": None,
        "defined": 0,
        "lo": None,
        "hi": None,
    }
    if result["narrow"] is None or result["broad"] is None:
        # Resampling cannot restore variation in a constant margin.
        return result
    result["delta"] = result["narrow"] - result["broad"]

    # Circular blocks draw the same calendar rows, including gaps, for both D's.
    size = len(rows)
    width = min(size, int(block))
    count = (size + width - 1) // width
    starts = np.random.default_rng(seed).integers(size, size=(int(trials), count))
    indices = (starts[..., None] + np.arange(width)) % size
    _, a, b = _contrasts(rows[indices.reshape(int(trials), -1)[:, :size]])
    draws = (a - b)[np.isfinite(a) & np.isfinite(b)]
    if len(draws):
        lo, hi = np.percentile(draws, [2.5, 97.5])
        result.update(defined=len(draws), lo=float(lo), hi=float(hi))
    return result
