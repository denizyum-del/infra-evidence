"""AXELVIQ Infra Evidence v1.0. Python 3.9+, standard library only."""
import argparse
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return obj


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=unique)


def score(pred):
    tasks = read(ROOT / "tasks.json")
    key = read(ROOT / "key.json")
    if not isinstance(pred, dict) or set(pred) != set(tasks) or set(key) != set(tasks):
        raise ValueError("Expected exactly the IDs in tasks.json")
    if any(v not in ("Y", "N", "U") for v in pred.values()):
        raise ValueError("Labels must be Y, N or U")
    groups, pairs = defaultdict(list), defaultdict(list)
    wrong, unsupported = [], []
    for i, task in tasks.items():
        expected = key[i]["label"]
        ok = pred[i] == expected
        groups[key[i]["group"]].append(ok)
        pairs[task["question"]].append(ok)
        if not ok:
            wrong.append(i)
            if expected == "U":
                unsupported.append(i)
    return dict(correct=len(tasks)-len(wrong), total=len(tasks),
                pairs_correct=sum(map(all, pairs.values())), pairs=len(pairs),
                by_group={g: [sum(v), len(v)] for g, v in groups.items()},
                wrong=wrong, unsupported=unsupported)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("predictions", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(score(read(args.predictions)), indent=2))
    except (OSError, ValueError) as err:
        parser.error(str(err))
