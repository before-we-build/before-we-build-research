import importlib.util
import json
import math
from pathlib import Path
import statistics
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "research/studies/science-religion-1526-2025/controls.py"
if importlib.util.find_spec("numpy"):
    import numpy as np

    SPEC = importlib.util.spec_from_file_location("science_religion_controls", SCRIPT)
    controls = importlib.util.module_from_spec(SPEC)
    SPEC.loader.exec_module(controls)
else:
    np = None


def direct(rows):
    complete = [
        tuple(int(v > 0) for v in row) for row in rows if all(map(math.isfinite, row))
    ]
    if len(complete) < 2 or any(min(c) == max(c) for c in zip(*complete)):
        return None
    xt, yt, xlate, ylate = zip(*complete)
    return statistics.correlation(xt, ylate) - statistics.correlation(yt, xlate)


@unittest.skipIf(np is None, "NumPy is optional")
class DirectionalControlsTests(unittest.TestCase):
    def test_known_direction_no_endpoint_wrap_and_swapping(self):
        # Four comparisons give perfect agreement forward and opposition backward.
        x = [-1, 0, 2, 1, 0]
        y = [1, -1, 0, 3, 1]
        result = controls.assess(x, y)
        self.assertEqual(result["observed"], 2.0)
        self.assertEqual(result["bootstrap"], {"defined": 9999, "lo": 2.0, "hi": 2.0})
        self.assertEqual(result["rotations"], {"defined": 4, "hits": 0, "fraction": 0.2})
        self.assertEqual(controls.assess(y, x, trials=1)["observed"], -2.0)
        json.dumps(result, allow_nan=False)

    def test_gap_in_either_field_drops_both_directions(self):
        x = [0, 0, 1, np.nan, 1, 1, 0]
        y = [1, 0, 0, -1, 0, 1, 1]
        self.assertEqual(controls.assess(x, y, trials=16)["observed"], 2.0)
        self.assertEqual(controls.assess(y, x, trials=16)["observed"], -2.0)

    def test_lag_is_measured_before_removing_gaps(self):
        x = [0, np.nan, 0, np.nan, 1, np.nan, 1, np.nan, 0]
        y = [1, np.nan, 0, np.nan, 0, np.nan, 1, np.nan, 1]
        self.assertIsNone(controls.assess(x, y)["observed"])
        self.assertEqual(controls.assess(x, y, k=2, trials=8)["observed"], 2.0)

    def test_two_complete_rows_suffice_and_ties_count(self):
        x = [0, 1, 0, 1]
        result = controls.assess(x, x, k=2, trials=2)
        self.assertEqual(result["observed"], 0.0)
        self.assertEqual(result["rotations"], {"defined": 3, "hits": 3, "fraction": 1.0})
        self.assertIsNone(controls.assess(x, x, k=3)["observed"])

    def test_undefined_margin_and_undefined_rotations(self):
        result = controls.assess([1, 0, 1, 0], [0, 0, 0, 1])
        self.assertIsNone(result["observed"])
        self.assertEqual(result["bootstrap"], {"defined": 0, "lo": None, "hi": None})
        self.assertEqual(result["rotations"], {"defined": 2, "hits": 0, "fraction": None})
        json.dumps(result, allow_nan=False)

        x = [0, 0, 0, 1, 0, np.nan]
        y = [1, 0, 1, 1, 0, np.nan]
        # Shifts 1 and 2 yield 1.5 and 0. Shifts 3 through 5 are undefined.
        result = controls.assess(x, y, trials=4)
        self.assertEqual(result["rotations"], {"defined": 2, "hits": 1, "fraction": 2 / 3})

    def test_seeded_paired_block_bootstrap_against_direct_pearson(self):
        x = [0, 1, 0, 0, 1, 0, 1, 0, 0, 1, np.nan, 1, np.nan, 0, 0, 1, 0]
        y = [0, 0, 1, 0, 0, np.nan, 0, 1, 0, 0, 1, 0, 1, 0, 0, 0, 1]
        rows = list(zip(x, y, x[1:], y[1:]))
        rng = np.random.default_rng(15262025)
        expected = []
        for _ in range(73):
            draw = []
            while len(draw) < len(rows):
                start = int(rng.integers(len(rows)))
                draw.extend(rows[(start + i) % len(rows)] for i in range(3))
            value = direct(draw[:len(rows)])
            if value is not None:
                expected.append(value)

        result = controls.assess(x, y, trials=73, block=3)
        self.assertEqual(result, controls.assess(x, y, trials=73, block=3))
        self.assertAlmostEqual(result["observed"], direct(rows))
        self.assertEqual(result["bootstrap"]["defined"], len(expected))
        lo, hi = np.percentile(expected, [2.5, 97.5])
        self.assertAlmostEqual(result["bootstrap"]["lo"], lo)
        self.assertAlmostEqual(result["bootstrap"]["hi"], hi)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            controls.assess([1, 0], [1])
        with self.assertRaises(ValueError):
            controls.assess([[1, 0]], [[1, 0]])
        for kwargs in ({"k": 0}, {"k": 1.5}, {"k": True}, {"block": 0}, {"trials": -1}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                controls.assess([1, 0, 1], [1, 0, 1], **kwargs)
