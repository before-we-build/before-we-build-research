"""Search positive decade lags in observed and rearranged aspect profiles."""
import numpy as np


# Flatten field-major (PH, RE, AR, SC, TE) × aspect (P, N, F, E) series.
_FIELD, _ASPECT = np.divmod(np.arange(20), 4)
_PAIRS = ((_FIELD[:, None] != _FIELD) & (_ASPECT[:, None] != _ASPECT))
_SC_P, _PH_F, _RE_F = 12, 2, 6


def maxima(changes):
    """Return each trial's maximum sqrt(n) * phi for four search families.

    Columns cover all 240 directions, both focal directions, SC_P to PH_F
    and SC_P to RE_F. A family with no eligible lag gets NaN.
    """
    changes = np.asarray(changes, dtype=float)
    if changes.ndim != 4 or changes.shape[1:] != (5, 4, 49):
        raise ValueError("Expected changes of shape (trials, 5, 4, 49)")
    series = changes.reshape(len(changes), 20, 49)
    flags = np.concatenate((np.isfinite(series), series > 0), axis=1).astype(float)
    best = np.full((len(changes), 20, 20), np.nan)
    for lag in range(1, 11):
        # One product counts complete pairs, both rise margins restricted
        # to those pairs, and joint rises. Earlier rows lead later columns.
        counts = flags[:, :, :-lag] @ flags[:, :, lag:].swapaxes(1, 2)
        n, x = counts[:, :20, :20], counts[:, 20:, :20]
        y, xy = counts[:, :20, 20:], counts[:, 20:, 20:]
        eligible = (_PAIRS & (n >= 10) & (x >= 3) & (n - x >= 3)
                    & (y >= 3) & (n - y >= 3))
        scores = np.full_like(n, np.nan)
        np.divide(np.sqrt(n) * (n*xy - x*y), np.sqrt(x*(n-x)*y*(n-y)),
                  out=scores, where=eligible)
        np.fmax(best, scores, out=best)

    ph, re = best[:, _SC_P, _PH_F], best[:, _SC_P, _RE_F]
    return np.column_stack((np.fmax.reduce(best, axis=(1, 2)), np.fmax(ph, re), ph, re))


def simulate(profiles, trials=1999, seed=15262025):
    """Reapply the full lag search after field rotations and calendar shuffles."""
    profiles = np.asarray(profiles, dtype=float)
    if profiles.shape != (5, 4, 50):
        raise ValueError("Expected profiles of shape (5, 4, 50)")
    changes = np.diff(profiles, axis=-1)
    offsets = np.random.default_rng(seed).integers(49, size=(trials, 5))
    rng = np.random.default_rng(seed + 1)
    rotation, blocks = np.empty((trials, 4)), np.empty((trials, 4))
    for start in range(0, trials, 64):
        batch = slice(start, start + 64)
        # Rotate existing changes, gaps included. All aspects in one field
        # have the same left shift. The subsequent lag search never wraps.
        slots = (offsets[batch, :, None, None] + np.arange(49)) % 49
        rotation[batch] = maxima(np.take_along_axis(changes[None], slots, axis=-1))

        # Shuffle five intact two-decade blocks per century. Every field
        # receives the same calendar, including newly adjacent boundaries.
        size = len(slots)
        pairs = rng.permuted(np.broadcast_to(np.arange(5), (size, 5, 5)), axis=2)
        starts = 10*np.arange(5)[:, None] + 2*pairs
        order = (starts[..., None] + np.arange(2)).reshape(size, 1, 1, 50)
        shuffled = np.take_along_axis(profiles[None], order, axis=-1)
        blocks[batch] = maxima(np.diff(shuffled, axis=-1))
    return {"rotation": rotation, "blocks": blocks}
