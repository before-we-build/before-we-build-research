"""Reproduce descriptive comparisons for five independently dated series."""

import csv
import importlib.util
import json
from collections import Counter
from fractions import Fraction
from itertools import combinations, pairwise, product
from math import prod
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
RAW = HERE.parents[2] / "raw" / "general" / HERE.name
SPEC = importlib.util.spec_from_file_location(
    "tetrad_history", HERE.parent / "tetrad-history-1526-2025" / "check.py")
history = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(history)

DOMAINS = {"philosophy": "PH", "religion": "RE", "art": "AR", "science": "SC", "technology": "TE"}
PERIOD, SHIFT = 86, 23
TURNS = {"123456123456"[i:i + 7] for i in range(6)}


def read_csv(path, columns):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != columns.split():
            raise ValueError(f"{path}: expected {columns}")
        rows = list(reader)
        if any(None in row or None in row.values() for row in rows):
            raise ValueError(f"{path}: invalid row width")
        return rows


def read_codes(cards, ratings):
    years = {}
    ids = {}
    for domain, prefix in DOMAINS.items():
        rows = sorted(cards[domain], key=lambda row: row["id"])
        ids[domain] = [f"{prefix}{i:02d}" for i in range(1, 21)]
        if [row["id"] for row in rows] != ids[domain]:
            raise ValueError(f"{domain}: expected exactly {prefix}01 to {prefix}20")
        years[domain] = [int(row["year"]) for row in rows]
        for i, year in enumerate(years[domain]):
            if (year - 1526) // 25 != i:
                raise ValueError(f"{ids[domain][i]}: {year} outside its 25-year window")

    by_id = {row["id"]: row for row in ratings}
    if len(by_id) != len(ratings) or set(by_id) != {key for keys in ids.values() for key in keys}:
        raise ValueError("Expected exactly one rating row per card")
    for slot in ("slot_a", "slot_b"):
        if sorted(int(row[slot]) for row in ratings) != list(range(1, 101)):
            raise ValueError(f"{slot}: expected a permutation of 1 to 100")
    for row in ratings:
        if any(row[k] not in history.ASPECTS and row[k] != "?" for k in ("A", "B")):
            raise ValueError(f"{row['id']}: invalid rating")

    codes = {"strict": {}, "A": {}, "B": {}}
    for domain, keys in ids.items():
        for mode in ("A", "B"):
            codes[mode][domain] = "".join(by_id[key][mode] for key in keys)
        codes["strict"][domain] = "".join(
            a if a == b else "?" for a, b in zip(codes["A"][domain], codes["B"][domain]))
    return years, codes


def comparison(scores, target):
    # The reference itself is one of the ties.
    return {"hits": target, "mean": mean(scores),
            "better": sum(s > target for s in scores), "equal": scores.count(target)}


def summarize(years, series):
    # Construct edges and turns inside each sequence, keeping unknowns in place.
    seqs = series.values()
    edges = Counter(pair for seq in seqs for pair in pairwise(seq) if "?" not in pair)
    repeats = sum(edges[c, c] for c in history.ASPECTS)
    changes = edges.total() - repeats
    shared = sum(n for pair, n in edges.items() if history.shared(*pair))
    rings = [sum(edges[pair] for pair in ring) for ring in history.LINKED]
    forward = sum(edges[pair] for pair in history.RINGS[0])
    direct, reverse, turns = history.present_steps(*seqs)

    known = [(year, int(code)) for name, seq in series.items()
             for year, code in zip(years[name], seq, strict=True) if code != "?"]
    shifts = [sum(history.predict(year, PERIOD, s) == code for year, code in known)
              for s in range(PERIOD)]
    return {
        "codes": " / ".join(seqs), "known": len(known),
        "missing": sum(seq.count("?") for seq in seqs),
        "adjacent": edges.total(), "skipped": sum(len(seq) - 1 for seq in seqs) - edges.total(),
        "repeats": repeats, "changes": changes, "shared": shared, "opposite": changes - shared,
        "+1": forward, "-1": sum(edges[b, a] for a, b in history.RINGS[0]),
        "turns": sum(seq[i:i + 7] in TURNS for seq in seqs for i in range(len(seq) - 6)),
        "present": {"changes": direct + reverse, "forward": direct, "reverse": reverse, "turns": turns},
        "rings_32": comparison(rings, forward),
        "calendar_86": {"shift": SHIFT, "constant_3": sum(code == 3 for _, code in known),
                        **comparison(shifts, shifts[SHIFT])},
    }


def synchrony(series):
    # Each domain redistributes all its known codes, including those outside the overlap.
    counts = {k: Counter(seq.replace("?", "")) for k, seq in series.items()}
    table = {}
    for a, b in combinations(series, 2):
        pairs = [(x, y) for x, y in zip(series[a], series[b], strict=True) if "?" not in (x, y)]
        left, right = counts[a], counts[b]
        same = sum(left[c] * right[c] for c in history.ASPECTS)
        expected = Fraction(len(pairs) * same, left.total() * right.total()) if pairs else Fraction(0)
        table[f"{a}/{b}"] = len(pairs), sum(x == y for x, y in pairs), expected
    table["total"] = tuple(map(sum, zip(*table.values())))
    return {key: {"compared": n, "matches": hits,
                  "expected_exact": str(expected), "expected": float(expected)}
            for key, (n, hits, expected) in table.items()}


def overlapping_eras(series):
    """Exploratory only. A match requires one era covering all known cards."""
    eras = {"612": set("612"), "234": set("234"), "456": set("456")}
    counts = {k: Counter(seq.replace("?", "")) for k, seq in series.items()}
    windows, expected, compatible = 0, Fraction(0), {}
    for i, column in enumerate(zip(*series.values(), strict=True)):
        known = {k: code for k, code in zip(series, column) if code != "?"}
        if len(known) < 3:
            continue
        windows += 1
        options = [key for key, era in eras.items() if set(known.values()) <= era]
        if options:
            compatible[1526 + i * 25] = options
        # For this window draw once per domain from its own known distribution.
        # Count a tuple just once even when two eras cover it.
        weighted = [counts[k].items() for k in known]
        hits = sum(prod(n for _, n in combo) for combo in product(*weighted)
                   if any({c for c, _ in combo} <= era for era in eras.values()))
        expected += Fraction(hits, prod(counts[k].total() for k in known))
    return {"windows": windows, "matches": len(compatible), "compatible": compatible,
            "expected_exact": str(expected), "expected": float(expected)}


def report(years, codes):
    out = {}
    for mode, series in codes.items():
        rows = {name: summarize(years, {name: seq}) for name, seq in series.items()}
        rows["total"] = summarize(years, series)
        out[mode] = {"series": rows, "synchrony": synchrony(series),
                     "exploratory_eras": overlapping_eras(series)}
    return out


if __name__ == "__main__":
    cards = {name: read_csv(RAW / f"{name}.csv", "id year title summary url") for name in DOMAINS}
    ratings = read_csv(HERE / "ratings.csv", "id slot_a slot_b A B")
    print(json.dumps(report(*read_codes(cards, ratings)), indent=2))
