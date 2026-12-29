import importlib.util
import json
import math
from pathlib import Path
import statistics
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "research/studies/historical-past-1526-2025/paired.py"
if importlib.util.find_spec("numpy"):
    import numpy as np

    SPEC = importlib.util.spec_from_file_location("historical_past_paired", SCRIPT)
    paired = importlib.util.module_from_spec(SPEC)
    SPEC.loader.exec_module(paired)
else:
    np = None


def direct(rows):
    complete = [
        tuple(int(v > 0) for v in row)
        for row in rows if all(v is not None and math.isfinite(v) for v in row)
    ]
    if len(complete) < 2 or any(min(c) == max(c) for c in zip(*complete)):
        return None
    a, b, y, a_next, b_next, y_next = zip(*complete)
    narrow = statistics.correlation(a, y_next) - statistics.correlation(y, a_next)
    broad = statistics.correlation(b, y_next) - statistics.correlation(y, b_next)
    return narrow - broad


@unittest.skipIf(np is None, "NumPy is optional")
class PairedContrastTests(unittest.TestCase):
    def test_opposite_directions_without_endpoint_wrap(self):
        result = paired.assess([-1, 0, 2, 1, 0], [1, 2, 0, -1, 1], [1, -1, 0, 3, 1])
        self.assertEqual(result, {
            "n": 4, "narrow": 2.0, "broad": -2.0, "delta": 4.0,
            "defined": 9999, "lo": 4.0, "hi": 4.0,
        })
        json.dumps(result, allow_nan=False)

    def test_gap_in_any_series_drops_both_adjacent_windows_for_everyone(self):
        for i, gap in enumerate((None, np.nan, np.inf)):
            with self.subTest(series=i):
                series = [[0, 0, 1, 0, 1, 1, 0], [1, 1, 0, 0, 0, 0, 1], [1, 0, 0, 0, 0, 1, 1]]
                series[i][3] = gap
                result = paired.assess(*series, trials=16)
                self.assertEqual(result["n"], 4)
                self.assertEqual(result["delta"], 4.0)

    def test_constant_margin_retains_only_the_defined_contrast(self):
        result = paired.assess([0, 0, 1, 1, 0], [1] * 5, [1, 0, 0, 1, 1])
        self.assertEqual(result, {
            "n": 4, "narrow": 2.0, "broad": None, "delta": None,
            "defined": 0, "lo": None, "hi": None,
        })
        json.dumps(result, allow_nan=False)
        result = paired.assess([0, None, 1], [1, 0, 1], [0, 1, 0])
        self.assertEqual(result["n"], 0)
        self.assertIsNone(result["narrow"])
        self.assertIsNone(result["broad"])

    def test_swapping_definitions_reverses_estimate_and_interval(self):
        a = [1, 1, 0, 0, 1, 0, 1, 0, 0]
        b = [1, 0, 0, 1, 0, 1, 1, 0, 1]
        y = [0, 1, 1, 0, 0, 1, 0, 1, 1]
        forward = paired.assess(a, b, y, trials=127, seed=42, block=2)
        reverse = paired.assess(b, a, y, trials=127, seed=42, block=2)
        self.assertEqual(forward["defined"], reverse["defined"])
        self.assertEqual(forward["delta"], -reverse["delta"])
        self.assertAlmostEqual(forward["lo"], -reverse["hi"])
        self.assertAlmostEqual(forward["hi"], -reverse["lo"])

    def test_seeded_blocks_keep_gaps_and_match_direct_pearson_differences(self):
        a = [0, 1, 0, 0, 1, 0, 1, 0, 0, 1, None, 1, 0, 0, 0, 1, 0]
        b = [1, 1, 0, 0, 1, 0, 0, 1, 1, 1, 0, 0, np.nan, 1, 0, 1, 0]
        y = [0, 0, 1, 0, 0, None, 0, 1, 0, 0, 1, 0, 1, 0, 0, 0, 1]
        rows = list(zip(a, b, y, a[1:], b[1:], y[1:]))
        rng = np.random.default_rng(15262025)
        expected = []
        for _ in range(73):
            draw = []
            while len(draw) < len(rows):
                start = int(rng.integers(len(rows)))
                draw.extend(rows[(start + i) % len(rows)] for i in range(3))
            delta = direct(draw[:len(rows)])
            if delta is not None:
                expected.append(delta)

        result = paired.assess(a, b, y, trials=73, block=3)
        self.assertEqual(result["n"], 10)
        self.assertAlmostEqual(result["delta"], direct(rows))
        self.assertLess(len(expected), 73)
        self.assertEqual(result["defined"], len(expected))
        lo, hi = np.percentile(expected, [2.5, 97.5])
        self.assertAlmostEqual(result["lo"], lo)
        self.assertAlmostEqual(result["hi"], hi)

    def test_invalid_inputs(self):
        x = [0, 1, 0]
        with self.assertRaises(ValueError):
            paired.assess(x, x, x[:-1])
        with self.assertRaises(ValueError):
            paired.assess([x], [x], [x])
        for kwargs in ({"trials": 0}, {"block": 1.5}, {"block": True}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                paired.assess(x, x, x, **kwargs)
