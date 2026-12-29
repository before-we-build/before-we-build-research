import csv
import importlib.util
import io
from pathlib import Path
import unittest


HERE = Path(__file__).resolve().parents[1] / "research/studies/historical-past-1526-2025"
SPEC = importlib.util.spec_from_file_location("historical_past", HERE / "check.py")
hp = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(hp)


class DefinitionTests(unittest.TestCase):
    def test_only_explicit_history_counts_and_simultaneous_tags_coexist(self):
        records = {i: {"field": "science"} for i in range(7)}
        records[7] = {"field": "religion"}
        prior = {name: dict.fromkeys(records, 0) for name in ("P1", "P2", "F1", "F2")}
        prior["P1"][1] = prior["P2"][5] = prior["F2"][7] = 1
        data = records, prior
        a = {i: dict.fromkeys(tags, "evidence") for i, tags in enumerate(("", "H", "G", "R", "C", "O", "HG"))}
        b = dict(a)
        b[1] = {}
        b[0] = None
        def labels(name):
            return hp.recode(data, [a, b], name)[1]
        h = labels("H")
        self.assertEqual(list(h["P1"].values()), [0, 1, 0, 0, 0, 0, 1, 0])
        self.assertEqual(list(h["P2"].values()), [None, 0, 0, 0, 0, 0, 1, 0])
        self.assertEqual(labels("H_or_O")["P1"][5], 1)
        self.assertEqual(labels("H_in_P")["P1"][6], 0)
        self.assertEqual(labels("unmixed")["P1"][6], 0)
        self.assertEqual(labels("unmixed")["P1"][1], 1)
        self.assertEqual(labels("unmixed_both")["P1"][1], 0)
        self.assertEqual(labels("P_keep_H")["P2"][5], 0)
        self.assertEqual(labels("P_no_GRC")["P2"][5], 1)
        self.assertEqual(labels("H_in_P")["P1"][1], 1)
        self.assertIsNone(labels("agreed_H")["P1"][1])
        self.assertEqual(labels("A")["P2"][1], 1)
        self.assertEqual(labels("B")["P1"][1], 0)
        self.assertEqual(prior["P2"][5], 1)
        self.assertEqual(h["F2"], prior["F2"])
        with self.assertRaises(ValueError):
            labels("not_a_definition")

    def test_blocks_tags_and_quote_identity(self):
        records = {i: {"summary": "full quote"} for i in range(1, 51)}
        order = {i: i for i in records}
        verify = hp.reading.verify
        labels = verify(records, order, {"1-50": {"1": {"H": "full quote", "G": "quote"}, "50": None}})
        self.assertEqual(labels[2], {})
        self.assertIsNone(labels[50])
        self.assertIn("H", labels[1])
        for row in ({"H": "incorrect"}, {"H": "full", "O": "quote"}, {"T": "quote"}, {}):
            with self.assertRaises(ValueError):
                verify(records, order, {"1-50": {"1": row}})
        for block in ({}, {"1-50": {"51": None}}):
            with self.assertRaises(ValueError):
                verify(records, order, block)


class HistoricalDataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data, cls.views = hp.layers()
        cls.results = hp.report(0)

    def test_masked_orders_and_complete_ratings(self):
        rows = hp.reading.science()
        self.assertEqual(len(rows), 400)
        self.assertEqual([set(a) for a in self.views], [set(rows), set(rows)])
        self.assertNotEqual(hp.reading.order(rows, "A"), hp.reading.order(rows, "B"))
        for key in hp.reading.TAGS:
            self.assertIn("**"+key+" —", hp.reading.guide())

    def test_unchanged_religion_and_calendar(self):
        for sample, length in (("new", 3), ("old", 5), ("all", 8)):
            ref = hp.prior.profiles(self.data["P"], sample)
            for name in hp.DEFINITIONS:
                p = hp.prior.profiles(self.data[name], sample)
                self.assertEqual(p[1], ref[1])
                if name != "agreed_H":
                    self.assertEqual([n for value, n in p[0]], [length]*50)
            v = self.results[sample]
            self.assertEqual(v["definitions"]["H"], v["lags"][1])
            self.assertEqual(v["splits"]["early"]["n"], 23)
            self.assertEqual(v["splits"]["late"]["n"], 23)
            self.assertEqual([r["n"] for r in v["lags"]], list(range(49, 38, -1)))
            self.assertEqual(v["codes"]["total"], 50*length)

    def test_reference_results_preserved(self):
        broad = self.results["new"]["definitions"]["P"]
        self.assertEqual(broad["joint"]["forward"],
                         [[1566, 1576], [1736, 1746], [1826, 1836], [1856, 1866], [2006, 2016]])
        self.assertAlmostEqual(broad["D"], .5445451941176956)
        self.assertEqual(self.results["all"]["definitions"]["P"]["D"], 0)

    def test_reconstruction_counts_and_order(self):
        new = self.results["new"]
        self.assertEqual(new["lags"][1]["joint"]["forward"], [[1826, 1836], [2006, 2016]])
        self.assertFalse(new["lags"][1]["eligible"])
        self.assertIsNone(new["definitions"]["unmixed_both"]["D"])
        self.assertEqual(new["definitions"]["unmixed"]["forward"]["nx"], 1)
        pooled = self.results["all"]
        self.assertEqual(pooled["codes"]["agreement"]["H"]["both"], 9)
        self.assertEqual(len(pooled["codes"]["lost"]), 21)
        self.assertEqual(pooled["codes"]["added"], [])
        point = pooled["lags"][1]
        self.assertEqual((point["forward"]["both"], point["reverse"]["both"]), (3, 5))
        self.assertAlmostEqual(point["D"], -.23631776049776235)
        self.assertEqual(pooled["definitions"]["P_keep_H"]["D"], point["D"])
        self.assertAlmostEqual(pooled["definitions"]["unmixed"]["D"], -.12609766499825611)

    def test_archived_tables(self):
        for table, n in (("ratings", 400), ("lags", 363), ("decades", 1650)):
            out = io.StringIO()
            hp.write_table(out, table)
            self.assertEqual(len(list(csv.DictReader(io.StringIO(out.getvalue())))), n)
            self.assertEqual(out.getvalue(), (HERE/(table+".csv")).read_text(encoding="utf8"))

    @unittest.skipUnless(importlib.util.find_spec("numpy"), "NumPy required for paired controls")
    def test_paired_and_individual_contrasts_agree(self):
        for q in hp.report(60).values():
            a = q["definitions"]["H"]["D"]
            b = q["definitions"]["P"]["D"]
            self.assertAlmostEqual(q["paired"]["narrow"], a)
            self.assertAlmostEqual(q["paired"]["broad"], b)
            self.assertAlmostEqual(q["paired"]["delta"], hp.prior.subtract(a, b))
            self.assertAlmostEqual(q["controls"]["5"]["observed"], a)
