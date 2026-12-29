"""Compare consecutive document codes with directed rings. Counts are descriptive."""

import csv
from collections import Counter
from itertools import pairwise, permutations
from pathlib import Path
from statistics import mean

WIDTH = {"UK": 25, "EU": 50}
ASPECTS = dict(zip("123456", ("NP", "EP", "NE", "FE", "NF", "PF")))


def shared(a, b):
    return len(set(ASPECTS[a]) & set(ASPECTS[b])) == 1


# Fix vertex 1 to remove rotations, retaining both directions and the closing edge.
RINGS = [tuple(pairwise(("1", *order, "1"))) for order in permutations("23456")]
LINKED = [ring for ring in RINGS if all(shared(a, b) for a, b in ring)]


def read_codes(stream):
    rows = {series: [] for series in WIDTH}
    for row in csv.DictReader(stream):
        series, year = row["series"], int(row["year"])
        a, b = row["A"], row["B"]
        if series not in rows or any(c not in ASPECTS and c != "?" for c in (a, b)):
            raise ValueError(f"Invalid series or codes at {year}: {series} {a} {b}")
        rows[series].append((year, a, b, a if a == b else "?"))

    codes, agreed = {}, []
    for series, width in WIDTH.items():
        ordered = sorted(rows[series])
        windows = [(year - 1526) // width for year, *_ in ordered]
        if windows != list(range(500 // width)):
            raise ValueError(f"{series}: need one document per {width}-year window, 1526-2025")
        years, a, b, strict = zip(*ordered)
        codes[series] = tuple("".join(column) for column in (a, b, strict))
        agreed.extend((y, int(code)) for y, code in zip(years, strict) if code != "?")
    return codes, sorted(agreed)


def summarize(*series):
    # Form edges before pooling, and before removing unknowns. Never bridge a gap.
    counts = Counter(edge for seq in series for edge in pairwise(seq) if "?" not in edge)
    repeats = sum(counts[a, a] for a in ASPECTS)
    changes = counts.total() - repeats
    common = sum(n for (a, b), n in counts.items() if shared(a, b))
    forward = sum(counts[edge] for edge in RINGS[0])  # 1234561
    result = {
        "codes": " / ".join(series),
        "known": sum(len(seq) - seq.count("?") for seq in series),
        "adjacent": counts.total(),
        "repeats": repeats,
        "changes": changes,
        "shared": common,
        "opposite": changes - common,
        "+1": forward,
        "-1": sum(counts[b, a] for a, b in RINGS[0]),
    }
    for rings in (RINGS, LINKED):
        scores = [sum(counts[edge] for edge in ring) for ring in rings]
        result[f"mean_{len(rings)}"] = mean(scores)
        result[f"at_least_forward_{len(rings)}"] = sum(score >= forward for score in scores)
    return result


def present_steps(*series):
    """Post hoc: only adjacent changes within {1, 5, 3}, without dropping other rows."""
    edges = Counter(a + b for seq in series for a, b in pairwise(seq))
    direct = sum(edges[pair] for pair in ("15", "53", "31"))
    reverse = sum(edges[pair] for pair in ("13", "35", "51"))
    turns = sum(seq[i:i+4] in ("1531", "5315", "3153")
                for seq in series for i in range(len(seq) - 3))
    return direct, reverse, turns


def predict(year, length, shift):
    return 1 + ((year - 1526 + shift) % length) * 6 // length


def phase_scores(early, late, length):
    """Select every shared UK/EU phase tied for the best early score."""
    scores = [sum(predict(y, length, s) == c for y, c in early) for s in range(length)]
    best = max(scores)
    later = [sum(predict(y, length, s) == c for y, c in late)
             for s, score in enumerate(scores) if score == best]
    return best, len(later), min(later), mean(later), max(later)


def constants(early, late):
    counts = Counter(c for _, c in early)
    best = max(counts.values(), default=0)
    return [(c, best, sum(code == c for _, code in late))
            for c in sorted(counts) if counts[c] == best]


def calendar_check(agreed):
    # Both periods were available when designing this exploratory retrospective split.
    early = [(y, c) for y, c in agreed if y <= 1775]
    late = [(y, c) for y, c in agreed if y >= 1776]
    print(f"\nUK+EU strict, retrospective: 1526-1775 n={len(early)}, 1776-2025 n={len(late)}")
    if not early or not late:
        print("Insufficient data to compare periods.")
        return
    print("years", "early_best", "tied_phases", "late_min", "late_mean", "late_max", sep="\t")
    for length in (*range(80, 91), 150, 300):
        print(length, *phase_scores(early, late, length), sep="\t")
    print("constant_code", "early_hits", "late_hits", sep="\t")
    for result in constants(early, late):
        print(*result, sep="\t")


def main():
    with Path(__file__).with_name("observations.csv").open(encoding="utf-8-sig", newline="") as f:
        codes, agreed = read_codes(f)
    print("coding", "series", *summarize(), sep="\t")
    for coding, uk, eu in zip(("A", "B", "strict"), codes["UK"], codes["EU"]):
        # Thin the calendar grid, including any unknown windows, for the 50-year check.
        for label, sequences in (
            ("UK", (uk,)), ("EU", (eu,)), ("UK+EU", (uk, eu)),
            ("UK[::2]", (uk[::2],)), ("UK[1::2]", (uk[1::2],)),
        ):
            print(coding, label, *summarize(*sequences).values(), sep="\t")
    print("\nPost hoc, strict: series, steps 1>5>3>1, reverse, complete turns")
    for label, column in codes.items():
        print(label, *present_steps(column[2]), sep="\t")
    calendar_check(agreed)


if __name__ == "__main__":
    main()
