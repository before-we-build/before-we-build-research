"""Lagged rises in distinct motifs of historical summaries, 1526–2025."""
import argparse
import csv
import importlib.util
import json
import math
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("aspect_periods", HERE.parent / "aspect-periods-1526-2025/check.py")
study = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(study)
FIELDS, ASPECTS = study.FIELDS, study.ASPECTS
ARCHIVE = study.archive
UNIT, START = ARCHIVE.UNIT, ARCHIVE.START
LABELS = tuple(f"{d}_{a}" for d in FIELDS for a in ASPECTS)
GROUPS = ("global", "focus", "philosophy", "religion")
EPS = 1e-12
LAGS = range(1, 11)
TRIALS, SEED = 1999, 15262025


def profiles(values, minimum=2):
    """Return exact shares in sixtieths and the denominators for each aspect."""
    blocks = np.asarray(values, dtype=float).reshape(5, 50, 5, 4)
    n = np.isfinite(blocks).sum(axis=2)
    counts = np.nansum(blocks, axis=2)
    shares = np.full_like(counts, np.nan)
    np.divide(counts*UNIT, n, where=n >= minimum, out=shares)
    return shares.transpose(0, 2, 1), n.transpose(0, 2, 1)


def input_flags(modes, key):
    if key == "agreed":
        return [study.agreed_flags(modes["A"][d], modes["B"][d]) for d in FIELDS]
    drop = {"no_shared": ARCHIVE.SHARED, "no_ranges": ARCHIVE.ART_RANGES}
    codes = ARCHIVE.mask(modes["strict"], drop[key]) if key in drop else modes[key]
    return [study.flags(codes[d]) for d in FIELDS]


def changes(p):
    return np.diff(p, axis=-1).reshape(len(LABELS), -1)


def stats(x, y, lag, details=False):
    """Align without wrapping. Both zero and negative changes count as no rise."""
    if len(x) != len(y) or not 0 <= lag < len(x):
        raise ValueError("Need equal lengths and a nonnegative lag shorter than the series")
    a, b = x[:len(x)-lag], y[lag:]
    keep = np.isfinite(a) & np.isfinite(b)
    a, b = a[keep], b[keep]
    n = len(a)
    ox, oy = a > 0, b > 0
    nx, ny, both = int(ox.sum()), int(oy.sum()), int((ox & oy).sum())
    up = both / nx if nx else None
    other = (ny-both) / (n-nx) if n > nx else None
    diff = up-other if up is not None and other is not None else None
    scale = nx*(n-nx)*ny*(n-ny)
    phi = (n*both - nx*ny)/math.sqrt(scale) if scale else None
    ok = n >= 10 and min(nx, n-nx, ny, n-ny) >= 3
    sa, sb = float(a.sum()), float(b.sum())
    den = (n*float(a@a)-sa*sa)*(n*float(b@b)-sb*sb)
    r = (n*float(a@b)-sa*sb)/math.sqrt(den) if den > 0 else None
    row = dict(n=n, nx=nx, ny=ny, both=both, after_rise=up, after_other=other,
               difference=diff, phi=phi, eligible=ok, score=math.sqrt(n)*phi if ok else None,
               magnitude_r=r)
    if details:
        row["events"] = [dict(x_start=START+10*(int(i)+1), y_start=START+10*(int(i)+lag+1),
                              dx=int(u), dy=int(v))
                         for i, u, v in zip(np.flatnonzero(keep), a, b, strict=True)]
    return row


def cell(delta, source, target, lag, details=False):
    return dict(source=source, target=target, lag=lag,
                **stats(delta[LABELS.index(source)], delta[LABELS.index(target)], lag, details))


def scan(delta, lags=LAGS, within=False):
    return [cell(delta, x, y, k) for x in LABELS for y in LABELS
            if x[-1] != y[-1] and (x[:2] == y[:2]) == within for k in lags]


def focus(rows):
    return [r for r in rows if r["source"] == "SC_P" and r["target"] in ("PH_F", "RE_F")]


def select(rows):
    valid = [r for r in rows if r["eligible"]]
    best = max((r["score"] for r in valid), default=None)
    top = [r for r in valid if abs(r["score"]-best) < EPS]
    return dict(total=len(rows), eligible=len(valid), peak=best, top=top)


def searches(rows):
    group = focus(rows)
    return dict(zip(GROUPS, (select(rows), select(group),
                              select([r for r in group if r["target"] == "PH_F"]),
                              select([r for r in group if r["target"] == "RE_F"])), strict=True))


def row_key(r):
    return r["source"], r["target"], r["lag"]


def shared_dates(delta, x, y, k):
    """Post hoc comparison using the same early and late dates in both directions."""
    a, b = delta[[LABELS.index(x), LABELS.index(y)]]
    available = np.isfinite(a) & np.isfinite(b)
    slots = np.flatnonzero(available[:len(a)-k] & available[k:])
    if not len(slots):
        return None
    return dict(forward=stats(a[slots], b[slots+k], 0), reverse=stats(b[slots], a[slots+k], 0))


def check_selected(groups, variants):
    keys = sorted({row_key(r) for v in groups.values() for r in v["top"]})
    delta = variants["strict"]
    return [dict(point=cell(delta, x, y, k, True), synchronous=cell(delta, x, y, 0),
                 reverse=cell(delta, y, x, k),
                 shared_dates=shared_dates(delta, x, y, k),
                 checks={name: cell(v, x, y, k) for name, v in variants.items() if name != "strict"})
            for x, y, k in keys]


def masks(p, modes):
    result = {"strict": changes(p)}
    strict = input_flags(modes, "strict")
    for n in (1, 3):
        result[f"min{n}"] = changes(profiles(strict, n)[0])
    for name in ("A", "B", "agreed", "no_shared", "no_ranges"):
        result[name] = changes(profiles(input_flags(modes, name))[0])
    for i in range(5):
        v = p.copy()
        v[:, :, i*10:i*10+10] = np.nan
        result[f"omit{START+i*100}"] = changes(v)
    return result


def compare_controls(p, selected, trials):
    engine = study.load_module("lag_controls", HERE / "controls.py")
    draws = engine.simulate(p, trials=trials, seed=SEED)
    result = {}
    for j, key in enumerate(GROUPS):
        group = {}
        peak = selected[key]["peak"]
        for name, samples in draws.items():
            if samples.shape != (trials, 4):
                raise ValueError("Expected a maximum for each group and trial")
            vals = samples[:, j]
            valid = vals[np.isfinite(vals)]
            hits = int((valid >= peak-EPS).sum()) if peak is not None else None
            rate = (hits+1)/(len(valid)+1) if hits is not None and len(valid) else None
            group[name] = dict(defined=len(valid), hits=hits, fraction=rate)
        probs = [entry["fraction"] for entry in group.values()]
        group["conservative"] = max(probs) if None not in probs else None
        result[key] = group
    return result


def transfer(p):
    early = searches(scan(changes(p[:, :, :25])))
    late = changes(p[:, :, 25:])
    for v in early.values():
        v["held"] = [cell(late, *row_key(r)) for r in v["top"]]
    return early


def main_profiles():
    _, modes = ARCHIVE.read_data()
    p, n = profiles(input_flags(modes, "strict"))
    return p, n, modes


def report(trials=TRIALS):
    p, n, modes = main_profiles()
    variants = masks(p, modes)
    delta = variants["strict"]
    cross = scan(delta)
    chosen = searches(cross)
    valid = [r for r in cross if r["eligible"]]
    totals = dict(directions=len({row_key(r)[:2] for r in valid}),
                  positive=sum(r["score"] > 0 for r in valid))
    within = scan(delta, within=True)
    coverage = {d: dict(known=int(n[i, 0].sum()), eligible=int(np.isfinite(p[i, 0]).sum()),
                        adjacent=int(np.isfinite(np.diff(p[i, 0])).sum()),
                        rises=[int((np.diff(row)>0).sum()) for row in p[i]])
                for i, d in enumerate(FIELDS)}
    pairs = {x+"-"+y: select([r for r in cross if r["source"][:2] == x and r["target"][:2] == y])
             for x in FIELDS for y in FIELDS if x != y}
    focus_checks = [dict(point=r, reverse=cell(delta, r["target"], r["source"], r["lag"]))
                    for r in focus(cross)]
    weak = scan(variants["min1"])
    tech = [r for r in weak if "TE" in (r["source"][:2], r["target"][:2])]
    early = transfer(p)
    leaders = {**chosen, "early_focus": early["focus"], "early_global": early["global"]}
    return dict(coverage=coverage, groups=chosen, totals=totals, pairs=pairs, focus_checks=focus_checks,
                within={d: select([r for r in within if r["source"][:2] == d]) for d in FIELDS},
                diagnostics=check_selected(leaders, variants), forward=early,
                relaxed_tech=select(tech), seed=SEED, trials=trials,
                controls=compare_controls(p, chosen, trials) if trials else {})


def write_table(stream):
    delta = changes(main_profiles()[0])
    rows = scan(delta, range(11)) + scan(delta, range(11), within=True)
    cols = ["source", "target", "lag_years", "n", "nx", "ny", "both", "after_rise",
            "after_other", "difference", "phi", "eligible", "score", "magnitude_r"]
    writer = csv.DictWriter(stream, fieldnames=cols, lineterminator="\n")
    writer.writeheader()
    for r in rows:
        r["lag_years"] = r.pop("lag")*10
        writer.writerow({k: f"{v:.9f}" if isinstance(v, float) else v for k, v in r.items()})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--table", action="store_true", help="Output all comparisons including zero lag")
    if parser.parse_args().table:
        write_table(sys.stdout)
    else:
        print(json.dumps(report(), ensure_ascii=True, allow_nan=False, indent=2))
