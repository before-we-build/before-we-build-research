from __future__ import annotations

import contextlib
import csv
import importlib.util
import io
import math
import random
import tempfile
import unittest
import unittest.mock
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "research" / "studies" / "future-position-agreement" / "agreement.py"
SPEC = importlib.util.spec_from_file_location("future_position_agreement", SCRIPT)
agreement = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(agreement)


def agreed(i: int, r: int) -> str:
    return str(i % 4 + 1)


def scattered(i: int, r: int) -> str:
    return str((i + r) % 4 + 1)


def domain(i: int, r: int) -> str:
    return agreement.ALLOWED["domain"][i % 5]


def make_rows(position=agreed, domain=domain, worry=agreed, interviews=100, raters=4) -> list[tuple[str, ...]]:
    return [
        (f"i{i:03}", f"r{r}", position(i, r), "0", domain(i, r), worry(i, r))
        for i in range(interviews)
        for r in range(raters)
    ]


class AlphaTests(unittest.TestCase):
    def test_matches_krippendorffs_published_example(self) -> None:
        # Krippendorff, "Computing Krippendorff's Alpha-Reliability": nominal 0.743, interval 0.849.
        coders = ("123321412...", "1233224125.3", ".3332342251.", "12332441251.")
        units = [["" if value == "." else value for value in unit] for unit in zip(*coders)]
        self.assertEqual(len(units), 12)
        self.assertAlmostEqual(agreement.krippendorff_alpha(units)[0], 0.743, places=3)
        self.assertAlmostEqual(
            agreement.krippendorff_alpha(units, distance=agreement.interval)[0], 0.849, places=3
        )

    def test_perfect_agreement_and_chance(self) -> None:
        perfect = [[position] * 4 for position in "1234" * 5]
        self.assertEqual(agreement.krippendorff_alpha(perfect), (1.0, 1.0, 1.0))
        rng = random.Random(1)
        chance = [rng.choices("1234", k=4) for _ in range(4000)]
        self.assertAlmostEqual(agreement.krippendorff_alpha(chance)[0], 0, delta=0.03)

    def test_simulated_ratings_have_the_requested_agreement(self) -> None:
        for model in agreement.ERROR_MODELS:
            for prevalence in agreement.PREVALENCES.values():
                units = agreement._simulate_units(random.Random(2), 20000, 4, 0.6, prevalence, model)
                self.assertAlmostEqual(agreement.krippendorff_alpha(units)[0], 0.6, delta=0.03)
                for positions in agreement.CONTRASTS.values():
                    contrast = agreement._contrast(units, positions)
                    self.assertAlmostEqual(agreement.krippendorff_alpha(contrast)[0], 0.6, delta=0.04)

    def test_too_little_variation_is_inconclusive(self) -> None:
        for units in ([["1"] * 4] * 100, [["1"] * 4] * 99 + [["2"] * 4]):
            _, low, high = agreement.krippendorff_alpha(units)
            self.assertTrue(math.isnan(low) and math.isnan(high))
            self.assertEqual(agreement.decide(low, high), "inconclusive")
            self.assertFalse(agreement.should_stop(units))

    def test_decision_uses_the_whole_interval(self) -> None:
        self.assertEqual(agreement.decide(0.67, 0.9), "sufficient")
        self.assertEqual(agreement.decide(0.5, 0.66), "insufficient")
        self.assertEqual(agreement.decide(0.6, 0.9), "inconclusive")


class AnalysisTests(unittest.TestCase):
    def run_analysis(self, rows: list[tuple[str, ...]], *options: str) -> tuple[int, str]:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "ratings.csv"
            with path.open("w", encoding="utf-8", newline="") as handle:
                csv.writer(handle).writerows([agreement.COLUMNS, *rows])
            output = io.StringIO()
            with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
                with unittest.mock.patch("sys.argv", ["agreement.py", "analyze", str(path), *options]):
                    code = agreement.main()
            return code, output.getvalue()

    def test_reports_agreement_contrasts_and_controls(self) -> None:
        code, output = self.run_analysis(make_rows())
        self.assertEqual(code, 0)
        self.assertIn("DECISION: sufficient", output)
        self.assertEqual(output.count("usable by these raters"), 2)
        self.assertNotIn(": no\n", output)
        self.assertIn("reading control: passed, judgment control: passed", output)

    def test_agreement_that_misses_one_contrast_is_not_usable_for_it(self) -> None:
        # Raters swap positions 1 and 2 in some interviews and agree on everything else.
        swapped = make_rows(lambda i, r: "12"[r % 2] if i % 4 < 2 and i % 7 < 2 else agreed(i, r))
        output = self.run_analysis(swapped)[1]
        self.assertIn("DECISION: sufficient", output)
        self.assertIn("position 1 against the rest: no", output)

    def test_low_agreement_stops_the_study_after_the_first_block(self) -> None:
        self.assertIn("DECISION: insufficient", self.run_analysis(make_rows(scattered))[1])
        block = make_rows(scattered, interviews=50)
        interim = self.run_analysis(block, "--interim")[1]
        self.assertIn("STOP", interim)
        self.assertNotIn("alpha", interim)
        self.assertIn("DECISION: insufficient, stopped early", self.run_analysis(block)[1])
        self.assertIn("CONTINUE", self.run_analysis(make_rows(interviews=50), "--interim")[1])

    def test_failed_reading_control_blocks_a_sufficient_decision(self) -> None:
        unread = make_rows(domain=lambda i, r: domain(i + r, r))
        output = self.run_analysis(unread)[1]
        self.assertIn("DECISION: inconclusive", output)
        self.assertIn("reading control: FAILED", output)
        same_domain = make_rows(domain=lambda i, r: "work")
        self.assertIn("reading control: FAILED", self.run_analysis(same_domain)[1])

    def test_only_the_registered_sample_gives_a_decision(self) -> None:
        for size in ({"interviews": 99}, {"raters": 3}, {"interviews": 50}):
            output = self.run_analysis(make_rows(**size))[1]
            self.assertIn("NO DECISION", output)
            self.assertNotIn("usable by these raters", output)
        self.assertEqual(self.run_analysis(make_rows(interviews=49), "--interim")[0], 1)

    def test_rejects_missing_duplicate_and_invalid_ratings(self) -> None:
        rows = make_rows()
        invalid = [(*rows[0][:2], "5", *rows[0][3:]), *rows[1:]]
        for broken, message in ((rows[1:], "no rating by"), ([*rows, rows[0]], "second rating"), (invalid, "position")):
            code, output = self.run_analysis(broken)
            self.assertEqual(code, 1)
            self.assertIn(message, output)


if __name__ == "__main__":
    unittest.main()
