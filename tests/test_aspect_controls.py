import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "research/studies/aspect-periods-1526-2025/controls.py"
if importlib.util.find_spec("numpy"):
    import numpy as np
    SPEC = importlib.util.spec_from_file_location("aspect_controls", SCRIPT)
    controls = importlib.util.module_from_spec(SPEC)
    SPEC.loader.exec_module(controls)
else:
    np = None


def direct(years, y, order, periods):
    """Move individual observations, then refit each wave with an intercept."""
    t = np.argsort(order)[years - 1526]
    improvements = np.zeros(y.shape[1])
    for century in range(5):
        test = t // 100 == century
        if not test.any():
            continue
        for j, response in enumerate(y.T):
            train = response[~test]
            if train.min() == train.max():
                continue
            baseline = train.mean()
            fit, error = baseline, np.inf
            for p in sorted(periods):
                phase = 2*np.pi*(t % p)/p
                x = np.column_stack((np.ones(len(t)), np.sin(phase), np.cos(phase)))
                beta, _, rank, _ = np.linalg.lstsq(x[~test], train, rcond=None)
                if rank < 3:
                    continue
                sse = np.square(train - x[~test] @ beta).sum()
                if sse < error - 1e-12:
                    fit, error = x[test] @ beta, sse
            improvements[j] += (np.square(response[test] - baseline).sum()
                                - np.square(response[test] - fit).sum())
    return improvements / len(y)


@unittest.skipUnless(np is not None, "NumPy is needed for the harmonic research analysis")
class AspectControlTests(unittest.TestCase):
    def test_permuted_pairs_agree_with_direct_refits(self):
        rng = np.random.default_rng(51025)
        years = np.r_[1526, 1526, 1625, 1626, 2025, rng.integers(1526, 2026, size=107)]
        y = (rng.random((len(years), 4)).argsort(axis=1) < 2).astype(int)
        periods = (40, 53, 74, 88, 105, 160)
        orders = [np.arange(500)]
        for width in (10, 20):
            blocks = np.arange(500).reshape(5, -1, width)
            for _ in range(3):
                orders.append(np.concatenate([rng.permutation(c) for c in blocks]).ravel())
        expected = [direct(years, y, order, periods) for order in orders]
        # Repeat the identity to cross a batch boundary with a partial batch.
        actual = controls.transfer(years, y, orders + [orders[0]]*60, periods)
        np.testing.assert_allclose(actual, expected + [expected[0]]*60, rtol=0., atol=2e-12)

    def test_constant_flags_and_empty_century(self):
        years = np.r_[np.arange(1526, 1826, 13), 1937, 1956]
        y = np.column_stack((np.ones(len(years)), np.zeros(len(years)), years < 1900, years >= 1900))
        order = np.arange(500)
        periods = (40, 58, 67, 93)
        actual = controls.transfer(years, y, [order], periods)[0]
        np.testing.assert_array_equal(actual[:2], [0., 0.])
        np.testing.assert_allclose(actual, direct(years, y, order, periods), atol=2e-12)

    def test_singular_candidates_and_baseline_fallback(self):
        years = 1526 + 100*np.arange(5)
        y = np.array([[1], [0], [0], [1], [0]])
        order = np.arange(500)
        actual = controls.transfer(years, y, [order], (50, 100))
        np.testing.assert_array_equal(actual, [[0.]])
        periods = (50, 100, 119)
        actual = controls.transfer(years, y, [order], periods)[0]
        np.testing.assert_allclose(actual, direct(years, y, order, periods), atol=2e-12)

    def test_shorter_period_wins_even_on_unsorted_grid(self):
        # With three training points either full-rank candidate interpolates.
        years = 1526 + np.array([0, 127, 251, 489])
        y = np.array([[1], [0], [0], [1]])
        order = np.arange(500)
        expected = direct(years, y, order, (76,))
        self.assertFalse(np.allclose(expected, direct(years, y, order, (113,))))
        actual = controls.transfer(years, y, [order], (113, 76))[0]
        np.testing.assert_allclose(actual, expected, atol=2e-12)

    def test_reject_invalid_permutations(self):
        years = np.array([1526, 1635, 1732, 1926])
        y = np.array([[1], [0], [0], [1]])
        for order in (np.roll(np.arange(500), 100), np.zeros(500, dtype=int)):
            with self.assertRaises(ValueError):
                controls.transfer(years, y, [order], (80,))


if __name__ == "__main__":
    unittest.main()
