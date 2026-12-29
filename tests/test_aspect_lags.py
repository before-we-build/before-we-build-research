import csv
import importlib.util
import io
import math
from pathlib import Path
import unittest


STUDY = Path(__file__).resolve().parents[1] / "research/studies/aspect-lags-1526-2025"
if importlib.util.find_spec("numpy"):
    import numpy as np
    SPEC = importlib.util.spec_from_file_location("aspect_lags", STUDY / "check.py")
    c = importlib.util.module_from_spec(SPEC)
    SPEC.loader.exec_module(c)
else:
    np = None


@unittest.skipUnless(np is not None, "NumPy is needed for the lag analysis")
class AspectLags(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p, cls.n, cls.modes = c.main_profiles()
        cls.delta = c.changes(cls.p)
        cls.results = c.report(0)

    def test_denominators_and_missing_decades(self):
        self.assertEqual(c.LABELS[12], "SC_P")
        self.assertEqual(c.LABELS[6], "RE_F")
        self.assertEqual(int(self.n[:, 0].sum()), 589)
        self.assertTrue(np.array_equal(np.isfinite(self.p), self.n >= 2))
        observed = self.p.sum(axis=1)
        self.assertTrue(np.all(observed[np.isfinite(observed)] == 2*c.UNIT))
        self.assertEqual([v["adjacent"] for v in self.results["coverage"].values()], [45, 37, 31, 25, 1])
        self.assertEqual(self.results["relaxed_tech"]["eligible"], 0)
        self.assertEqual(np.flatnonzero(np.isfinite(self.delta[-1])).tolist(), [16])
        self.assertTrue(np.all(self.delta[-4:, 16] == 0))

    def test_shift_no_wrap_and_missing_change(self):
        a = np.array([1., 0, -2, np.nan, 1, 1])
        b = np.array([1., 0, 1, 0, -1, 1])
        r = c.stats(a, b, 2, details=True)
        self.assertEqual([r[k] for k in ("n", "nx", "ny", "both")], [3, 1, 1, 1])
        self.assertEqual((r["after_rise"], r["after_other"]), (1, 0))
        self.assertEqual(r["events"][-1], dict(x_start=1556, y_start=1576, dx=-2, dy=-1))
        self.assertFalse(r["eligible"])
        self.assertIsNone(r["score"])
        self.assertEqual(c.stats(b, a, 2)["both"], 1)
        self.assertEqual(c.stats(b, a, 2)["ny"], 2)
        self.assertIsNone(c.stats(np.zeros(6), a, 0)["phi"])
        self.assertIsNone(c.stats(a, np.full(6, np.nan), 0)["after_other"])
        for k in (-1, 6):
            with self.assertRaises(ValueError):
                c.stats(a, b, k)

    def test_thresholds_ties_and_direction(self):
        x = np.array([1., 0, 0, 1, 0, 1, 0, 0, 0, 0, 1])
        y = np.r_[0, x[:-1]]
        r = c.stats(x, y, 1)
        self.assertAlmostEqual(r["score"], math.sqrt(10))
        self.assertLess(c.stats(y, x, 1)["score"], r["score"])
        self.assertEqual(len(c.select([r, r])["top"]), 2)
        self.assertFalse(c.stats(x[:-1], y[:-1], 1)["eligible"])
        x[0] = 0
        self.assertFalse(c.stats(x, y, 1)["eligible"])
        self.assertFalse(c.stats(1-x, y, 1)["eligible"])

    def test_scan_and_simulation_engine_agree(self):
        groups = self.results["groups"]
        self.assertEqual([v["eligible"] for v in groups.values()], [1227, 18, 10, 8])
        self.assertEqual(self.results["totals"], dict(directions=141, positive=597))
        top = groups["global"]["top"][0]
        self.assertEqual(c.row_key(top), ("PH_N", "SC_E", 10))
        self.assertEqual((top["both"], top["nx"], top["ny"], top["n"]), (5, 7, 5, 17))
        engine = c.study.load_module("lag_engine", STUDY / "controls.py")
        scores = engine.maxima(np.diff(self.p, axis=-1)[None])[0]
        np.testing.assert_allclose(scores, [groups[k]["peak"] for k in c.GROUPS])

    def test_calendar_overlap_and_omitted_century(self):
        v = c.shared_dates(self.delta, "SC_P", "RE_F", 1)
        self.assertEqual((v["forward"]["n"], v["reverse"]["n"]), (15, 15))
        self.assertAlmostEqual(v["forward"]["difference"], 2/4 - 1/11)
        self.assertAlmostEqual(v["reverse"]["difference"], 3/4 - 3/11)
        self.assertIsNone(c.shared_dates(self.delta, "TE_P", "RE_F", 1))
        missing = c.masks(self.p, self.modes)["omit1626"]
        self.assertTrue(np.isnan(missing[:, 9:20]).all())
        np.testing.assert_equal(missing[:, 20:], self.delta[:, 20:])

    def test_transfer_keeps_both_changes_inside_the_half(self):
        early = self.results["forward"]
        self.assertEqual(c.row_key(early["global"]["top"][0]), ("AR_P", "PH_F", 2))
        held = early["global"]["held"][0]
        self.assertFalse(held["eligible"])
        self.assertEqual((held["n"], held["nx"], held["ny"], held["both"]), (10, 4, 2, 0))
        blank = self.p.copy()
        blank[:, :, 25:] = np.nan
        other = c.transfer(blank)
        for key, group in early.items():
            self.assertEqual(group["top"], other[key]["top"])
            self.assertTrue(all(row["n"] == 0 for row in other[key]["held"]))
        self.assertEqual(early["focus"]["eligible"], 1)
        self.assertEqual(early["focus"]["held"][0]["n"], 10)

    def test_public_table_reproducible(self):
        out = io.StringIO()
        c.write_table(out)
        self.assertEqual(out.getvalue(), (STUDY / "lags.csv").read_text(encoding="utf8"))
        rows = list(csv.DictReader(io.StringIO(out.getvalue())))
        self.assertEqual(len({(r["source"], r["target"], r["lag_years"]) for r in rows}), 3300)
        self.assertEqual(sum(r["lag_years"] == "0" for r in rows), 300)
        self.assertTrue(all(r["source"][-1] != r["target"][-1] for r in rows))
        self.assertTrue(all((r["score"] != "") == (r["eligible"] == "True") for r in rows))
