"""Secondary ordered-cycle checks for one field of the 1526–2025 study."""

from collections import Counter
from itertools import accumulate, pairwise

START, SPLIT = 1526, 1776
RINGS = ("123456", "165432", "153", "135")


def leader(block):
    """Use all six categories even when testing a three-category cycle."""
    counts = Counter(block.replace("?", ""))
    peak = max(counts.values(), default=0)
    winners = [c for c, n in counts.items() if n == peak]
    return winners[0] if peak >= 2 and len(winners) == 1 else "?"


def opportunities(leaders, ring):
    """Count windows with len(ring) successive changes in any order.

    Each new change can end one window, even if windows overlap. A repeat
    neither opens a new window nor interrupts an existing chain of changes.
    """
    changes = windows = 0
    for a, b in pairwise(leaders):
        if a not in ring or b not in ring:
            changes = 0
        elif a != b:
            changes += 1
            if changes >= len(ring):
                windows += 1
    return windows


def leader_run(leaders, ring):
    """Find the most ordered changes, then longest duration, then earliest start.

    Count complete, non-overlapping turns separately within each maximal run.
    """
    successor = dict(zip(ring, ring[1:] + ring[0]))
    best = ""
    start = end = None
    changes = longest = total_turns = 0
    # A gap, an excluded code or an incorrect step ends the current run.
    # An incorrect step can still land on the start of another run.
    first = 0
    for i, code in enumerate(leaders + "?"):
        if i > first:
            previous = leaders[i - 1]
            if code == previous:
                continue
            if code == successor[previous]:
                changes += 1
                continue
            total_turns += changes // len(ring)
            if (changes, i - first) > (longest, len(best)):
                longest, best = changes, leaders[first:i]
                start, end = START + 10 * first, START + 10 * i - 1
        first = i if code in ring else i + 1
        changes = 0
    return dict(windows=opportunities(leaders, ring), changes=longest,
                turns=longest // len(ring), total_turns=total_turns,
                sequence=best, start=start, end=end)


def phase_scores(cards, ring, period):
    """Count hits for every integer phase by adding each card's matching interval."""
    # Prediction for residue r uses index floor(r * len(ring) / period).
    # Thus bin j begins at ceil(j * period / len(ring)).
    size = len(ring)
    bounds = [(j * period + size - 1) // size for j in range(size + 1)]
    bins = dict(zip(ring, pairwise(bounds)))
    delta = [0] * period
    for year, code in cards:
        lo, hi = bins[code]
        left = (lo - (year - START)) % period
        right = (hi - (year - START)) % period
        delta[left] += 1
        delta[right] -= 1
        if left > right:  # The interval wraps across phase zero.
            delta[0] += 1
    return list(accumulate(delta))


def fit(cards, ring):
    """Break ties by earliest period, earliest phase and lowest constant code."""
    if not cards:
        return dict(period=None, phase=None, constant=None)
    counts = Counter(code for _, code in cards)
    constant = min(counts, key=lambda c: (-counts[c], c))
    best = -1
    for period in range(40, 161):
        scores = phase_scores(cards, ring, period)
        hits = max(scores)
        if hits > best:
            best = hits
            model = dict(period=period, phase=scores.index(hits), constant=constant)
    return model


def score(cards, ring, model):
    period, phase = model["period"], model["phase"]
    hits = constant_hits = None
    if period is not None and cards:
        hits = sum(ring[(year - START + phase) % period * len(ring) // period] == code
                   for year, code in cards)
        constant_hits = sum(code == model["constant"] for _, code in cards)
    return dict(**model, n=len(cards), hits=hits, constant_hits=constant_hits)


def analyze(years, codes):
    """Return decade leaders and full, training and held-out scores for each ring."""
    if len(years) != 250 or len(codes) != 250 or set(codes) - set("123456?"):
        raise ValueError("Expected 250 dated cards with codes 1 through 6 or ?")
    if any(not isinstance(year, int) or (year - START) // 10 != i // 5
           for i, year in enumerate(years)):
        raise ValueError("Expected five cards per decade starting in 1526")
    leaders = "".join(leader(codes[i:i+5]) for i in range(0, len(codes), 5))
    rings = {}
    for ring in RINGS:
        cards = [(year, code) for year, code in zip(years, codes) if code in ring]
        train = [(y, c) for y, c in cards if y < SPLIT]
        test = [(y, c) for y, c in cards if y >= SPLIT]
        model = fit(train, ring)
        rings[ring] = {
            "leader_run": leader_run(leaders, ring),
            "all": score(cards, ring, fit(cards, ring)),
            "train": score(train, ring, model),
            "test": score(test, ring, model),
        }
    return {"leaders": leaders, "rings": rings}
