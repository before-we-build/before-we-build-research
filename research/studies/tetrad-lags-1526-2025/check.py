"""Lag comparisons of the five archived series, using only the standard library."""

import argparse
import importlib.util
import json
from collections import Counter
from fractions import Fraction
from itertools import combinations, pairwise, permutations, product
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "tetrad-domains-1526-2025"
SPEC = importlib.util.spec_from_file_location("tetrad_domains", SOURCE / "check.py")
domains = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(domains)
MAX_LAG = 4


def read_data():
    cards = {name: domains.read_csv(domains.RAW / f"{name}.csv", "id year title summary url")
             for name in domains.DOMAINS}
    ratings = domains.read_csv(SOURCE / "ratings.csv", "id slot_a slot_b A B")
    years, codes = domains.read_codes(cards, ratings)
    return ({domains.DOMAINS[k]: v for k, v in years.items()},
            {mode: {domains.DOMAINS[k]: v for k, v in table.items()} for mode, table in codes.items()})


def edges(seq):
    """Keep the original 19 positions. None is missing, a repeated code is observable."""
    return [None if "?" in (x, y) else x + y for x, y in pairwise(seq)]


def changed(edge):
    return edge is not None and edge[0] != edge[1]


def compare(left, right, lag):
    """For each outcome retain zero-based positions of the earlier card or edge endpoint."""
    if len(left) != len(right) or not 0 <= lag < len(left):
        raise ValueError("Need equal lengths and a nonnegative lag smaller than the series")
    a, b = edges(left), edges(right)
    result = {k: [] for k in ("known", "same", "adjacent", "source_changes", "both",
                              "destination", "exact")}
    for i, (u, v) in enumerate(zip(left, right[lag:])):
        if "?" in (u, v):
            continue
        result["known"].append(i)
        if u == v:
            result["same"].append(i)
        if i == 0 or a[i - 1] is None or b[i + lag - 1] is None:
            continue
        result["adjacent"].append(i)
        if not changed(a[i - 1]):
            continue
        result["source_changes"].append(i)
        if not changed(b[i + lag - 1]):
            continue
        result["both"].append(i)
        if u == v:
            result["destination"].append(i)
            if a[i - 1] == b[i + lag - 1]:
                result["exact"].append(i)
    return result


def joint_support(left, right):
    """Upper bound for hits at a single offset, given the observed transition inventory."""
    a, b = (Counter(e for e in edges(seq) if changed(e)) for seq in (left, right))
    return dict(a & b)


def expected_rate(left, right):
    a, b = (Counter(s.replace("?", "")) for s in (left, right))
    if not a or not b:
        return Fraction(0)
    return Fraction(sum(n * b[k] for k, n in a.items()), a.total() * b.total())


def event(years, series, a, b, i, lag):
    def describe(key, end):
        return {"ids": [f"{key}{end:02d}", f"{key}{end+1:02d}"],
                "years": years[key][end-1:end+1], "change": series[key][end-1:end+1]}

    first, second = describe(a, i), describe(b, i + lag)
    return {"lag": lag, "first": first, "second": second,
            "start_gap": second["years"][0] - first["years"][0],
            "end_gap": second["years"][1] - first["years"][1]}


def by_year(years, series, limit):
    """Compare each cross-field pair of observed changes once by actual endpoint dates."""
    events = sorted((years[key][i], key, change)
                    for key, seq in series.items()
                    for i, change in enumerate(edges(seq), 1) if changed(change))
    bands = [dict(upper_years=25 * i, both=0, destination=0, exact=0) for i in range(limit+1)]
    for (start, a, u), (end, b, v) in combinations(events, 2):
        if a == b or end - start > 25 * limit:
            continue
        row = bands[(end - start + 24) // 25]
        row["both"] += 1
        row["destination"] += int(u[1] == v[1])
        row["exact"] += int(u == v)
    return bands


def analyze(years, series, limit=MAX_LAG):
    cells, matches = [], []
    totals = []
    size = len(next(iter(series.values())))
    for lag in range(size - 1):
        pairs = permutations(series, 2) if lag else combinations(series, 2)
        sums = Counter()
        for a, b in pairs:
            row = compare(series[a], series[b], lag)
            matches.extend(event(years, series, a, b, i, lag) for i in row["exact"])
            if lag > limit:
                continue
            counts = {k: len(v) for k, v in row.items()}
            if not lag:
                # At lag zero the order of the two fields is arbitrary.
                del counts["source_changes"]
            counts["expected_same"] = expected_rate(series[a], series[b]) * counts["known"]
            sums.update(counts)
            cells.append({"a": a, "b": b, "lag": lag, **counts,
                          "expected_same": float(counts["expected_same"]),
                          "arrivals": [event(years, series, a, b, i, lag)
                                       for i in row["destination"]]})
        if lag <= limit:
            totals.append({"lag": lag, **sums, "expected_same": float(sums["expected_same"])})
    first = {k: {c: years[k][s.index(c)] for c in sorted(set(s) - {"?"})}
             for k, s in series.items()}
    return {"totals": totals, "cells": cells, "exact_all_lags": matches,
            "by_year": by_year(years, series, limit), "first_observed": first,
            "support": {a + "/" + b: joint_support(series[a], series[b])
                        for a, b in combinations(series, 2)}}


def phase_table(left, right, limit):
    """Precompute both directions at every pair of offsets. Never create new edges."""
    def rotations(seq):
        original = edges(seq)
        return [[(i, e) for i, e in enumerate(original[j:] + original[:j]) if changed(e)]
                for j in range(len(original))]

    scores = {}
    a_rotations, b_rotations = rotations(left), rotations(right)
    for x, first in enumerate(a_rotations):
        for y, second in enumerate(b_rotations):
            exact = [0] * limit
            arrivals = [0] * limit
            cells = Counter()
            for (i, u), (j, v) in product(first, second):
                gap = j - i
                if 1 <= abs(gap) <= limit and u[1] == v[1]:
                    cells[gap] += 1
                    arrivals[abs(gap)-1] += 1
                    if u == v:
                        exact[abs(gap)-1] += 1
            scores[x, y] = (tuple(exact + arrivals), max(cells.values(), default=0))
    return scores


def reference(series, limit=MAX_LAG):
    """Enumerate all independent rotations, including the first field's offset."""
    n = len(next(iter(series.values()))) - 1
    if len(series) < 2 or not 1 <= limit < n or any(len(s) != n + 1 for s in series.values()):
        raise ValueError("Need equal series and a lag shorter than the edge sequence")
    tables = [(i, j, phase_table(a, b, limit))
              for (i, a), (j, b) in combinations(enumerate(series.values()), 2)]
    totals, peaks, cell_peaks, arrival_peaks = Counter(), Counter(), Counter(), Counter()
    for offsets in product(range(n), repeat=len(series)):
        rows = [table[offsets[i], offsets[j]] for i, j, table in tables]
        scores, maxima = zip(*rows)
        pooled = list(map(sum, zip(*scores)))
        totals[sum(pooled[:limit])] += 1
        peaks[max(pooled[:limit])] += 1
        arrival_peaks[max(pooled[limit:])] += 1
        cell_peaks[max(maxima)] += 1
    return {"rotations": totals.total(), "total_exact": dict(sorted(totals.items())),
            "max_pooled_exact": dict(sorted(peaks.items())),
            "max_pooled_destination": dict(sorted(arrival_peaks.items())),
            "max_directed_destination": dict(sorted(cell_peaks.items()))}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rotations", action="store_true", help="enumerate 19^5 strict edge rotations")
    args = parser.parse_args()
    dates, modes = read_data()
    report = {mode: analyze(dates, data) for mode, data in modes.items()}
    if args.rotations:
        report["reference"] = reference(modes["strict"])
    print(json.dumps(report, ensure_ascii=False, indent=2))
