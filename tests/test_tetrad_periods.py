import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "research/studies/tetrad-periods-1526-2025/check.py"
if importlib.util.find_spec("numpy"):
    import numpy as np
    SPEC = importlib.util.spec_from_file_location("study_periods", SCRIPT)
    periods = importlib.util.module_from_spec(SPEC)
    SPEC.loader.exec_module(periods)
else:
    np = None


@unittest.skipIf(np is None, "NumPy is needed for the harmonic research analysis")
class PeriodTests(unittest.TestCase):
    def test_repeated_years_and_missing_values(self):
        dates, y = periods.observations([1526, 1526, 1528, 1529], "31?6")
        self.assertEqual(dates.tolist(), [1526, 1526, 1529])
        self.assertEqual(y.sum(axis=0).tolist(), [1, 0, 1, 0, 0, 1])
        with self.assertRaises(ValueError):
            periods.observations([1526], "12")

    def test_exact_known_waves_and_first_tie(self):
        dates = np.arange(1526, 2026, 3)
        for period in (40, 77, 160):
            t = np.arange(len(dates))
            wave = .08*np.sin(2*np.pi*dates/period) + .0003*t
            y = np.column_stack((.5+wave, .5-wave))
            scores = periods.scan(dates, y)
            best = periods.winner(scores)
            self.assertEqual(best["period"], period)
            self.assertAlmostEqual(best["gain"], 1.)
            np.testing.assert_allclose(periods.contributions(dates, y, period), [.5, .5])
        self.assertEqual(periods.winner([.2, .2], [60, 120])["period"], 60)
        with self.assertRaises(ValueError):
            periods.scan(dates, np.ones((len(dates), 6)))

    def test_constant_and_shared_error(self):
        year = np.arange(1526, 2026)
        y = np.eye(6)[np.arange(len(year)) % 6]
        a, b = (year[:12], y[:12]), (year[12:], y[12:])
        self.assertAlmostEqual(periods.evaluate(a, b, {"constant": None})["constant"], 5/6)
        scores = {"a": [.1, .4, 0], "b": [.6, .1, 0]}
        self.assertEqual(periods.shared(scores, ("a", "b"))["period"], 40)

    def test_excluded_outcomes_cannot_change_fitted_periods(self):
        dates, modes = periods.archive.read_data()
        data = {d: periods.observations(dates[d], v) for d, v in modes["strict"].items()}
        original = periods.fold(data, 3)
        times, y = data["SC"]
        y[(times >= 1826) & (times <= 1925)] = np.eye(6)[5]
        modified = periods.fold(data, 3)
        for key in ("shared4", "shared5"):
            self.assertEqual(original[key], modified[key])
        for k in ("period", "flat_period"):
            self.assertEqual(original["fields"]["SC"][k], modified["fields"]["SC"][k])
        self.assertNotEqual(original["fields"]["SC"]["loss"], modified["fields"]["SC"]["loss"])

    def test_stratified_blocks(self):
        years = np.arange(500)
        for width in (10, 20):
            orders = periods.block_orders(width, 4, 511)
            np.testing.assert_array_equal(orders, periods.block_orders(width, 4, 511))
            for order in orders:
                np.testing.assert_array_equal(np.sort(order), years)
                np.testing.assert_array_equal(order // 100, years // 100)
                np.testing.assert_array_equal(order % width, years % width)
                self.assertTrue(np.all(np.diff(order.reshape(-1, width)) == 1))

    def test_batched_controls_agree_with_direct_refits_and_holdouts(self):
        dates, modes = periods.archive.read_data()
        choices = (42, 58, 77, 99, 156)
        for width in (10, 20):
            orders = np.vstack((np.arange(500), periods.block_orders(width, 3, 823)))
            for d in ("TE", "SC", "PH"):
                years, y = periods.observations(dates[d], modes["strict"][d])
                quick = periods.permutation_scores(years, y, orders, choices)
                transfer = periods.flat_transfer(years, y, orders, choices)
                for i, order in enumerate(orders):
                    moved = np.argsort(order)[years-1526]+1526
                    slow = periods.scan(moved, y, choices)
                    np.testing.assert_allclose(quick[i], slow, atol=2e-12)
                    delta = 0.
                    for j in range(5):
                        hold = (moved - 1526)//100 == j
                        train = moved[~hold], y[~hold]
                        test = moved[hold], y[hold]
                        scores = periods.scan(*train, choices, linear=False)
                        best = choices[int(np.argmax(scores))]
                        loss = periods.evaluate(train, test, {"constant": None, "flat_wave": best})
                        delta += int(hold.sum()) * (loss["constant"]-loss["flat_wave"])
                    self.assertAlmostEqual(transfer[i], delta/len(y), places=11)

    def test_archived_findings(self):
        r = periods.report(trials=3)
        table = np.genfromtxt(SCRIPT.with_name("periods.csv"), delimiter=",", names=True)
        self.assertEqual(table.dtype.names, ("period_years", *periods.FIELDS))
        self.assertEqual(table["period_years"].tolist(), r["periods"])
        for field, row in r["fields"].items():
            np.testing.assert_allclose(table[field], row["gains"], rtol=0., atol=5.1e-10)
        self.assertEqual([v["best"]["period"] for v in r["fields"].values()], [49, 61, 88, 77, 56])
        self.assertEqual([r[k]["period"] for k in ("shared4", "shared5")], [62, 57])
        example = r["science_example"]
        self.assertEqual([q[2] for q in example["quarters"]], [13, 9, 5, 17])
        self.assertEqual(sum(w["n"] for w in example["last_quarters"]), 23)
        self.assertEqual(sum(w["third"] for w in example["last_quarters"]), 17)
        self.assertIsNone(r["fields"]["TE"]["decades"]["peak"])
        self.assertTrue(all(t["similarity"] is None for t in r["fields"]["TE"]["decades"]["lags"].values()))
        loss = r["validation"]["loss"]
        self.assertAlmostEqual(loss["core"]["local"], .6514591579082728)
        self.assertAlmostEqual(loss["all"]["constant"], .5766532298103436)
        self.assertAlmostEqual(loss["SC"]["flat_wave"], .7224437254090191)


if __name__ == "__main__":
    unittest.main()
