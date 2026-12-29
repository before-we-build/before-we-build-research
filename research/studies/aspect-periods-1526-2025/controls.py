"""Leave-one-century-out harmonic fits for within-century permutations."""
import numpy as np


def _fold_gain(train_x, train_y, test_x, test_y):
    """Use a centered two-predictor fit to select a period for each flag."""
    # X'X and X'Y have leading axes (trial, period). The first predictor
    # is the intercept. Centering both waves absorbs it into the means.
    n = train_x[:, :, 0, 0]
    c, s = train_x[:, :, 0, 1], train_x[:, :, 0, 2]
    cc = train_x[:, :, 1, 1] - c*c/n
    cs = train_x[:, :, 1, 2] - c*s/n
    ss = train_x[:, :, 2, 2] - s*s/n
    det = cc*ss - cs*cs
    valid = det > 1e-13*n*n
    divisor = np.where(valid, det, 1.)[..., None]
    mean = train_y[:, :1, 0, :] / n[:, :1, None]
    yc = train_y[:, :, 1, :] - c[..., None]*mean
    ys = train_y[:, :, 2, :] - s[..., None]*mean
    a = (ss[..., None]*yc - cs[..., None]*ys) / divisor
    b = (cc[..., None]*ys - cs[..., None]*yc) / divisor

    # The reduction in training SSE is a*yc + b*ys. Resolve roundoff
    # ties in favor of the first (shortest) period in the sorted grid.
    gain = np.where(valid[..., None], a*yc + b*ys, -np.inf)
    best = (gain >= gain.max(axis=1, keepdims=True) - 1e-12).argmax(axis=1)
    rows = np.arange(len(best))[:, None]
    flags = np.arange(best.shape[1])
    i = rows, best, flags
    a, b = a[i], b[i]
    offset = -(a*c[rows, best] + b*s[rows, best])/n[:, :1]
    delta = np.stack((offset, a, b), axis=-1)
    baseline = np.zeros_like(delta)
    baseline[..., 0] = mean[:, 0, :]

    # SSE(base) - SSE(base + delta). The held-out Y'Y terms cancel.
    g = test_x[rows, best]
    h = test_y[rows, best, :, flags]
    correction = (g @ (2*baseline + delta)[..., None])[..., 0]
    result = (delta * (2*h - correction)).sum(axis=-1)
    use = valid.any(axis=1)[:, None] & (mean[:, 0, :] > 0) & (mean[:, 0, :] < 1)
    return np.where(use, result, 0.)


def transfer(years, y, orders, periods):
    """Return pooled held-out SSE improvement per observation, by trial and flag.

    Each row of orders maps the 500 destination years beginning in 1526
    to source offsets within their respective centuries. Every observation
    in a given year moves together, including repeated binary flag vectors.
    """
    years, y, orders = map(np.asarray, (years, y, orders))
    periods = np.unique(periods)
    if (years.ndim != 1 or not len(years) or years.dtype.kind not in "iu"
            or np.any((years < 1526) | (years > 2025))):
        raise ValueError("Expected observation years from 1526 through 2025")
    if (y.ndim != 2 or y.shape[0] != len(years) or not y.shape[1]
            or not np.all((y == 0) | (y == 1))):
        raise ValueError("Expected one row of binary flags per observation")
    if (orders.ndim != 2 or orders.shape[1] != 500 or orders.dtype.kind not in "iu"
            or not np.all(np.sort(orders.reshape(-1, 5, 100)) == np.arange(500).reshape(5, 100))):
        raise ValueError("Orders must permute years within each century")
    if not len(periods) or not np.all(np.isfinite(periods) & (periods > 0)):
        raise ValueError("Expected positive periods")

    # Each binary column gets its own response total. The number of cards
    # supplies the X'X weights even when several flags are true on one card.
    counts = np.zeros((500, y.shape[1] + 1))
    np.add.at(counts[:, 0], years - 1526, 1)
    np.add.at(counts[:, 1:], years - 1526, y)
    phase = 2*np.pi*np.arange(500)[:, None] / periods
    x = np.stack((np.ones_like(phase), np.cos(phase), np.sin(phase)), axis=-1)
    products = (x[..., :, None] * x[..., None, :]).reshape(500, -1)
    result = np.zeros((len(orders), y.shape[1]))
    for start in range(0, len(orders), 64):
        group = counts[orders[start:start+64]]
        size = len(group)
        grams, rhs = [], []
        for j in range(0, 500, 100):
            century = slice(j, j+100)
            block = group[:, century]
            gram = block[:, :, 0] @ products[century]
            grams.append(gram.reshape(size, len(periods), 3, 3))
            flags = block[:, :, 1:].transpose(0, 2, 1).reshape(-1, 100)
            cross = flags @ x[century].reshape(100, -1)
            rhs.append(cross.reshape(size, y.shape[1], len(periods), 3).transpose(0, 2, 3, 1))
        total_x, total_y = sum(grams), sum(rhs)
        for test_x, test_y in zip(grams, rhs):
            n = test_x[0, 0, 0, 0]
            if n == 0:
                continue
            if n == len(y):
                raise ValueError("Cannot train without observations in another century")
            result[start:start+size] += _fold_gain(total_x-test_x, total_y-test_y, test_x, test_y)
    return result / len(y)
