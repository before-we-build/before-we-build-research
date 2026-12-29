import importlib.util
import io
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "research/studies/aspect-periods-1526-2025/check.py"
if importlib.util.find_spec("numpy"):
    import numpy as np

    SPEC = importlib.util.spec_from_file_location("aspect_periods", SCRIPT)
    c = importlib.util.module_from_spec(SPEC)
    SPEC.loader.exec_module(c)
else:
    np = None


@unittest.skipIf(np is None, "NumPy is required for the aspect period analysis")
class AspectTests(unittest.TestCase):
    def test_pairs_and_agreement(self):
        self.assertEqual(c.ASPECTS, "PNFE")
        np.testing.assert_array_equal(c.flags("123456"), [
            [1, 1, 0, 0], [1, 0, 0, 1], [0, 1, 0, 1],
            [0, 0, 1, 1], [0, 1, 1, 0], [1, 0, 1, 0]])
        shared = c.agreed_flags("51?2?", "141??")
        np.testing.assert_equal(shared[0], [np.nan, 1, np.nan, 0])
        self.assertTrue(np.isnan(shared[1:]).all())
        with self.assertRaises(ValueError):
            c.agreed_flags("51", "5")

    def test_preserve_repeated_years_and_drop_only_unknowns(self):
        dates, y = c.samples([1526, 1526, 1528, 1530], "25?3")
        self.assertEqual(dates.tolist(), [1526, 1526, 1530])
        self.assertEqual(y.sum(axis=1).tolist(), [2, 2, 2])

    def test_no_period_and_insufficient_training(self):
        dates = np.arange(1526, 2026, 5)
        one = np.ones(len(dates))
        self.assertIsNone(c.series(dates, one)["period"])
        one[:20] = 0
        result = c.series(dates, one, full=True)
        self.assertIsNone(result["folds"][0]["period"])
        self.assertEqual(result["folds"][0]["gain"], 0)
        self.assertTrue(result["sparse"])
        self.assertEqual(result["coverage"], 1)
        partial = c.series(dates[15:-20], one[15:-20], full=True)
        self.assertEqual(partial["folds"][-1]["n"], 0)
        singular, base, pred = c.estimate(np.array([1526, 1606, 1686, 1766]),
                                         np.array([1, 0, 1, 0]), dates, periods=(40, 80))
        self.assertIsNone(singular["period"])
        np.testing.assert_allclose(base, pred)

    def test_period_recovery_and_exclusion(self):
        dates = np.arange(1526, 2026)
        y = (np.sin((dates-1526)*2*np.pi/73 + .17) > 0).astype(float)
        r = c.series(dates, y, full=True)
        self.assertEqual(r["period"], 73)
        self.assertGreater(r["relative"], .65)
        original = c.forward_check(dates, y)
        y[dates >= 1776] = 1-y[dates >= 1776]
        changed = c.forward_check(dates, y)
        self.assertEqual(original["period"], changed["period"])
        self.assertLess(changed["relative"], 0.)
        self.assertGreater(original["relative"], .65)

    def test_holm_family(self):
        adjusted = c.holm(dict(A=.02, B=.004, C=None, D=.021, E=.6))
        self.assertEqual(adjusted, dict(A=.08, B=.02, C=None, D=.08, E=1.))
        self.assertAlmostEqual(c.holm({**{k: .8 for k in range(19)}, 19: .015})[19], .3)

    def test_archived_transfer_and_csv(self):
        r = c.report(3)
        rows = r["rows"]
        self.assertEqual(len(rows), 20)
        self.assertEqual(sum(v["positive"] for v in rows.values()), 2*589)
        self.assertEqual(sum(v["n"] for v in rows.values()), 4*589)
        self.assertEqual({k for k, v in rows.items() if v["gain"] > 0},
                         {"SC_P", "RE_F", "PH_F", "RE_E"})
        self.assertEqual([v["period"] for v in rows["SC_P"]["folds"]], [79, 77, 77, 77, 77])
        self.assertAlmostEqual(rows["SC_P"]["relative"], .09913754)
        self.assertEqual(rows["SC_P"]["positive"], 37)
        self.assertEqual(rows["SC_P"]["variants"]["agreed"]["n"], 113)
        self.assertIsNone(rows["TE_N"]["robust_holm"])
        self.assertIsNone(rows["TE_N"]["relative"])
        self.assertTrue(rows["TE_E"]["sparse"])
        self.assertEqual(rows["TE_E"]["positive"], 2)
        self.assertEqual(rows["SC_P"]["quarters"][-1], dict(n=23, positive=3))
        csv_text = io.StringIO()
        c.write_curve(r, csv_text)
        self.assertEqual(csv_text.getvalue(), SCRIPT.with_name("periods.csv").read_text(encoding="utf8"))


if __name__ == "__main__":
    unittest.main()
