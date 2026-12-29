"""Sensitivity of a pre-existing comparison to coding historical reconstruction."""
import argparse
import csv
import importlib.util
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent


def module(name):
    spec = importlib.util.spec_from_file_location("historical_" + name, HERE / (name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


reading = module("readings")
prior = reading.prior
DEFINITIONS = ("H", "P", "H_or_O", "H_in_P", "A", "B", "agreed_H", "unmixed", "unmixed_both",
               "P_keep_H", "P_no_GRC")


def recode(data, views, definition):
    """Keep every denominator and F label. Only the two science votes are replaced."""
    if definition not in DEFINITIONS:
        raise ValueError(definition)
    if definition == "P":
        return data
    cards, old = data
    votes = {**old, "P1": old["P1"].copy(), "P2": old["P2"].copy()}
    for key, card in cards.items():
        if card["field"] != "science":
            continue
        include = definition != "H_in_P" or 1 in (old["P1"][key], old["P2"][key])
        # Additional sensitivity analysis. Keep mixed cards in the denominator
        # but do not count their reconstruction, even with separate evidence.
        if definition in ("unmixed", "unmixed_both", "P_no_GRC"):
            include = not any(set("GRC").intersection(v[key] or {}) for v in views)
        if definition in ("P_keep_H", "P_no_GRC"):
            # Hold original P weights fixed to distinguish filtering from re-reading.
            if definition == "P_keep_H":
                include = any("H" in (v[key] or {}) for v in views)
            if not include:
                votes["P1"][key] = votes["P2"][key] = 0
            continue
        accepted = {"H", "O"} if definition == "H_or_O" else {"H"}
        a, b = [None if v[key] is None else int(include and bool(accepted.intersection(v[key])))
                for v in views]
        if definition == "A":
            b = a
        if definition == "B":
            a = b
        if definition == "agreed_H" and a != b:
            a = b = None
        if definition == "unmixed_both":
            a = b = None if a is None or b is None else int(a == b == 1)
        votes["P1"][key], votes["P2"][key] = a, b
    return cards, votes


def layers():
    old = prior.read_data()
    views = reading.annotations()
    return {name: recode(old, views, name) for name in DEFINITIONS}, views


def describe(data, views, sample):
    records, old = data["P"]
    keys = [k for k, v in records.items() if v["field"] == "science" and sample in ("all", v["sample"])]
    agreement = {tag: prior.agreement([tuple(None if view[k] is None else int(tag in view[k])
                                           for view in views) for k in keys]) for tag in reading.TAGS}
    before = {k for k in keys if 1 in (old["P1"][k], old["P2"][k])}
    after = {k for k in keys if any(v[k] and "H" in v[k] for v in views)}
    return dict(agreement=agreement, kept=sorted(before & after), lost=sorted(before-after),
                added=sorted(after-before), total=len(keys))


def stats(data, views, sample, trials):
    series = {key: prior.profiles(v, sample) for key, v in data.items()}
    p = series["H"]
    x, y = map(prior.changes, p)
    if any(v[1] != p[1] for v in series.values()):
        raise ValueError("The religious comparison must be identical for all science definitions")
    lags = [prior.compare(x, y, k, k in (1, 8)) for k in range(11)]
    readings = {mode: prior.primary(prior.profiles(data["H"], sample, mode)) for mode in prior.MODES[1:]}
    splits = {"early": prior.primary(p, range(25, 50)), "late": prior.primary(p, range(25))}
    for i in range(0, 50, 10):
        splits["omit"+str(prior.START+10*i)] = prior.primary(p, range(i, i+10))
    by_definition = {key: prior.compare(prior.changes(v[0]), y, 1, True) for key, v in series.items()}
    item = dict(codes=describe(data, views, sample), definitions=by_definition, lags=lags,
                readings=readings, splits=splits, leave_one=prior.leave_one(data["H"], sample, p),
                rises=[[prior.START+10*(i+1) for i, d in enumerate(a) if d is not None and d > 0]
                       for a in (x, y)])
    if trials:
        controls = prior.module("controls")
        checks = {str(size): controls.assess(x, y, trials=trials, block=size) for size in (3, 5, 7)}
        item["controls"] = checks
        item["paired"] = module("paired").assess(x, prior.changes(series["P"][0]), y, trials=trials)
        if sample == "new":
            item["stable"] = prior.tests_of_order(lags[1], splits, readings, checks["5"])
    return item


def report(trials=9999):
    data, views = layers()
    return {s: stats(data, views, s, trials) for s in prior.SAMPLES}


def write_table(stream, table):
    if table == "ratings":
        return reading.table(stream)
    data, _ = layers()
    writer = csv.writer(stream, lineterminator="\n")
    fields = list(prior.direction([], []))
    if table == "decades":
        writer.writerow(["sample", "definition", "start_year", "science_n", "past_share",
                         "religion_n", "future_share"])
    elif table == "lags":
        writer.writerow(["sample", "definition", "lag_years", "n", "eligible", "D", "magnitude_D",
                         *(side+"_"+name for side in ("forward", "reverse") for name in fields)])
    else:
        raise ValueError(table)
    for sample in prior.SAMPLES:
        for key, source in data.items():
            p = prior.profiles(source, sample)
            if table == "decades":
                for j, ((a, na), (b, nb)) in enumerate(zip(*p, strict=True)):
                    writer.writerow([sample, key, prior.START+10*j, na, None if a is None else a/prior.UNIT,
                                     nb, None if b is None else b/prior.UNIT])
            else:
                x, y = map(prior.changes, p)
                for k in range(11):
                    row = prior.compare(x, y, k)
                    writer.writerow([sample, key, k*10, row["n"], row["eligible"], row["D"], row["magnitude_D"],
                                     *(row[side][name] for side in ("forward", "reverse") for name in fields)])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--table", choices=("ratings", "decades", "lags"))
    option = parser.parse_args().table
    if option:
        write_table(sys.stdout, option)
    else:
        print(json.dumps(report(), allow_nan=False, indent=2))
