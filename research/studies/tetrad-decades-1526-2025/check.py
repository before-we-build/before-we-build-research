"""Descriptive decade comparisons and deterministic reference distributions."""

import csv
import json
import random
from collections import Counter
from itertools import pairwise, permutations, product
from math import lcm, sqrt
from pathlib import Path
from statistics import mean
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
RAW = HERE.parents[2] / "raw" / "general" / HERE.name
DOMAINS = {"PH": "philosophy", "RE": "religion", "AR": "art", "SC": "science", "TE": "technology"}
START, DECADES, SAMPLES = 1526, 50, 5
CODES = "123456"
RATINGS = frozenset(CODES + "?")
RINGS = {s: tuple(pairwise(s + s[0])) for s in (CODES, "153")}
LAGS, FOCUS = range(1, 11), (7, 8, 9)
MIN_PAIRS, TRIALS, SEED = 10, 1999, 15262025
# Supplementary exclusions identified after the first analysis. Never delete
# records or join over an empty decade. Mask both views of each shared event.
SHARED = frozenset("""
    SC004 TE005 SC037 PH036 SC042 PH042 SC054 PH053 PH054 RE054 TE057 RE058
    SC082 PH082 SC089 PH089 PH139 RE137 TE139 SC140 SC163 PH163
""".split())
ART_RANGES = frozenset("AR044 AR052 AR076 AR080 AR158".split())
# Integer units preserve exact zeros and ties for all five possible denominators.
UNIT = lcm(*range(1, SAMPLES + 1))


def read_csv(path, header):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != header.split():
            raise ValueError(f"{path}: expected {header}")
        rows = list(reader)
        for i, row in enumerate(rows, 1):
            if None in row or not all(v and v.strip() for v in row.values()):
                raise ValueError(f"{path}: missing or extra field at record {i}")
        return rows


def read_codes(cards, ratings):
    years = {}
    modes = {"strict": {}, "A": {}, "B": {}}
    ids = {d: [f"{d}{i+1:03d}" for i in range(DECADES * SAMPLES)] for d in DOMAINS}
    by_id = {r["id"]: r for r in ratings}
    if len(by_id) != len(ratings) or set(by_id) != {key for keys in ids.values() for key in keys}:
        raise ValueError("Expected one rating per card")
    for slot in ("slot_a", "slot_b"):
        if sorted(int(r[slot]) for r in ratings) != list(range(1, len(ratings) + 1)):
            raise ValueError(f"{slot}: expected a permutation of the card positions")
    for row in ratings:
        if any(row[k] not in RATINGS for k in ("A", "B")):
            raise ValueError(f"{row['id']}: invalid rating")
    for d, keys in ids.items():
        rows = sorted(cards[d], key=lambda r: r["id"])
        if [r["id"] for r in rows] != keys:
            raise ValueError(f"{d}: expected exactly {keys[0]} through {keys[-1]}")
        years[d] = [int(r["year"]) for r in rows]
        seen = set()
        for i, (r, year) in enumerate(zip(rows, years[d])):
            if (year - START) // 10 != i // SAMPLES or (i and year < years[d][i-1]):
                raise ValueError(f"{keys[i]}: {year} outside chronological window")
            if (year, r["title"]) in seen or not r["url"].startswith(("https://", "http://")):
                raise ValueError(f"{keys[i]}: duplicate item or invalid URL")
            seen.add((year, r["title"]))
        for mode in ("A", "B"):
            modes[mode][d] = "".join(by_id[key][mode] for key in keys)
        modes["strict"][d] = "".join(a if a == b else "?" for a, b in zip(modes["A"][d], modes["B"][d]))
    return years, modes


def read_data():
    cards = {d: read_csv(RAW / f"{name}.csv", "id year title summary url") for d, name in DOMAINS.items()}
    return read_codes(cards, read_csv(HERE / "ratings.csv", "id slot_a slot_b A B"))


def agreement(a, b):
    pairs = Counter(zip(a, b, strict=True))
    both = sum(n for (x, y), n in pairs.items() if "?" not in (x, y))
    same = sum(pairs[c, c] for c in CODES)
    return dict(n=len(a), both=both, same=same, disagree=both - same,
                only_a=sum(pairs[c, "?"] for c in CODES), only_b=sum(pairs["?", c] for c in CODES),
                neither=pairs["?", "?"])


class Decade(NamedTuple):
    counts: tuple
    profile: tuple | None
    leader: str | None


def decade(sample, threshold):
    counts = tuple(sample.count(c) for c in CODES)
    n, peak = sum(counts), max(counts)
    if n < threshold:
        return Decade(counts, None, None)
    leader = CODES[counts.index(peak)] if peak >= 2 and counts.count(peak) == 1 else None
    return Decade(counts, tuple(UNIT * x // n for x in counts), leader)


def differences(profiles):
    return [tuple(y - x for x, y in zip(a, b)) if a and b else None for a, b in pairwise(profiles)]


def centered(profiles):
    # Use each field's own mean across eligible decades, before any alignment.
    valid = [p for p in profiles if p]
    totals = list(map(sum, zip(*valid)))
    return [tuple(len(valid) * x - t for x, t in zip(p, totals)) if p else None for p in profiles]


def steps(sequences, weighted):
    """Accumulate ordered pairs inside each field, leaving every gap in place."""
    edges = Counter()
    for seq in sequences:
        for a, b in pairwise(seq):
            if not a or not b:
                continue
            if weighted:
                for x, u in zip(CODES, a):
                    for y, v in zip(CODES, b):
                        edges[x, y] += u * v
            else:
                edges[a, b] += 1

    def scale(count):
        return count / UNIT**2 if weighted else count

    repeats = sum(edges[c, c] for c in CODES)
    result = dict(adjacent=int(scale(edges.total())), repeats=scale(repeats),
                  changes=scale(edges.total() - repeats),
                  pairs=[[scale(edges[x, y]) for y in CODES] for x in CODES])
    for name, ring in RINGS.items():
        forward = sum(edges[x, y] for x, y in ring)
        reverse = sum(edges[y, x] for x, y in ring)
        result[name] = dict(forward=scale(forward), reverse=scale(reverse), net=scale(forward - reverse))
    return result


def summarize(dates, codes, blocks):
    values = [v for seq in blocks.values() for v in seq]
    known = [(year, c) for d in blocks for year, c in zip(dates[d], codes[d], strict=True) if c != "?"]
    hits = sum(1 + (year - START + 23) % 86 * 6 // 86 == int(c) for year, c in known)
    return {
        "known": len(known), "missing": len(values) * SAMPLES - len(known),
        "counts": list(map(sum, zip(*(v.counts for v in values)))),
        "eligible": sum(v.profile is not None for v in values),
        "leaders": sum(v.leader is not None for v in values),
        "calendar_86": dict(hits=hits, constant_3=sum(c == "3" for _, c in known)),
        "weighted": steps(([v.profile for v in seq] for seq in blocks.values()), True),
        "leader_steps": steps(([v.leader for v in seq] for seq in blocks.values()), False),
    }


def cosine(n, dot, left_norm2, right_norm2):
    if n < MIN_PAIRS or not left_norm2 or not right_norm2:
        return None
    return dot / sqrt(left_norm2 * right_norm2)


def terms(a, b):
    if not a or not b:
        return 0, 0, 0, 0
    return 1, sum(x*y for x, y in zip(a, b)), sum(x*x for x in a), sum(y*y for y in b)


def similarity(left, right, lag):
    """Concatenated cosine on complete aligned pairs only. Never wrap at either end."""
    if len(left) != len(right) or not 0 <= lag < len(left):
        raise ValueError("Need equal series and a nonnegative lag shorter than either series")
    sums = tuple(map(sum, zip(*(terms(a, b) for a, b in zip(left, right[lag:])))))
    return sums[0], cosine(*sums)


def leader_matches(left, right, lag):
    both = adjacent = 0
    arrivals = []
    for i, ((x, y), (u, v)) in enumerate(zip(pairwise(left), pairwise(right[lag:])), 1):
        if None in (x, y, u, v):
            continue
        adjacent += 1
        if x != y and u != v:
            both += 1
            if y == v:
                arrivals.append(dict(a_end=START + i*10, b_end=START + (i+lag)*10, a=x+y, b=u+v))
    return dict(adjacent=adjacent, both=both, destination=len(arrivals),
                exact=sum(r["a"] == r["b"] for r in arrivals), arrivals=arrivals)


def cell(a, b, lag, changes, levels, leaders):
    n, score = similarity(changes[a], changes[b], lag)
    m, level = similarity(levels[a], levels[b], lag)
    return dict(a=a, b=b, lag=lag, n=n, change=score, n_level=m, level=level,
                **leader_matches(leaders[a], leaders[b], lag))


def complete_mean(scores):
    return None if None in scores else mean(scores)


def focus_summary(rows):
    return dict(cells=rows, mean_change=complete_mean([r["change"] for r in rows]),
                mean_level=complete_mean([r["level"] for r in rows]))


def comparison(observed, scores):
    valid = [x for x in scores if x is not None]
    hits = sum(x >= observed for x in valid) if observed is not None else None
    return dict(observed=observed, trials=len(scores), defined=len(valid), at_least=hits,
                fraction=hits / len(valid) if valid and hits is not None else None,
                mean=mean(valid) if valid else None)


def phase_table(left, right, lags=LAGS):
    """Every independent pair of left rotations of already formed changes.

    At fixed relative rotation, the complete-pair cosine terms lie on one
    circular diagonal. Prefix sums over two copies give every cropped linear
    overlap of length n - lag, including rotations that move missing values.
    """
    n = len(left)
    if n != len(right) or any(not 0 <= lag < n for lag in lags):
        raise ValueError("Need equal series and lags shorter than either series")
    diagonals = []
    for offset in range(n):
        diagonal = [terms(row, right[(i + offset) % n]) for i, row in enumerate(left)]
        prefix = [(0, 0, 0, 0)]
        for count, dot, x, y in diagonal * 2:
            m, d, u, v = prefix[-1]
            prefix.append((m + count, d + dot, u + x, v + y))
        diagonals.append(prefix)
    table = {}
    for i, j in product(range(n), repeat=2):
        row = {}
        for lag in lags:
            prefix = diagonals[(j + lag - i) % n]
            m, d, x, y = prefix[i]
            count, dot, u, v = prefix[i + n - lag]
            row[lag] = cosine(count - m, dot - d, u - x, v - y)
        table[i, j] = row
    return table


def rotation_controls(changes, trials, rng):
    n = len(changes["SC"])
    # One phase per field per trial, reused for every direction and lag.
    rotations = [{d: rng.randrange(n) for d in changes} for _ in range(trials)]
    maxima = [None] * trials
    observed = None
    for a, b in permutations(changes, 2):
        table = phase_table(changes[a], changes[b])
        if (a, b) == ("SC", "PH"):
            means = {key: complete_mean([row[k] for k in FOCUS]) for key, row in table.items()}
            focus = comparison(means[0, 0], means.values())
        peaks = {key: max((x for x in row.values() if x is not None), default=None)
                 for key, row in table.items()}
        value = peaks[0, 0]
        if value is not None and (observed is None or value > observed):
            observed = value
        for i, offsets in enumerate(rotations):
            score = peaks[offsets[a], offsets[b]]
            if score is not None and (maxima[i] is None or score > maxima[i]):
                maxima[i] = score
    return {"focus": focus, "global": comparison(observed, maxima)}


def shuffle_controls(sequences, weighted, trials, rng):
    """Permute available values independently within fields, fixing gaps."""
    tables = []
    for seq in sequences.values():
        indices = [i for i, v in enumerate(seq) if v is not None]
        neighbors = [(i, i+1) for i, (x, y) in enumerate(pairwise(indices)) if y == x + 1]
        # Precompute the two net step weights for any ordered pair.
        values = [dict(zip(CODES, seq[i])) if weighted else Counter(seq[i]) for i in indices]
        scores = {}
        for i, a in enumerate(values):
            for j, b in enumerate(values):
                scores[i, j] = tuple(sum(a[x]*b[y] - a[y]*b[x] for x, y in ring)
                                     for ring in RINGS.values())
        tables.append((list(range(len(values))), neighbors, scores))

    result = {name: [] for name in RINGS}
    # First pass uses the unshuffled observations.
    for trial in range(trials + 1):
        first = second = 0
        for order, neighbors, scores in tables:
            if trial:
                rng.shuffle(order)
            for i, j in neighbors:
                one, two = scores[order[i], order[j]]
                first += one
                second += two
        for name, value in zip(RINGS, (first, second)):
            result[name].append(value / UNIT**2 if weighted else value)
    return {name: comparison(values[0], values[1:]) for name, values in result.items()}


def analyze(dates, codes, threshold=2, trials=0):
    blocks = {d: [decade(s[i:i+SAMPLES], threshold) for i in range(0, len(s), SAMPLES)]
              for d, s in codes.items()}
    profiles = {d: [v.profile for v in seq] for d, seq in blocks.items()}
    leaders = {d: [v.leader for v in seq] for d, seq in blocks.items()}
    changes = {d: differences(seq) for d, seq in profiles.items()}
    levels = {d: centered(seq) for d, seq in profiles.items()}
    series = {d: summarize(dates, codes, {d: seq}) for d, seq in blocks.items()}
    series["total"] = summarize(dates, codes, blocks)
    cells = {(a, b, k): cell(a, b, k, changes, levels, leaders)
             for a, b in permutations(blocks, 2) for k in LAGS}
    defined = [r for r in cells.values() if r["change"] is not None]
    best = max((r["change"] for r in defined), default=None)
    focus = {"forward": focus_summary([cells["SC", "PH", k] for k in FOCUS]),
             "reverse": focus_summary([cells["PH", "SC", k] for k in FOCUS]),
             "zero": cell("SC", "PH", 0, changes, levels, leaders)}
    result = dict(threshold=threshold, series=series, focus=focus, defined_cells=len(defined),
                  art_80=cells["AR", "PH", 8],
                  best=[r for r in defined if r["change"] == best])
    if trials:
        result["cells"] = list(cells.values())
        result["decades"] = {d: [dict(start=START + 10*i, counts=v.counts,
                                      eligible=v.profile is not None, leader=v.leader)
                                 for i, v in enumerate(seq)] for d, seq in blocks.items()}
        rng = random.Random(SEED)
        controls = rotation_controls(changes, trials, rng)
        controls["shuffle"] = {"weighted": shuffle_controls(profiles, True, trials, rng),
                               "leader_steps": shuffle_controls(leaders, False, trials, rng)}
        result["controls"] = dict(seed=SEED, **controls)
    return result


def mask(codes, drop):
    return {d: "".join("?" if f"{d}{i:03d}" in drop else code
                       for i, code in enumerate(s, 1)) for d, s in codes.items()}


def report(dates, modes, trials=TRIALS):
    a, b = modes["A"], modes["B"]
    stats = {d: agreement(a[d], b[d]) for d in dates}
    stats["total"] = agreement("".join(a[d] for d in dates), "".join(b[d] for d in dates))
    primary = analyze(dates, modes["strict"], trials=trials)
    controls = primary.pop("controls", {})
    output = {"agreement": stats, "strict": primary, "controls": controls}
    for key in ("A", "B"):
        output[key] = analyze(dates, modes[key])
    for k in (1, 3):
        output[f"strict_{k}"] = analyze(dates, modes["strict"], threshold=k)
    for key, drop in (("no_shared", SHARED), ("no_ranges", ART_RANGES)):
        output[key] = analyze(dates, mask(modes["strict"], drop))
    return output


if __name__ == "__main__":
    print(json.dumps(report(*read_data()), indent=2, allow_nan=False))
