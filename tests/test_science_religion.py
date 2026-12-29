import csv
import importlib.util
import io
from pathlib import Path
import unittest


HERE = Path(__file__).resolve().parents[1] / "research/studies/science-religion-1526-2025"
SPEC = importlib.util.spec_from_file_location("science_religion", HERE / "check.py")
study = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(study)


class ComparisonTests(unittest.TestCase):
    def test_direction_and_alignment(self):
        x = [1, 1, -1, 0, 1, -1, 1, -1, -1, 0, 1, 0, 1, 0, 1]
        y = [0] + x[:-1]
        row = study.compare(x, y, 1, True)
        self.assertEqual(row["n"], 14)
        self.assertTrue(row["eligible"])
        self.assertEqual(row["forward"]["phi"], 1.0)
        self.assertGreater(row["D"], 0)
        self.assertEqual(row["joint"]["forward"][0], [1536, 1546])
        self.assertEqual(row["D"], -study.compare(y, x)["D"])
        self.assertEqual(study.compare(x, y, 0)["D"], 0)
        self.assertEqual(study.compare(x, y, 0)["n"], len(x))
        self.assertEqual(study.compare(x, y, 2)["n"], len(x)-2)

    def test_identical_mask_in_both_directions(self):
        x = [0, 1, None, -1, 1, 1, 0]
        y = [1, 1, 0, 1, 0, None, 1]
        row = study.compare(x, y, details=True)
        self.assertEqual(row["n"], 2)
        self.assertEqual(row["joint"]["forward"], [])
        self.assertEqual(row["joint"]["reverse"], [[1536, 1546], [1566, 1576]])
        self.assertFalse(row["eligible"])
        self.assertIsNone(row["D"])
        row = study.compare(x, [None]*len(x))
        self.assertEqual(row["n"], 0)
        self.assertIsNone(row["forward"]["after_other"])
        for lag in (-1, len(x)):
            with self.assertRaises(ValueError):
                study.compare(x, y, lag)
        with self.assertRaises(ValueError):
            study.compare(x[:-1], y)

    def test_no_bridge_and_no_false_growth(self):
        series = [(0, 2), (840, 3), (840, 4), (None, 1), (840, 2), (0, 2)]
        self.assertEqual(study.changes(series), [840, 0, None, None, -840])
        self.assertEqual(study.changes(series, [1]), [None, None, None, None, -840])
        for i in range(2, 9):
            self.assertEqual(study.UNIT % (2*i), 0)
        self.assertIsNone(study.compare([0]*12, [1, -1]*6)["D"])

    def test_readings_and_agreement(self):
        self.assertEqual(study.votes(1, 0, "mean", 0), 1)
        self.assertIsNone(study.votes(1, 0, "agree", 0))
        self.assertIsNone(study.votes(1, None, "mean", 0))
        self.assertEqual(study.votes(1, None, "11", 1), 2)
        self.assertEqual(study.votes(0, 1, "12", 0), 0)
        self.assertEqual(study.votes(0, 1, "12", 1), 2)
        row = study.agreement([(1, 1), (0, 1), (0, 0), (None, 0)])
        self.assertEqual((row["n"], row["missing"]), (3, 1))
        self.assertAlmostEqual(row["positive"], 2/3)
        self.assertIsNone(study.agreement([(0, 0)])["positive"])
        with self.assertRaises(ValueError):
            study.blind.unique([("2", "A"), ("2", "B")])

    def test_block_and_evidence_required(self):
        cards = {i: {"summary": "source text"} for i in range(1, 161)}
        order = {i: i for i in cards}
        validate = study.blind.validate
        for data in ({"1-80": {}}, {"1-80": {"81": "text"}, "81-160": {}},
                     {"1-80": {"1": "made up"}, "81-160": {}}):
            with self.assertRaises(ValueError):
                validate(data, cards, order)
        values = validate({"1-80": {"1": "text"}, "81-160": {"85": None}}, cards, order)
        self.assertEqual((values[1], values[80], values[85]), (1, 0, None))

    def test_stability_needs_more_than_a_contrast(self):
        p = study.compare([1, 0, 0]*6, [0, 1, 0]*6)
        splits = {"early": p, "late": p}
        readings = {"11": p, "22": p}
        c = {"bootstrap": {"defined": 100, "lo": .2, "hi": 1}, "rotations": {"fraction": .04}}
        self.assertTrue(study.tests_of_order(p, splits, readings, c))
        for v in (dict(p, eligible=False), dict(p, D=-1)):
            self.assertFalse(study.tests_of_order(p, dict(splits, late=v), readings, c))
        self.assertFalse(study.tests_of_order(dict(p, forward={"phi": -.2}), splits, readings, c))
        c["bootstrap"]["lo"] = 0
        self.assertFalse(study.tests_of_order(p, splits, readings, c))


class ArchiveTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = study.read_data()

    def test_all_cards_rated_and_linked(self):
        records, labels = self.data
        self.assertEqual(len(records), 800)
        self.assertEqual(sum(r["sample"] == "new" for r in records.values()), 300)
        orders = set()
        for key in study.blind.SEEDS:
            order = study.blind.shuffled(records, key)
            self.assertEqual(set(order.values()), set(records))
            self.assertEqual(set(labels[key]), set(records))
            orders.add(tuple(order.values()))
        self.assertEqual(len(orders), 4)
        for sample, n in (("new", 150), ("old", 250), ("all", 400)):
            for r in study.evidence(self.data, sample).values():
                self.assertEqual(r["n"]+r["missing"], n)
                self.assertEqual(r["n"], r["both"]+r["first_only"]+r["second_only"]+r["neither"])

    def test_decade_shares_and_split_boundaries(self):
        for sample, quota in (("new", 3), ("old", 5), ("all", 8)):
            profiles = study.profiles(self.data, sample)
            for series in profiles:
                self.assertEqual(len(series), 50)
                for value, n in series:
                    self.assertLessEqual(n, quota)
                    if n >= 2:
                        self.assertTrue(0 <= value <= study.UNIT)
                    else:
                        self.assertIsNone(value)
            self.assertLessEqual(study.primary(profiles)["n"], 48)
            for exclude in (range(25), range(25, 50)):
                self.assertLessEqual(study.primary(profiles, exclude)["n"], 23)
            for i in range(10, 40, 10):
                self.assertLessEqual(study.primary(profiles, range(i, i+10))["n"], 36)

    def test_observed_leads_and_calendar_overlap(self):
        results = study.report(0)
        new, old, pooled = (results[s]["lags"][1] for s in study.SAMPLES)
        self.assertEqual([row["n"] for row in (new, old, pooled)], [48, 48, 48])
        self.assertEqual(new["joint"]["forward"],
                         [[1566, 1576], [1736, 1746], [1826, 1836], [1856, 1866], [2006, 2016]])
        self.assertEqual(new["joint"]["reverse"], [[1726, 1736]])
        self.assertAlmostEqual(new["D"], .5445451941176956)
        self.assertAlmostEqual(old["D"], -.0992224874663756)
        self.assertEqual(pooled["D"], 0)
        self.assertFalse(results["new"]["splits"]["early"]["eligible"])
        self.assertTrue(results["new"]["splits"]["late"]["eligible"])
        extra = results["all"]["exploratory"]
        self.assertEqual(extra["overlap"]["science_P"]["shared"], [1566])
        self.assertEqual(len(extra["overlap"]["religion_F"]["shared"]), 11)
        self.assertEqual(extra["mixed"]["new_science_old_religion"]["forward"]["both"], 3)

    def test_tables_from_sources(self):
        for name, length in (("ratings", 800), ("decades", 900), ("lags", 198)):
            out = io.StringIO()
            if name == "ratings":
                study.blind.write_table(out)
            else:
                study.write_table(out, name == "decades")
            self.assertEqual(len(list(csv.DictReader(io.StringIO(out.getvalue())))), length)
            self.assertEqual(out.getvalue(), (HERE / (name+".csv")).read_text(encoding="utf8"))

    def test_single_omission_matches_direct_removal(self):
        cards, annotations = self.data
        p = study.profiles(self.data, "new")
        baseline = study.primary(p)["D"]
        summary = study.leave_one(self.data, "new", p)
        for key in ("NS001", "NS081", "NR093", "NR150"):
            reduced = {k: v for k, v in cards.items() if k != key}
            row = study.primary(study.profiles((reduced, annotations), "new"))
            if row["eligible"] and baseline is not None:
                self.assertLessEqual(summary["minimum"], row["D"])
                self.assertGreaterEqual(summary["maximum"], row["D"])
                self.assertEqual(row["D"]*baseline < 0, key in summary["flips"])

    @unittest.skipUnless(importlib.util.find_spec("numpy"), "NumPy required for calendar controls")
    def test_primary_contrast_agrees_with_numpy(self):
        for result in study.report(80).values():
            point = result["lags"][1]
            for v in result["controls"].values():
                if point["D"] is None:
                    self.assertIsNone(v["observed"])
                else:
                    self.assertAlmostEqual(point["D"], v["observed"])
