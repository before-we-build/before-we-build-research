"""Rater agreement for the Future-position study: sample size and analysis.

Standard library only, so the registered analysis can be rerun anywhere:

    python agreement.py simulate --output sample-size.csv
    python agreement.py analyze ratings.csv --interim   (after the first 50 interviews)
    python agreement.py analyze ratings.csv

ratings.csv has one row per interview and rater with the columns
interview, rater, position, insufficient, domain, worry.
"""

from __future__ import annotations

import argparse
import csv
import math
import os
import random
import sys
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations, product
from pathlib import Path
from statistics import NormalDist, mean, stdev
from typing import Callable, Mapping, Sequence

INTERVIEWS = 100
INTERIM_INTERVIEWS = 50
RATERS = 4
THRESHOLD = 2 / 3
FINAL_LEVEL = 0.95
INTERIM_LEVEL = 0.99

ALLOWED = {
    "position": ("1", "2", "3", "4"),
    "insufficient": ("0", "1"),
    "domain": ("work", "family", "home", "other", "none"),
    "worry": ("1", "2", "3", "4"),
}
COLUMNS = ("interview", "rater", *ALLOWED)
CONTRASTS = {
    "migraine H2 and H3: position 1 against the rest": {"1"},
    "ministry H1 and H2: positions 1 and 4 against 2 and 3": {"1", "4"},
}

DESIGNS = (*((size, RATERS) for size in (40, 60, 80, 100, 120, 200)), (INTERVIEWS, 3), (INTERVIEWS, 5))
TRUE_ALPHAS = (0.4, THRESHOLD, 0.8, 0.9)
# Position 1 is rare in the uneven cases because the migraine contrast depends on it.
PREVALENCES = {
    "even": (0.25, 0.25, 0.25, 0.25),
    "skewed": (0.1, 0.25, 0.5, 0.15),
    "dominant": (0.05, 0.15, 0.7, 0.1),
}
ERROR_MODELS = ("scattered", "hard-cases")

Units = Sequence[Sequence[str]]
Interval = tuple[float, float, float]
Distance = Callable[[str, str], float]


def nominal(first: str, second: str) -> float:
    return float(first != second)


def interval(first: str, second: str) -> float:
    return (int(first) - int(second)) ** 2


def _t_quantile(probability: float, df: int) -> float:
    """Student t quantile by the Cornish-Fisher expansion (accurate for df > 10)."""
    z = NormalDist().inv_cdf(probability)
    return z + (z**3 + z) / (4 * df) + (5 * z**5 + 16 * z**3 + 3 * z) / (96 * df**2)


def _disagreement(counts: Mapping[str, int], distance: Distance) -> float:
    return sum(counts[a] * counts[b] * distance(a, b) for a, b in combinations(counts, 2))


def krippendorff_alpha(units: Units, level: float = FINAL_LEVEL, distance: Distance = nominal) -> Interval:
    """Krippendorff's alpha with a delete-one-unit jackknife interval.

    Units with fewer than two ratings carry no agreement information and are
    skipped. Values are NaN where alpha is undefined, for example when every
    rating falls in one category.
    """
    patterns = Counter(tuple(sorted(Counter(filter(None, unit)).items())) for unit in units)
    terms = {}
    totals: Counter[str] = Counter()
    for pattern, frequency in sorted(patterns.items()):
        counts = dict(pattern)
        size = sum(counts.values())
        if size > 1:
            terms[pattern] = _disagreement(counts, distance) / (size - 1), counts, frequency
            totals.update({category: count * frequency for category, count in counts.items()})
    observed = sum(term * frequency for term, _, frequency in terms.values())

    def alpha(observed: float, counts: Mapping[str, int]) -> float:
        expected = _disagreement(counts, distance)
        return 1 - (sum(counts.values()) - 1) * observed / expected if expected else math.nan

    estimate = alpha(observed, totals)
    left_out: list[float] = []
    for term, counts, frequency in terms.values():
        rest = {category: total - counts.get(category, 0) for category, total in totals.items()}
        left_out += [alpha(observed - term, rest)] * frequency
    n = len(left_out)
    if n < 3 or any(map(math.isnan, (estimate, *left_out))):
        return estimate, math.nan, math.nan
    margin = _t_quantile((1 + level) / 2, n - 1) * stdev(left_out) * (n - 1) / math.sqrt(n)
    return estimate, estimate - margin, min(1.0, estimate + margin)


def decide(low: float, high: float) -> str:
    """NaN bounds compare as false, so an undefined interval is inconclusive."""
    if low >= THRESHOLD:
        return "sufficient"
    if high < THRESHOLD:
        return "insufficient"
    return "inconclusive"


def should_stop(units: Units) -> bool:
    return krippendorff_alpha(units, INTERIM_LEVEL)[2] < THRESHOLD


def _contrast(units: Units, positions: set[str]) -> list[list[str]]:
    return [[str(rating in positions) for rating in unit] for unit in units]


def _simulate_units(
    rng: random.Random, size: int, raters: int, alpha: float, prevalence: Sequence[float], model: str
) -> list[list[str]]:
    """Ratings whose expected chance-corrected agreement equals alpha.

    scattered: each rater independently sees the position or guesses.
    hard-cases: a share of interviews is clear to everybody, the rest are guesses.
    Raters are interchangeable in both, and both contrasts have the same alpha.
    """
    units = []
    for _ in range(size):
        guesses = rng.choices(ALLOWED["position"], prevalence, k=raters + 1)
        if model == "hard-cases":
            units.append([guesses[0]] * raters if rng.random() < alpha else guesses[1:])
        else:
            seen = math.sqrt(alpha)
            units.append([guesses[0] if rng.random() < seen else guess for guess in guesses[1:]])
    return units


def simulate_scenario(scenario: tuple[int, int, float, str, str, int]) -> dict[str, object]:
    size, raters, alpha, prevalence, model, repetitions = scenario
    rng = random.Random(repr(scenario))
    seen: Counter[str] = Counter()
    width = 0.0
    for _ in range(repetitions):
        units = _simulate_units(rng, size, raters, alpha, PREVALENCES[prevalence], model)
        _, low, high = krippendorff_alpha(units)
        seen["covered"] += low <= alpha <= high
        width += (high - low) / 2
        stopped = should_stop(units[: size // 2])
        seen["stopped"] += stopped
        outcome = "insufficient" if stopped else decide(low, high)
        seen[outcome] += 1
        if outcome == "sufficient":
            for name, positions in CONTRASTS.items():
                seen[name] += krippendorff_alpha(_contrast(units, positions))[1] >= THRESHOLD
    migraine, ministry = CONTRASTS
    shares = {
        "sufficient": "sufficient",
        "sufficient_for_migraine": migraine,
        "sufficient_for_ministry": ministry,
        "insufficient": "insufficient",
        "inconclusive": "inconclusive",
        "stopped_early": "stopped",
        "interval_coverage": "covered",
    }
    return {
        "interviews": size,
        "raters": raters,
        "true_alpha": round(alpha, 3),
        "prevalence": prevalence,
        "errors": model,
        **{column: round(seen[key] / repetitions, 4) for column, key in shares.items()},
        "mean_half_width": round(width / repetitions, 4),
    }


def simulate(output: Path, repetitions: int, workers: int) -> None:
    scenarios = [
        (*design, *values, repetitions)
        for design, *values in product(DESIGNS, TRUE_ALPHAS, PREVALENCES, ERROR_MODELS)
    ]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        rows = list(pool.map(simulate_scenario, scenarios, chunksize=2))
    with output.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(rows)} scenarios with {repetitions} repetitions written to {output}")


def read_ratings(path: Path) -> dict[str, dict[str, dict[str, str]]]:
    """Ratings as interview -> rater -> row. Incomplete or invalid data is an error."""
    interviews: dict[str, dict[str, dict[str, str]]] = defaultdict(dict)
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = [column for column in COLUMNS if column not in (reader.fieldnames or [])]
        if missing:
            raise ValueError(f"missing columns: {', '.join(missing)}")
        for line, row in enumerate(reader, start=2):
            interview, rater = row["interview"], row["rater"]
            if not interview or not rater:
                raise ValueError(f"line {line}: interview and rater are required")
            if rater in interviews[interview]:
                raise ValueError(f"line {line}: second rating of {interview} by {rater}")
            for column, allowed in ALLOWED.items():
                if row[column] not in allowed:
                    raise ValueError(f"line {line}: {column} must be one of {', '.join(allowed)}")
            interviews[interview][rater] = row
    raters = {rater for ratings in interviews.values() for rater in ratings}
    if len(raters) < 2:
        raise ValueError("at least two raters are required")
    for interview, ratings in interviews.items():
        absent = sorted(raters - ratings.keys())
        if absent:
            raise ValueError(f"{interview} has no rating by {', '.join(absent)}")
    return dict(interviews)


def _show(label: str, result: Interval) -> Interval:
    estimate, low, high = result
    if math.isnan(low):
        print(f"{label}: not estimable, too little variation")
    else:
        print(f"{label}: alpha {estimate:.3f}, 95% CI {low:.3f} to {high:.3f}")
    return result


def analyze(path: Path, interim: bool) -> None:
    interviews = read_ratings(path)
    raters = sorted(next(iter(interviews.values())))
    size = (len(interviews), len(raters))

    def column(name: str) -> list[list[str]]:
        return [[ratings[rater][name] for rater in raters] for ratings in interviews.values()]

    positions, worry = column("position"), column("worry")
    if interim:
        if size != (INTERIM_INTERVIEWS, RATERS):
            raise ValueError(f"the interim check needs {INTERIM_INTERVIEWS} interviews and {RATERS} raters")
        print("STOP: agreement is insufficient" if should_stop(positions) else "CONTINUE to the full sample")
        return

    print(f"{size[0]} interviews, {size[1]} raters")
    _, low, high = _show("PRIMARY position", krippendorff_alpha(positions))
    contrasts = {
        name: _show(f"CONTRAST {name}", krippendorff_alpha(_contrast(positions, chosen)))[1]
        for name, chosen in CONTRASTS.items()
    }
    reading = _show("READING CONTROL plan domain", krippendorff_alpha(column("domain")))[1] >= THRESHOLD
    judgment = _show("JUDGMENT CONTROL worry", krippendorff_alpha(worry, distance=interval))[1] >= THRESHOLD

    if size == (INTERVIEWS, RATERS):
        verdict = decide(low, high)
        if verdict == "sufficient" and not reading:
            verdict = "inconclusive"
        print(f"DECISION: {verdict}")
    elif size == (INTERIM_INTERVIEWS, RATERS) and should_stop(positions):
        verdict = "insufficient"
        print("DECISION: insufficient, stopped early")
    else:
        verdict = ""
        print(f"NO DECISION: the registered sample is {INTERVIEWS} interviews and {RATERS} raters")
    if verdict == "sufficient":
        for name, contrast_low in contrasts.items():
            print(f"  usable by these raters for {name}: {'yes' if contrast_low >= THRESHOLD else 'no'}")
    print(f"  reading control: {'passed' if reading else 'FAILED'}, judgment control: {'passed' if judgment else 'FAILED'}")

    print("\nSecondary")
    for position in ALLOWED["position"]:
        _show(f"  position {position} against the rest", krippendorff_alpha(_contrast(positions, {position})))
    for first, second in combinations(range(len(raters)), 2):
        pair = [[unit[first], unit[second]] for unit in positions]
        _show(f"  {raters[first]} and {raters[second]}", krippendorff_alpha(pair))
    flags = column("insufficient")
    undecided = [["?" if f == "1" else p for p, f in zip(*unit)] for unit in zip(positions, flags)]
    _show("  insufficient evidence as a fifth category", krippendorff_alpha(undecided))
    print(f"  ratings marked as insufficient evidence: {mean(f == '1' for unit in flags for f in unit):.1%}")
    levels = defaultdict(list)
    for unit in zip(positions, worry):
        for position, level in zip(*unit):
            levels[position].append(int(level))
    for position in ALLOWED["position"]:
        rated = levels[position]
        print(f"  position {position}: {len(rated)} ratings" + (f", mean worry {mean(rated):.2f}" if rated else ""))
    confused = Counter(
        tuple(sorted(pair)) for unit in positions for pair in combinations(unit, 2) if pair[0] != pair[1]
    )
    print("  disagreeing pairs: " + (", ".join(f"{a}/{b}: {n}" for (a, b), n in confused.most_common()) or "none"))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    plan = commands.add_parser("simulate", help="estimate how often each sample size gives each decision")
    plan.add_argument("--output", type=Path, required=True)
    plan.add_argument("--repetitions", type=int, default=2000)
    plan.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) // 2))
    study = commands.add_parser("analyze", help="run the registered analysis")
    study.add_argument("ratings", type=Path)
    study.add_argument("--interim", action="store_true", help="only report whether to stop after the first block")
    args = parser.parse_args()
    if args.command == "simulate":
        simulate(args.output, args.repetitions, args.workers)
        return 0
    try:
        analyze(args.ratings, args.interim)
    except (OSError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
