import importlib.util
import io
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "research" / "studies" / "tetrad-history-1526-2025" / "check.py"
SPEC = importlib.util.spec_from_file_location("tetrad_history", SCRIPT)
history = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(history)


class RingTests(unittest.TestCase):
    def test_present_steps_keep_intervening_documents_and_boundaries(self):
        self.assertEqual(history.present_steps("15?3", "1", "543", "35"), (1, 1, 0))
        self.assertEqual(history.present_steps("5315", "3153", "1531"), (9, 0, 3))

    def test_all_rings_and_one_complete_turn(self):
        self.assertEqual(len(set(history.RINGS)), 120)
        self.assertEqual(len(set(history.LINKED)), 32)
        r = history.summarize("6123456")
        self.assertEqual((r["+1"], r["-1"], r["shared"]), (6, 0, 6))
        self.assertEqual((r["at_least_forward_120"], r["at_least_forward_32"]), (1, 1))
        self.assertEqual((r["mean_120"], r["mean_32"]), (6 / 5, 6 / 4))

    def test_unknown_and_series_boundary_break_the_chain(self):
        r = history.summarize("11?214", "5?61")
        self.assertEqual((r["known"], r["adjacent"], r["repeats"]), (8, 4, 1))
        self.assertEqual((r["changes"], r["shared"], r["opposite"]), (3, 2, 1))
        self.assertEqual((r["+1"], r["-1"]), (1, 1))
        self.assertEqual((r["mean_120"], r["mean_32"]), (3 / 5, 2 / 4))

    def test_all_ties_count_when_no_edges_are_known(self):
        r = history.summarize("?1?2?")
        self.assertEqual(r["adjacent"], 0)
        self.assertEqual((r["at_least_forward_120"], r["at_least_forward_32"]), (120, 32))


class WindowTests(unittest.TestCase):
    def setUp(self):
        self.csv = "series,year,title,summary,url,A,B\n"
        for series, width in (("EU", 50), ("UK", 25)):
            for year in range(2025, 1525, -width):
                self.csv += f"{series},{year},title,note,url,1,1\n"

    def test_order_and_strict_agreement(self):
        data = self.csv.replace("UK,1550,title,note,url,1,1", "UK,1526,t,s,u,2,3")
        data = data.replace("UK,1575,title,note,url,1,1", "UK,1575,t,s,u,?,4")
        data = data.replace("EU,1575,title,note,url,1,1", "EU,1575,t,s,u,?,?")
        codes, agreed = history.read_codes(io.StringIO(data))
        a, b, strict = codes["UK"]
        self.assertEqual((a[:3], b[:3], strict[:3]), ("2?1", "341", "??1"))
        self.assertEqual(len(strict), 20)
        self.assertEqual(len(agreed), 27)
        self.assertEqual(agreed[0], (1600, 1))

    def test_invalid_window_or_code(self):
        for key, value in (("UK,1550", "UK,1551"), ("EU,2025", "EU,2026"),
                           ("url,1,1", "url,0,1"), ("UK,1550", "XX,1550")):
            with self.subTest(value=value), self.assertRaises(ValueError):
                history.read_codes(io.StringIO(self.csv.replace(key, value)))


class CalendarTests(unittest.TestCase):
    def test_phase_and_inexact_sixths(self):
        self.assertEqual([history.predict(y, 80, 1) for y in (1538, 1539, 1604, 1605)],
                         [1, 2, 6, 1])
        self.assertEqual(history.phase_scores([(1526, 6), (1527, 1)], [(1779, 1)], 12),
                         (2, 1, 1, 1, 1))

    def test_keep_both_tied_phases_and_tied_modes(self):
        self.assertEqual(history.phase_scores([(1775, 1)], [(1776, 1)], 12),
                         (1, 2, 0, 0.5, 1))
        self.assertEqual(history.constants([(1526, 2), (1775, 1)], [(1776, 2), (1810, 2)]),
                         [(1, 1, 0), (2, 1, 2)])


class HistoricalSampleTests(unittest.TestCase):
    def test_reported_counts_follow_the_archived_codes(self):
        with SCRIPT.with_name("observations.csv").open(encoding="utf-8-sig", newline="") as f:
            codes, agreed = history.read_codes(f)
        strict = [triple[2] for triple in codes.values()]
        result = history.summarize(*strict)
        self.assertEqual([result[k] for k in ("known", "adjacent", "changes", "shared",
                                              "+1", "-1", "at_least_forward_32")],
                         [24, 17, 14, 11, 1, 1, 30])
        self.assertEqual(history.present_steps(*strict), (7, 2, 0))
        early = [(y, c) for y, c in agreed if y <= 1775]
        late = [(y, c) for y, c in agreed if y > 1775]
        self.assertEqual((len(early), len(late)), (12, 12))
        self.assertEqual(history.constants(early, late), [(3, 5, 3)])
        self.assertEqual(history.phase_scores(early, late, 80), (7, 3, 1, 1, 1))
        self.assertEqual(history.phase_scores(early, late, 81), (7, 1, 0, 0, 0))
        self.assertEqual(history.phase_scores(early, late, 86), (5, 1, 5, 5, 5))


if __name__ == "__main__":
    unittest.main()
