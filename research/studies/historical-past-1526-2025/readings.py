"""Masked reading lists for the scientific summaries and evidence validation."""
import argparse
from collections import Counter
import csv
import importlib.util
import json
from pathlib import Path
import random
import sys


HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parent / "science-religion-1526-2025"
SPEC = importlib.util.spec_from_file_location("science_religion", PREVIOUS / "check.py")
prior = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(prior)
SEEDS = {"A": 1526401, "B": 2025402}
TAGS = "HOGRC"


def science():
    return {k: v for k, v in prior.blind.cards().items() if v["field"] == "science"}


def guide():
    body = (HERE / "protocol.md").read_text(encoding="utf8")
    return body.split("## Инструкция для чтения\n", 1)[1].split("\n## Сравнение", 1)[0].strip()


def order(records, reading):
    keys = sorted(records)
    random.Random(SEEDS[reading]).shuffle(keys)
    return dict(enumerate(keys, 1))


def verify(records, slots, data):
    blocks = {f"{i+1}-{i+50}": range(i+1, i+51) for i in range(0, len(slots), 50)}
    if data.keys() != blocks.keys():
        raise ValueError(f"Check blocks: {data.keys() ^ blocks.keys()}")
    answers = {}
    for block, indices in blocks.items():
        answers.update({slots[i]: {} for i in indices})
        for name, tags in data[block].items():
            i = int(name)
            if str(i) != name or i not in indices:
                raise ValueError(f"Index {name} outside {block}")
            if tags is not None:
                if not isinstance(tags, dict) or not tags or tags.keys() - set(TAGS) or {"H", "O"} <= tags.keys():
                    raise ValueError(f"Invalid tags at slot {i}")
                for tag, text in tags.items():
                    if not isinstance(text, str) or not text.strip() or text not in records[slots[i]]["summary"]:
                        raise ValueError(f"Check quote at {i} for {tag}: {text}")
            answers[slots[i]] = tags
    return answers


def read(records, reading):
    data = json.loads((HERE / (reading+".json")).read_text(encoding="utf-8-sig"),
                      object_pairs_hook=prior.blind.unique)
    return verify(records, order(records, reading), data)


def annotations():
    records = science()
    return [read(records, key) for key in SEEDS]


def table(stream):
    records = science()
    views = annotations()
    _, old = prior.read_data()
    slots = [{v: k for k, v in order(records, key).items()} for key in SEEDS]
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(["id", "year", "sample", "P1", "P2", "slot_A", "slot_B",
                     *(tag+"_"+name for name in SEEDS for tag in TAGS)])
    for k, row in records.items():
        writer.writerow([k, row["year"], row["sample"], old["P1"][k], old["P2"][k],
                         *(s[k] for s in slots),
                         *(None if a[k] is None else int(t in a[k]) for a in views for t in TAGS)])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--show", choices=SEEDS)
    parser.add_argument("--verify", choices=SEEDS)
    parser.add_argument("--first", type=int, default=1)
    parser.add_argument("--last", type=int, default=400)
    args = parser.parse_args()
    if args.show:
        records = science()
        print(guide())
        for i, key in order(records, args.show).items():
            if args.first <= i <= args.last:
                print(i, records[key]["summary"])
    elif args.verify:
        results = read(science(), args.verify)
        print(len(results), Counter(t for v in results.values() if v for t in v))
    else:
        table(sys.stdout)
