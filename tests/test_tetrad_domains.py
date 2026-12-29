import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "research" / "studies" / "tetrad-domains-1526-2025" / "check.py"
SPEC = importlib.util.spec_from_file_location("tetrad_domains", SCRIPT)
domains = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(domains)


class InputTests(unittest.TestCase):
    def setUp(self):
        self.cards, self.ratings = {}, []
        for name, prefix in domains.DOMAINS.items():
            self.cards[name] = []
            for i in range(20):
                key = f"{prefix}{i + 1:02d}"
                year = 1526 + 25 * i + (24 if i % 2 else 0)
                self.cards[name].append({"id": key, "year": str(year)})
                slot = len(self.ratings) + 1
                self.ratings.append({"id": key, "slot_a": str(slot), "slot_b": str(101 - slot),
                                     "A": "1", "B": "1"})

    def test_join_by_id_and_independent_totals(self):
        self.cards["philosophy"].reverse()
        self.ratings[0].update(A="2", B="3")
        self.ratings[1].update(A="?", B="3")
        self.ratings[2].update(A="?", B="?")
        self.ratings.reverse()
        years, codes = domains.read_codes(self.cards, self.ratings)
        self.assertEqual((years["philosophy"][0], years["philosophy"][-1]), (1526, 2025))
        self.assertEqual([codes[k]["philosophy"][:4] for k in ("strict", "A", "B")],
                         ["???1", "2??1", "33?1"])
        report = domains.report(years, codes)
        for mode, missing, skipped in (("strict", 3, 3), ("A", 2, 3), ("B", 1, 2)):
            row = report[mode]["series"]["total"]
            self.assertEqual((row["missing"], row["known"]), (missing, 100 - missing))
            self.assertEqual((row["skipped"], row["adjacent"]), (skipped, 95 - skipped))
            self.assertEqual(report[mode]["synchrony"]["total"]["compared"], 200 - 4 * missing)

    def test_invalid_id_date_slot_or_code(self):
        card, rating = self.cards["philosophy"][0], self.ratings[0]
        for row, key, value in (
            (card, "id", "PH02"), (card, "id", "SC01"), (card, "year", "1525"),
            (card, "year", "1551"), (rating, "id", "PH02"), (rating, "id", "XX01"),
            (rating, "slot_a", "2"), (rating, "slot_b", "101"),
            (rating, "A", "12"), (rating, "B", "0"),
        ):
            with self.subTest(key=key, value=value):
                before, row[key] = row[key], value
                with self.assertRaises(ValueError):
                    domains.read_codes(self.cards, self.ratings)
                row[key] = before


class ComparisonTests(unittest.TestCase):
    def test_overlapping_turns_gaps_and_boundaries(self):
        def summary(*seqs):
            return domains.summarize({k: range(1526, 1526 + len(s)) for k, s in enumerate(seqs)},
                                     dict(enumerate(seqs)))

        full = summary("61234561")
        self.assertEqual((full["+1"], full["turns"]), (7, 2))
        self.assertEqual(full["rings_32"], {"hits": 7, "mean": 7 / 4, "better": 0, "equal": 1})
        broken = summary("12345", "61?234561", "11?214")
        self.assertEqual([broken[k] for k in ("turns", "+1", "-1", "repeats", "opposite")],
                         [0, 10, 1, 1, 1])
        self.assertEqual(summary("53153?15", "315", "143", "35")["present"],
                         {"changes": 8, "forward": 7, "reverse": 1, "turns": 2})

    def test_calendar_phase_is_fixed_and_all_ties_count(self):
        row = domains.summarize({"a": [1526]}, {"a": "3"})
        self.assertEqual(row["calendar_86"], {"shift": 23, "constant_3": 1, "hits": 0,
                                              "mean": 14 / 86, "better": 14, "equal": 72})
        blank = domains.summarize({"a": [1526]}, {"a": "?"})
        self.assertEqual(blank["calendar_86"]["equal"], 86)
        self.assertEqual(blank["rings_32"]["equal"], 32)

    def test_synchrony_uses_local_frequencies_and_exact_sum(self):
        table = domains.synchrony({"a": "11?2", "b": "1?22", "c": "????", "d": "1222"})
        self.assertEqual(table["a/b"], {"compared": 2, "matches": 2,
                                         "expected_exact": "8/9", "expected": 8 / 9})
        self.assertEqual(table["a/c"]["expected_exact"], "0")
        self.assertEqual(table["total"], {"compared": 8, "matches": 7,
                                           "expected_exact": "35/9", "expected": 35 / 9})

    def test_eras_count_a_window_once_and_require_three_fields(self):
        row = domains.overlapping_eras({"a": "22?", "b": "222", "c": "252"})
        self.assertEqual(row["compatible"], {1526: ["612", "234"]})
        self.assertEqual((row["windows"], row["matches"], row["expected_exact"]), (2, 1, "4/3"))

    def test_archived_comparisons(self):
        cards = {name: domains.read_csv(domains.RAW / f"{name}.csv", "id year title summary url")
                 for name in domains.DOMAINS}
        ratings = domains.read_csv(domains.HERE / "ratings.csv", "id slot_a slot_b A B")
        report = domains.report(*domains.read_codes(cards, ratings))
        for mode, expected in (("strict", (67, 47, 25, 7, 6, 4, 4, 13, 33, 86, 23)),
                               ("A", (77, 58, 34, 8, 8, 6, 6, 15, 37, 116, 32)),
                               ("B", (80, 66, 37, 10, 8, 6, 4, 15, 36, 125, 29))):
            row = report[mode]["series"]["total"]
            cal, sync = row["calendar_86"], report[mode]["synchrony"]["total"]
            self.assertEqual((row["known"], row["adjacent"], row["changes"], row["+1"], row["-1"],
                              row["present"]["forward"], row["present"]["reverse"], cal["hits"],
                              cal["constant_3"], sync["compared"], sync["matches"]), expected)
        self.assertEqual(report["strict"]["synchrony"]["total"]["expected_exact"], "2823962/116025")
        self.assertEqual(report["strict"]["exploratory_eras"],
                         {"windows": 18, "matches": 3, "expected_exact": "464476/116025",
                          "expected": 464476 / 116025,
                          "compatible": {1626: ["234"], 1851: ["234"], 1876: ["234"]}})


if __name__ == "__main__":
    unittest.main()
