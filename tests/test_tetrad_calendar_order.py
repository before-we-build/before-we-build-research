import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "research/studies/tetrad-periods-1526-2025/calendar_order.py"
SPEC = importlib.util.spec_from_file_location("calendar_order", SCRIPT)
order = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(order)

# Irregular dates include both ends of the series and the 1775/1776 boundary.
YEARS = [1526 + 10 * i + j for i in range(50) for j in (0, 1, 3, 5, 9)]


class LeaderTests(unittest.TestCase):
    def test_no_bridging_ties_singletons_or_outside_leaders(self):
        blocks = ["11???", "555??", "3366?", "33???", "1????", "11???", "55???",
                  "22233", "333??", "111??"]
        row = order.analyze(YEARS, "".join(blocks).ljust(250, "?"))
        self.assertEqual(row["leaders"], "15?3?15231".ljust(50, "?"))
        run = row["rings"]["153"]["leader_run"]
        self.assertEqual((run["changes"], run["sequence"], run["total_turns"]), (1, "15", 0))

    def test_return_to_start_requires_all_steps(self):
        run = order.leader_run("3456612", "123456")
        self.assertEqual((run["changes"], run["turns"]), (5, 0))
        self.assertEqual(order.leader_run("34566123", "123456")["turns"], 1)
        self.assertEqual(order.leader_run("34566123", "165432")["changes"], 0)
        self.assertEqual(order.leader_run("3216543", "165432")["turns"], 1)

    def test_repeats_wrong_steps_and_disjoint_turns(self):
        run = order.leader_run("1531?5531153153", "153")
        self.assertEqual(run, dict(windows=6, changes=7, turns=2, total_turns=3,
                                   sequence="5531153153", start=1576, end=1675))
        self.assertEqual(order.leader_run("13513", "153")["changes"], 0)
        self.assertEqual(order.leader_run("13513", "135")["turns"], 1)
        self.assertEqual(order.leader_run("13531", "153")["sequence"], "531")
        self.assertEqual(order.leader_run("1111111?153", "153")["changes"], 2)

    def test_opportunities_use_changes_in_any_order(self):
        for seq, windows in [("111555333", 0), ("11553311", 1), ("1515", 1), ("15315", 2),
                             ("153?15", 0), ("153215", 0), ("1531?1531", 2)]:
            for ring in ("153", "135"):
                self.assertEqual(order.opportunities(seq, ring), windows)
        self.assertEqual(order.leader_run("1515", "153")["total_turns"], 0)
        self.assertEqual(order.leader_run("15315", "153")["total_turns"], 1)


class CalendarTests(unittest.TestCase):
    def test_every_phase_against_direct_prediction(self):
        for ring in ("123456", "165432", "153", "135"):
            cards = list(zip([1526, 1526, 1555, 1775, 1776, 2025], ring * 2))
            for period in range(40, 161):
                expected = [sum(ring[(y - 1526 + phase) % period * len(ring) // period] == c
                                for y, c in cards) for phase in range(period)]
                self.assertEqual(order.phase_scores(cards, ring, period), expected)

    def test_known_cycles_include_both_period_boundaries(self):
        for ring, period, phase in (("123456", 40, 39), ("165432", 91, 13),
                                    ("153", 91, 13), ("135", 160, 159)):
            codes = "".join(ring[(y - 1526 + phase) % period * len(ring) // period] for y in YEARS)
            row = order.analyze(YEARS, codes)["rings"][ring]
            for key, size in (("all", 250), ("train", 125), ("test", 125)):
                model = row[key]
                self.assertEqual((model["period"], model["phase"]), (period, phase))
                self.assertEqual((model["n"], model["hits"]), (size, size))

    def test_period_and_constant_are_frozen_at_split(self):
        # The final training card falls in 1775. Only two training cards qualify.
        codes = "5" + "2" * 123 + "3" + "5" * 125
        row = order.analyze(YEARS, codes)["rings"]
        self.assertEqual(row["123456"]["train"]["n"], 125)
        train, test = row["153"]["train"], row["153"]["test"]
        self.assertEqual((train["n"], train["constant"], train["constant_hits"]), (2, "3", 1))
        self.assertEqual((test["n"], test["constant"], test["constant_hits"]), (125, "3", 0))
        self.assertEqual(row["153"]["all"]["constant"], "5")
        for key in ("period", "phase"):
            self.assertEqual(train[key], test[key])
        expected = sum("153"[(y - 1526 + train["phase"]) % train["period"] * 3 // train["period"]]
                       == "5" for y in YEARS[125:])
        self.assertEqual(test["hits"], expected)

    def test_fit_ties_and_no_training_cards(self):
        self.assertEqual(order.fit([(1526, "2")], "123456"), dict(period=40, phase=7, constant="2"))
        result = order.analyze(YEARS, "?" * 125 + "1" * 125)["rings"]["153"]
        self.assertEqual(result["test"], dict(n=125, period=None, phase=None, hits=None,
                                              constant=None, constant_hits=None))
        self.assertEqual(result["all"]["n"], 125)
        self.assertEqual(order.analyze(YEARS, "?" * 250)["rings"]["153"]["leader_run"]["sequence"], "")

    def test_invalid_structure(self):
        for years, codes in ((YEARS[:-1], "1" * 250), (YEARS, "x" * 250),
                             ([1525] + YEARS[1:], "?" * 250)):
            with self.assertRaises(ValueError):
                order.analyze(years, codes)


class ArchiveTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = SCRIPT.parents[1] / "tetrad-decades-1526-2025/check.py"
        spec = importlib.util.spec_from_file_location("tetrad_decades", path)
        decades = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(decades)
        dates, modes = decades.read_data()
        cls.rows = {(field, ring): result for field, codes in modes["strict"].items()
                    for ring, result in order.analyze(dates[field], codes)["rings"].items()}

    def test_turns_and_opportunities(self):
        runs = {key: row["leader_run"] for key, row in self.rows.items()}
        self.assertEqual({k: v["windows"] for k, v in runs.items() if v["windows"]},
                         {("RE", "153"): 1, ("RE", "135"): 1, ("SC", "153"): 1, ("SC", "135"): 1})
        self.assertEqual({k: v["total_turns"] for k, v in runs.items() if v["total_turns"]},
                         {("RE", "153"): 1})
        self.assertEqual(runs["RE", "153"], dict(windows=1, changes=3, turns=1, total_turns=1,
                                                 sequence="555315", start=1706, end=1765))

    def test_full_and_held_out_comparisons(self):
        self.assertEqual(len(self.rows), 20)
        for sample, expected in (("all", {("SC", "135")}), ("test", set())):
            self.assertEqual({key for key, row in self.rows.items()
                              if row[sample]["hits"] >= row[sample]["constant_hits"]}, expected)
        science = self.rows["SC", "135"]
        self.assertEqual(science["all"], dict(period=75, phase=40, n=89, hits=47,
                                              constant="3", constant_hits=44))
        self.assertEqual(science["test"], dict(period=69, phase=32, n=46, hits=13,
                                               constant="3", constant_hits=23))


if __name__ == "__main__":
    unittest.main()
