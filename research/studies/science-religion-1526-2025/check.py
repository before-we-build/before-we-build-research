"""Compare changes in two motif shares on the same calendar dates in both directions."""
from collections import Counter
import argparse
import csv
import importlib.util
import json
import math
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent


def module(name):
    spec = importlib.util.spec_from_file_location("sr_" + name, HERE / (name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


blind = module("blind")
START = blind.START
UNIT = 2 * math.lcm(*range(1, 9))
SAMPLES = ("new", "old", "all")
MODES = ("mean", "11", "22", "12", "21", "agree")


def read_data():
    cards = blind.cards()
    labels = {key: blind.labels(cards, key) for key in blind.SEEDS}
    return cards, labels


def agreement(rows):
    counts = Counter((a, b) for a, b in rows if a is not None and b is not None)
    yes, no = counts[1, 1], counts[0, 0]
    one, two = counts[1, 0], counts[0, 1]
    n = counts.total()
    return dict(n=n, missing=len(rows)-n, both=yes, first_only=one, second_only=two, neither=no,
                agreement=(yes+no)/n if n else None,
                positive=2*yes/(2*yes+one+two) if yes+one+two else None)


def evidence(data, sample):
    cards, annotations = data
    return {field+"_"+motif: agreement([
        (annotations[motif+"1"][key], annotations[motif+"2"][key])
        for key, card in cards.items()
        if field == card["field"] and sample in ("all", card["sample"])])
        for field in ("science", "religion") for motif in "PF"}


def votes(a, b, mode, field):
    """Return twice the card's score, or None for an unavailable card."""
    if mode in ("mean", "agree"):
        if a is None or b is None or (mode == "agree" and a != b):
            return None
        return a+b
    if mode not in MODES:
        raise ValueError(mode)
    value = (a, b)[int(mode[field])-1]
    return None if value is None else 2*value


def profiles(data, sample, mode="mean"):
    if sample not in SAMPLES:
        raise ValueError(sample)
    cards, annotations = data
    result = []
    for index, (field, motif) in enumerate((("science", "P"), ("religion", "F"))):
        series = [[] for _ in range(50)]
        for key, card in cards.items():
            if field != card["field"] or sample not in ("all", card["sample"]):
                continue
            score = votes(annotations[motif+"1"][key], annotations[motif+"2"][key], mode, index)
            if score is not None:
                series[card["slot"]].append(score)
        result.append([(sum(v)*UNIT//(2*len(v)) if len(v) >= 2 else None, len(v)) for v in series])
    return result


def changes(series, exclude=()):
    values = [None if i in exclude else p for i, (p, n) in enumerate(series)]
    return [None if a is None or b is None else b-a for a, b in zip(values, values[1:])]


def subtract(a, b):
    return None if a is None or b is None else a-b


def direction(x, y):
    n = len(x)
    nx, ny = sum(a > 0 for a in x), sum(b > 0 for b in y)
    both = sum(a > 0 and b > 0 for a, b in zip(x, y, strict=True))
    up = both/nx if nx else None
    other = (ny-both)/(n-nx) if nx < n else None
    scale = nx*(n-nx)*ny*(n-ny)
    phi = (n*both - nx*ny)/math.sqrt(scale) if scale else None
    sx, sy = sum(x), sum(y)
    den = (n*sum(a*a for a in x)-sx*sx)*(n*sum(b*b for b in y)-sy*sy)
    r = (n*sum(a*b for a, b in zip(x, y))-sx*sy)/math.sqrt(den) if den else None
    return dict(nx=nx, ny=ny, both=both, after_rise=up, after_other=other,
                difference=subtract(up, other), phi=phi, magnitude=r)


def compare(x, y, k=1, details=False):
    """Aligned change rows retain their original positions even when a date is missing."""
    if len(x) != len(y) or not 0 <= k < len(x):
        raise ValueError("Expected equally long series and an in-range nonnegative delay")
    slots = [i for i in range(len(x)-k) if None not in (x[i], y[i], x[i+k], y[i+k])]
    f = direction([x[i] for i in slots], [y[i+k] for i in slots])
    r = direction([y[i] for i in slots], [x[i+k] for i in slots])
    n = len(slots)
    ok = n >= 10 and all(min(a["nx"], a["ny"], n-a["nx"], n-a["ny"]) >= 3 for a in (f, r))
    out = dict(lag_years=k*10, n=n, forward=f, reverse=r, eligible=ok,
               D=subtract(f["phi"], r["phi"]), magnitude_D=subtract(f["magnitude"], r["magnitude"]))
    if details:
        out["joint"] = {key: [[START+(i+1)*10, START+(i+k+1)*10] for i in slots
                              if a[i] > 0 and b[i+k] > 0]
                        for key, a, b in (("forward", x, y), ("reverse", y, x))}
    return out


def primary(p, exclude=()):
    return compare(*(changes(series, exclude) for series in p))


def leave_one(data, sample, p):
    """Supplement to the protocol: remove one eligible card, keeping the other dates fixed."""
    cards, annotations = data
    baseline = primary(p)["D"]
    results = {}
    for key, row in cards.items():
        if sample not in ("all", row["sample"]):
            continue
        field, motif = (0, "P") if row["field"] == "science" else (1, "F")
        v = votes(annotations[motif+"1"][key], annotations[motif+"2"][key], "mean", field)
        i = row["slot"]
        share, n = p[field][i]
        if v is None or share is None:
            continue
        value = (share*n - v*UNIT//2)//(n-1) if n > 2 else None
        altered = [line.copy() for line in p]
        altered[field][i] = (value, n-1)
        results[key] = primary(altered)
    valid = {k: v["D"] for k, v in results.items() if v["eligible"]}
    return dict(removed=len(results), eligible=len(valid),
                minimum=min(valid.values(), default=None), maximum=max(valid.values(), default=None),
                flips=[k for k, d in valid.items() if baseline is not None and d*baseline < 0])


def tests_of_order(point, splits, readings, controls):
    d = point["D"]
    if not point["eligible"] or d is None or d == 0:
        return False
    leading = "forward" if d > 0 else "reverse"
    boot, rate = controls["bootstrap"], controls["rotations"]["fraction"]
    return (point[leading]["phi"] > 0 and boot["defined"] > 0
            and (boot["lo"] > 0 if d > 0 else boot["hi"] < 0)
            and rate is not None and rate <= .05
            and all(v["eligible"] and v["D"]*d > 0
                    for v in [*splits.values(), readings["11"], readings["22"]]))


def sample_overlap(data):
    """Exploratory check after seeing the estimates: do the samples capture the same rises?"""
    sets = {name: profiles(data, name) for name in ("new", "old")}
    overlap = {}
    for index, label in enumerate(("science_P", "religion_F")):
        a, b = (changes(rows[index]) for rows in sets.values())
        common = [i for i, (x, y) in enumerate(zip(a, b, strict=True)) if None not in (x, y)]
        overlap[label] = dict(observed=len(common), new=sum(a[i] > 0 for i in common),
                              old=sum(b[i] > 0 for i in common),
                              shared=[START+10*(i+1) for i in common if a[i] > 0 and b[i] > 0])
    return dict(overlap=overlap, mixed={x+"_science_"+y+"_religion": primary((sets[x][0], sets[y][1]))
                                        for x, y in (("new", "old"), ("old", "new"))})


def report(trials=9999):
    data = read_data()
    result = {}
    if trials:
        controls = module("controls")
    for sample in SAMPLES:
        p = profiles(data, sample)
        x, y = map(changes, p)
        search = [compare(x, y, k, k in (1, 8)) for k in range(11)]
        readings = {mode: primary(profiles(data, sample, mode)) for mode in MODES[1:]}
        splits = {"early": primary(p, range(25, 50)), "late": primary(p, range(25))}
        for i in range(0, 50, 10):
            splits["omit"+str(START+10*i)] = primary(p, range(i, i+10))
        item = dict(evidence=evidence(data, sample), lags=search, readings=readings, splits=splits,
                    leave_one=leave_one(data, sample, p),
                    rises=[sum(v is not None and v > 0 for v in a) for a in (x, y)])
        if trials:
            checks = {str(size): controls.assess(x, y, trials=trials, block=size) for size in (3, 5, 7)}
            item["controls"] = checks
            if sample == "new":
                item["stable"] = tests_of_order(search[1], splits, readings, checks["5"])
        result[sample] = item
    result["all"]["exploratory"] = sample_overlap(data)
    return result


def write_table(stream, decades=False):
    data = read_data()
    writer = csv.writer(stream, lineterminator="\n")
    fields = list(direction([], []))
    if decades:
        writer.writerow(["sample", "mode", "start_year", "science_n", "past_share", "religion_n", "future_share"])
    else:
        writer.writerow(["sample", "mode", "lag_years", "n", "eligible", "D", "magnitude_D",
                         *(side+"_"+name for side in ("forward", "reverse") for name in fields)])
    for sample in SAMPLES:
        for mode in MODES:
            p = profiles(data, sample, mode)
            if decades:
                for j, ((a, na), (b, nb)) in enumerate(zip(*p, strict=True)):
                    writer.writerow([sample, mode, START+10*j, na, None if a is None else a/UNIT,
                                     nb, None if b is None else b/UNIT])
            else:
                x, y = map(changes, p)
                for k in range(11):
                    row = compare(x, y, k)
                    writer.writerow([sample, mode, k*10, row["n"], row["eligible"], row["D"], row["magnitude_D"],
                                     *(row[side][key] for side in ("forward", "reverse") for key in fields)])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--table", choices=("decades", "lags"))
    option = parser.parse_args().table
    if option:
        write_table(sys.stdout, option == "decades")
    else:
        print(json.dumps(report(), ensure_ascii=True, allow_nan=False, indent=2))
