import importlib.util
import unittest
from itertools import combinations, product
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "research/studies/tetrad-lags-1526-2025/check.py"
SPEC = importlib.util.spec_from_file_location("tetrad_lags", SCRIPT)
lags = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(lags)


class ExampleTests(unittest.TestCase):
    def test_directed_match_without_wrapping(self):
        self.assertEqual(lags.compare("12???", "??12?", 2)["exact"], [1])
        self.assertEqual(lags.compare("??12?", "12???", 2)["both"], [])
        self.assertEqual(lags.compare("???12", "12???", 2)["exact"], [])
        for lag in (-1, 5):
            with self.assertRaises(ValueError):
                lags.compare("12345", "12345", lag)

    def test_repeats_gaps_and_distinct_starts(self):
        row = lags.compare("1233?2", "523332", 0)
        self.assertEqual(row["same"], [1, 2, 3, 5])
        self.assertEqual(row["adjacent"], [1, 2, 3])
        self.assertEqual(row["both"], [1, 2])
        self.assertEqual(row["destination"], [1, 2])
        self.assertEqual(row["exact"], [2])
        self.assertEqual(lags.compare("12", "22", 0)["source_changes"], [1])
        self.assertEqual(lags.compare("12", "22", 0)["both"], [])
        self.assertEqual(lags.joint_support("12312", "12?12"), {"12": 2})
        self.assertEqual(lags.expected_rate("????", "1122"), 0)

    def test_dating_widths_and_same_year(self):
        codes = {"a": "?12", "b": "?52"}
        for d, band in ((0, 0), (1, 1), (25, 1), (26, 2), (75, 3), (76, 4), (100, 4), (101, None)):
            dates = {"a": [0, 20, 50], "b": [0, 22, 50+d]}
            result = lags.by_year(dates, codes, 4)
            self.assertEqual([row["destination"] for row in result], [int(band == i) for i in range(5)])
            self.assertFalse(any(row["exact"] for row in result))

    def test_reference_against_independent_tiny_enumeration(self):
        # Rotate already computed slots, then crop the linear comparison at both ends.
        slots = (["12", None, None], [None, "12", "21"], ["32", None, None])
        counts = {k: {} for k in ("total_exact", "max_pooled_exact", "max_pooled_destination",
                                  "max_directed_destination")}
        for offsets in product(range(3), repeat=3):
            events = [[(i, row[(i+j) % 3]) for i in range(3) if row[(i+j) % 3]]
                      for row, j in zip(slots, offsets)]
            exact, arrivals, peak = [0, 0], [0, 0], 0
            for one, two in combinations(events, 2):
                for left, right in ((one, two), (two, one)):
                    for gap in (1, 2):
                        pairs = [(u, v) for i, u in left for j, v in right if j - i == gap]
                        matches = sum(u[-1] == v[-1] for u, v in pairs)
                        arrivals[gap-1] += matches
                        exact[gap-1] += sum(u == v for u, v in pairs)
                        peak = max(peak, matches)
            for dist, value in zip(counts.values(), [sum(exact), max(exact), max(arrivals), peak]):
                dist[value] = dist.get(value, 0) + 1
        observed = lags.reference({"a": "12?2", "b": "1121", "c": "32?3"}, limit=2)
        self.assertEqual(observed, {"rotations": 27, **counts})


class ArchiveTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        dates, modes = lags.read_data()
        cls.runs = {k: lags.analyze(dates, s) for k, s in modes.items()}

    def test_all_lags_and_bounds(self):
        run = self.runs["strict"]
        self.assertEqual(len(run["cells"]), 90)
        self.assertEqual([(r["both"], r["destination"], r["exact"]) for r in run["totals"]],
                         [(12, 2, 0), (21, 5, 0), (20, 4, 1), (20, 9, 2), (23, 5, 0)])
        self.assertEqual([(r["known"], r["same"]) for r in run["totals"]],
                         [(86, 23), (167, 45), (158, 42), (152, 42), (141, 38)])
        self.assertEqual([(r["both"], r["destination"], r["exact"]) for r in run["by_year"]],
                         [(1, 0, 0), (17, 6, 0), (22, 2, 0), (23, 8, 1), (23, 7, 2)])
        self.assertEqual([r["end_gap"] for r in run["exact_all_lags"]], [57, 77, 76, 254, 259, 301])
        self.assertEqual({k: v for k, v in run["support"].items() if v},
                         {"PH/RE": {"34": 1}, "PH/SC": {"23": 1},
                          "AR/TE": {"53": 1}, "RE/TE": {"13": 1}})
        cells = [r for r in run["cells"] if r["lag"]]
        self.assertEqual(sum(r["both"] > 0 for r in cells), 43)
        self.assertEqual(sum(r["both"] >= 2 for r in cells), 21)
        self.assertEqual(run["first_observed"]["PH"]["3"], 1580)

    def test_sensitivity_and_candidate(self):
        for mode, n, total, ph_re in [("strict", 3, 3, 1), ("A", 4, 4, 1), ("B", 3, 7, 3)]:
            cells = {(r["a"], r["b"], r["lag"]): r for r in self.runs[mode]["cells"] if r["lag"]}
            self.assertEqual(sum(r["exact"] for r in cells.values()), total)
            self.assertEqual(cells["PH", "RE", 2]["exact"], ph_re)
            row = cells["SC", "PH", 3]
            self.assertEqual((row["both"], row["destination"], row["exact"]), (n, 3, 1))
            self.assertEqual([x["end_gap"] for x in row["arrivals"]], [72, 90, 76])


if __name__ == "__main__":
    unittest.main()
