import importlib.util
import random
import unittest
from itertools import product
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "research/studies/tetrad-decades-1526-2025/check.py"
SPEC = importlib.util.spec_from_file_location("tetrad_decades", SCRIPT)
dec = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(dec)


class DecadeTests(unittest.TestCase):
    def test_archived_positions_and_supplementary_exclusions(self):
        years, modes = dec.read_data()
        self.assertEqual(set(years), set(dec.DOMAINS))
        expected_ids = {f"{d}{i:03d}" for d in years for i in range(1, 251)}
        self.assertTrue((dec.SHARED | dec.ART_RANGES) <= expected_ids)
        self.assertEqual(len(dec.SHARED), 22)
        rating_rows = dec.read_csv(dec.HERE / "ratings.csv", "id slot_a slot_b A B")
        for key, seed in (("slot_a", 27051), ("slot_b", 66219)):
            ids = sorted(expected_ids)
            random.Random(seed).shuffle(ids)
            self.assertEqual([ids[int(r[key])-1] for r in rating_rows], [r["id"] for r in rating_rows])
        a = modes["strict"]
        b = dec.mask(a, dec.SHARED)
        self.assertEqual(a["AR"], b["AR"])
        self.assertEqual(b["SC"][36], "?")
        self.assertEqual(b["PH"][35], "?")
        self.assertEqual(sum(s.count("?") for s in a.values()), 661)
        self.assertEqual(sum(s.count("?") for s in b.values()), 672)

    def test_card_windows_ids_and_rating_permutations(self):
        cards, ratings = {}, []
        for d in dec.DOMAINS:
            cards[d] = []
            for i in range(250):
                key = f"{d}{i+1:03d}"
                cards[d].append(dict(id=key, year=1526 + i*2, title=key, url="https://example.org"))
                ratings.append(dict(id=key, slot_a=len(ratings)+1, slot_b=1250-len(ratings), A="3", B="3"))
        ratings.reverse()
        ratings[-1].update(B="?")
        ratings[-2].update(A="1")
        years, modes = dec.read_codes(cards, ratings)
        self.assertEqual(years["PH"][:3], [1526, 1528, 1530])
        self.assertEqual(modes["strict"]["PH"][:3], "??3")
        self.assertEqual(dec.agreement(modes["A"]["PH"], modes["B"]["PH"]),
                         dict(n=250, both=249, same=248, disagree=1, only_a=1, only_b=0, neither=0))
        for row, key, value in ((cards["PH"][0], "year", 1536), (cards["TE"][2], "id", "TE002"),
                                (ratings[0], "id", "TE249"), (ratings[0], "slot_b", 2),
                                (ratings[0], "A", "12"), (ratings[0], "B", "0")):
            with self.subTest(key=key, value=value):
                old, row[key] = row[key], value
                with self.assertRaises(ValueError):
                    dec.read_codes(cards, ratings)
                row[key] = old

    def test_thresholds_ties_and_no_gap_bridging(self):
        self.assertIsNone(dec.decade("1221?", 2).leader)
        self.assertIsNone(dec.decade("1????", 1).leader)
        self.assertIsNone(dec.decade("11???", 3).leader)
        self.assertEqual(dec.decade("13336", 3).leader, "3")
        profiles = [dec.decade(s, 2).profile for s in ("11???", "125??", "2????", "333??")]
        self.assertEqual(dec.differences(profiles)[1:], [None, None])
        steps = dec.steps([profiles], True)
        self.assertEqual(steps["adjacent"], 1)
        self.assertEqual(steps["repeats"], 1/3)
        self.assertEqual(steps["pairs"][0], [1/3, 1/3, 0, 0, 1/3, 0])
        for ring in ("123456", "153"):
            self.assertEqual(steps[ring]["forward"], 1/3)
            self.assertEqual(steps[ring]["reverse"], 0)
        leaders = {"x": ["6", "1", "2", None, "1", "5", "3"], "y": ["3", "1"]}
        self.assertEqual(dec.steps(leaders.values(), False)["153"]["forward"], 3)
        controls = dec.shuffle_controls(leaders, False, 20, random.Random(1))
        self.assertEqual(controls["123456"]["observed"], 2)
        self.assertEqual(controls["153"]["observed"], 3)

    def test_shuffle_preserves_gap_positions(self):
        values = [dec.decade(s, 2).profile for s in ("11122", "225??", "333??", "135??")]
        seq = values[:2] + [None] + values[2:]
        controls = dec.shuffle_controls({"SC": seq}, True, 10, random.Random(5))
        rng = random.Random(5)
        observed = dec.steps([seq], True)
        shuffled = []
        for _ in range(10):
            rng.shuffle(values)
            shuffled.append(dec.steps([values[:2], values[2:]], True))
        for key in dec.RINGS:
            reference = dec.comparison(observed[key]["net"], [s[key]["net"] for s in shuffled])
            self.assertEqual(controls[key], reference)

    def test_calendar_by_event_year_and_exact_leader_changes(self):
        codes = {"a": "23?3?"}
        blocks = {"a": [dec.decade(codes["a"], 2)]}
        dates = {"a": [1526, 1531, 1532, 1533, 1534]}
        self.assertEqual(dec.summarize(dates, codes, blocks)["calendar_86"], {"hits": 2, "constant_3": 2})
        row = dec.leader_matches(["1", "2", "2", "3", None, "1"], ["4", "1", "2", "2", "3", "1"], 1)
        self.assertEqual((row["adjacent"], row["both"], row["exact"]), (3, 2, 2))
        self.assertEqual(dec.leader_matches("42", "12", 0)["exact"], 0)
        self.assertEqual(dec.leader_matches("42", "12", 0)["destination"], 1)

    def test_minimum_pairs_zero_norm_and_centering(self):
        x = [(1, -1)] * 10
        self.assertEqual(dec.similarity(x, x, 1), (9, None))
        self.assertEqual(dec.similarity(x, [(-2, 2)] * 10, 0), (10, -1))
        self.assertEqual(dec.similarity(x, [(0, 0)] * 10, 0), (10, None))
        self.assertEqual(dec.centered([(1, 0), None, (0, 1)]), [(1, -1), None, (-1, 1)])
        self.assertIsNone(dec.complete_mean([.1, None, .9]))
        result = dec.comparison(.5, [None, .5, .6, .4])
        self.assertEqual((result["trials"], result["defined"], result["fraction"]), (4, 3, 2/3))

    def test_optimized_rotations_equal_linear_comparisons(self):
        left = [(i, 3-i) if i != 3 else None for i in range(15)]
        right = [(i%3, -1) if i != 8 else None for i in range(15)]
        table = dec.phase_table(left, right)
        for i, j in product(range(15), repeat=2):
            for k in dec.LAGS:
                _, score = dec.similarity(left[i:] + left[:i], right[j:] + right[:j], k)
                self.assertEqual(score, table[i, j][k])

    def test_full_search_recovers_a_known_offset(self):
        rng = random.Random(41)
        codes = {d: [rng.choice("123456") * 5 for _ in range(50)] for d in dec.DOMAINS}
        codes["PH"][8:] = codes["SC"][:-8]
        dates = {d: list(range(1526, 2026, 2)) for d in dec.DOMAINS}
        report = dec.analyze(dates, {d: "".join(s) for d, s in codes.items()}, trials=11)
        self.assertEqual(len(report["cells"]), 200)
        self.assertEqual([(r["a"], r["b"], r["lag"]) for r in report["best"]], [("SC", "PH", 8)])
        best = report["best"][0]
        self.assertEqual((best["change"], best["n"], best["exact"]), (1, 41, best["both"]))
        controls = report["controls"]
        self.assertEqual(controls["global"]["observed"], 1)
        self.assertEqual(controls["global"]["defined"], 11)
        self.assertEqual(controls["focus"]["defined"], 49**2)
        self.assertEqual(controls["focus"]["observed"], report["focus"]["forward"]["mean_change"])


if __name__ == "__main__":
    unittest.main()
