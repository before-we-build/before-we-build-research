"""Recreate the four shuffled reading lists and verify annotations against the cards."""
import argparse
from collections import Counter
import csv
import json
from pathlib import Path
import random
import sys

HERE = Path(__file__).resolve().parent
RAW = HERE.parents[2] / "raw" / "general"
START = 1526
SEEDS = {"P1": 152601, "P2": 152602, "F1": 202501, "F2": 202502}
MATERIAL = (("tetrad-decades-1526-2025", "SC", "RE", 5), (HERE.name, "NS", "NR", 3))


def cards():
    result = {}
    titles, summaries = set(), set()
    for folder, science, religion, quota in MATERIAL:
        for field, prefix in (("science", science), ("religion", religion)):
            path = RAW / folder / (field + ".csv")
            with path.open(encoding="utf-8-sig", newline="") as f:
                reader = csv.DictReader(f)
                if reader.fieldnames != "id year title summary url".split():
                    raise ValueError(f"Unexpected columns in {path}")
                counts = Counter()
                for i, r in enumerate(reader, 1):
                    if None in r or not all(v and v.strip() for v in r.values()):
                        raise ValueError(f"Malformed {path} row {i}")
                    key = r["id"]
                    year = int(r["year"])
                    slot = (year - START) // 10
                    if key != f"{prefix}{i:03}" or slot != (i-1)//quota:
                        raise ValueError(f"Unexpected id or decade at {path} row {i}")
                    if r["summary"] in summaries or r["title"] in titles:
                        raise ValueError(f"Duplicated title or summary at {key}")
                    if not r["url"].startswith(("https://", "http://")):
                        raise ValueError(f"Missing source at {key}")
                    counts[slot] += 1
                    titles.add(r["title"])
                    summaries.add(r["summary"])
                    result[key] = dict(r, slot=slot, field=field, sample="new" if quota == 3 else "old")
                if counts != Counter({j: quota for j in range(50)}):
                    raise ValueError(f"Wrong decade counts in {path}")
    return result


def shuffled(records, reading):
    keys = sorted(records)
    random.Random(SEEDS[reading]).shuffle(keys)
    return dict(enumerate(keys, 1))


def guide(reading):
    term = "Прошлое" if reading.startswith("P") else "Будущее"
    lines = (HERE / "protocol.md").read_text(encoding="utf-8").splitlines()
    rule, = [line for line in lines if line.startswith("- **" + term + ".**")]
    return (rule[2:] + "\nСтавь 1 при явном признаке, 0 при его отсутствии в содержательном пересказе, "
            "? при недостатке текста для оценки. При 1 сохрани короткий дословный фрагмент из пересказа. "
            "Используй только то, что сказано в данном тексте.")


def unique(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError(f"Duplicate key {key}")
        result[key] = value
    return result


def labels(records, reading):
    path = HERE / (reading + ".json")
    data = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)
    order = shuffled(records, reading)
    return validate(data, records, order)


def validate(data, records, order):
    """Each signed-off block lists positives verbatim and unknowns as JSON null."""
    blocks = {f"{i+1}-{i+80}": range(i+1, i+81) for i in range(0, len(records), 80)}
    if data.keys() != blocks.keys():
        raise ValueError(f"Check review ranges: {data.keys() ^ blocks.keys()}")
    result = {}
    for block, slots in blocks.items():
        result.update({order[i]: 0 for i in slots})
        for key, quote in data[block].items():
            slot = int(key)
            if str(slot) != key or slot not in slots:
                raise ValueError(f"Bad index {key} in {block}")
            if quote is None:
                result[order[slot]] = None
            elif isinstance(quote, str) and quote.strip() and quote in records[order[slot]]["summary"]:
                result[order[slot]] = 1
            else:
                raise ValueError(f"Evidence missing from slot {slot}: {quote}")
    return result


def write_table(stream):
    records = cards()
    orders = {k: {key: i for i, key in shuffled(records, k).items()} for k in SEEDS}
    scores = {k: labels(records, k) for k in SEEDS}
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(["id", "year", "sample", "field", *SEEDS, *("slot_"+k for k in SEEDS)])
    for key, r in records.items():
        writer.writerow([key, r["year"], r["sample"], r["field"],
                         *(scores[k][key] for k in SEEDS), *(orders[k][key] for k in SEEDS)])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--show", choices=SEEDS)
    parser.add_argument("--verify", choices=SEEDS)
    parser.add_argument("--first", type=int, default=1)
    parser.add_argument("--last", type=int, default=800)
    args = parser.parse_args()
    if args.show:
        records = cards()
        print(guide(args.show))
        for i, key in shuffled(records, args.show).items():
            if args.first <= i <= args.last:
                print(i, records[key]["summary"])
    elif args.verify:
        print(Counter(labels(cards(), args.verify).values()))
    else:
        write_table(sys.stdout)
