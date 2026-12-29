import importlib.util
import itertools
import math
from pathlib import Path
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "research/studies/aspect-lags-1526-2025/controls.py"
if importlib.util.find_spec("numpy"):
    import numpy as np
    SPEC = importlib.util.spec_from_file_location("aspect_lag_controls", SCRIPT)
    controls = importlib.util.module_from_spec(SPEC)
    SPEC.loader.exec_module(controls)
else:
    np = None


def direct(changes):
    """Compare each ordered pair separately using ordinary Pearson correlation."""
    families = [[], [], [], []]
    for f, g in itertools.permutations(range(5), 2):
        for a, b in itertools.permutations(range(4), 2):
            for k in range(1, 11):
                x, y = changes[f, a, :-k], changes[g, b, k:]
                keep = np.isfinite(x) & np.isfinite(y)
                n = keep.sum()
                if n < 10:
                    continue
                x, y = x[keep] > 0, y[keep] > 0
                if min(x.sum(), (~x).sum(), y.sum(), (~y).sum()) < 3:
                    continue
                score = math.sqrt(n) * np.corrcoef(x, y)[0, 1]
                families[0].append(score)
                if (f, a, b) == (3, 0, 2) and g in (0, 1):
                    families[1].append(score)
                    families[2 + g].append(score)
    return [max(scores, default=np.nan) for scores in families]


@unittest.skipUnless(np is not None, "NumPy is needed for the aspect lag controls")
class AspectLagControlTests(unittest.TestCase):
    def test_tenth_lag_and_eligibility_boundaries(self):
        # Only lag ten supplies ten complete observations. Flat values count
        # as nonrises, and the second target always has the opposite flag.
        changes = np.full((4, 5, 4, 49), np.nan)
        source = np.array([0, 1, -1, 0, 1, -1, 0, 1, 0, -1])
        changes[:, 3, 0, 10:20] = source
        changes[:, 0, 2, 20:30] = source
        changes[:, 1, 2, 20:30] = source <= 0
        changes[1, 3, 0, 10] = np.nan  # Only nine pairs
        changes[2, 3, 0, 11] = 0       # Two source rises
        changes[3, 1, 2, 21] = 1       # Two target nonrises
        s = math.sqrt(10)
        np.testing.assert_allclose(controls.maxima(changes), [
            [s, s, s, -s], [np.nan]*4, [np.nan]*4, [s, s, s, np.nan],
        ])

    def test_exclusions_and_no_wrap(self):
        changes = np.full((4, 5, 4, 49), np.nan)
        pattern = [1, 0]*5
        changes[:3, 3, 0, :10] = pattern
        changes[0, 3, 2, 1:11] = pattern  # Same field
        changes[1, 0, 0, 1:11] = pattern  # Same aspect
        changes[2, 0, 2, :10] = pattern   # Only lag zero
        changes[3, 3, 0, -10:] = pattern
        changes[3, 0, 2, :10] = pattern   # Would require wrapping
        self.assertTrue(np.isnan(controls.maxima(changes)).all())

    def test_sparse_changes_match_direct_search(self):
        rng = np.random.default_rng(681)
        changes = rng.choice([-1., 0., 1., 2., np.nan, np.nan], size=(3, 5, 4, 49))
        changes[0, 1, 2] = np.nan
        expected = [direct(row) for row in changes]
        np.testing.assert_allclose(controls.maxima(changes), expected, atol=1e-12)

    def test_seeded_calendars_across_batch_boundary(self):
        seed, trials = 3051, 65
        rng = np.random.default_rng(537)
        profiles = rng.integers(0, 4, (5, 4, 50)).astype(float) / 3
        profiles[rng.random(profiles.shape) < .18] = np.nan
        profiles[2, :, 8:12] = np.nan
        result = controls.simulate(profiles, trials, seed)
        offsets = np.random.default_rng(seed).integers(49, size=(trials, 5))
        rng = np.random.default_rng(seed + 1)
        centuries = np.arange(50).reshape(5, 5, 2)
        changes = np.diff(profiles)
        for i in range(trials):
            order = np.concatenate([rng.permutation(c) for c in centuries]).ravel()
            if i in (0, trials - 1):
                shifted = np.array([np.roll(field, -d, axis=-1)
                                    for field, d in zip(changes, offsets[i])])
                shuffled = np.diff(profiles[:, :, order])
                np.testing.assert_allclose(result["rotation"][i], direct(shifted), atol=1e-12)
                np.testing.assert_allclose(result["blocks"][i], direct(shuffled), atol=1e-12)


if __name__ == "__main__":
    unittest.main()
