"""Compare a rerun's principal estimates with the published ones, using the tolerances in REPLICATION.md.

    python3 qa/compare_tree_rerun.py RERUN/results/principal_estimates.csv OUT.csv
"""
import csv
import json
import os
import sys

REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


def rule(estimate):
    """(name, agreement test) for one estimate, from the table in REPLICATION.md."""
    if estimate.startswith(("AU p", "SOWH p")):
        return "same side of 0.05", lambda a, b: (a < 0.05) == (b < 0.05)
    if estimate.startswith("ln BF"):
        return "within 2", lambda a, b: abs(a - b) <= 2
    if "UFBoot with" in estimate:
        return "within 5 points", lambda a, b: abs(a - b) <= 5
    if "UFBoot" in estimate:
        return "within 5 points", lambda a, b: abs(a - b) <= 0.05
    if "MrBayes" in estimate or estimate.startswith("Posterior,"):
        return "within 0.05", lambda a, b: abs(a - b) <= 0.05
    return "identical", lambda a, b: a == b


def load(path):
    with open(path, encoding="utf-8") as f:
        return {(r["Section"], r["Estimate"]): r["Value"] for r in csv.DictReader(f)}


def main():
    published = load(os.path.join(REPO, "results", "principal_estimates.csv"))
    rerun = load(sys.argv[1])
    if published.keys() != rerun.keys():
        raise SystemExit(f"different estimates: {published.keys() ^ rerun.keys()}")
    outside = 0
    with open(sys.argv[2], "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["Section", "Estimate", "Published", "Rerun", "Tolerance", "Agrees"])
        for key, value in published.items():
            name, agrees = rule(key[1])
            ok = agrees(json.loads(value), json.loads(rerun[key]))
            outside += not ok
            w.writerow([*key, value, rerun[key], name, "yes" if ok else "no"])
    print(f"{len(published)} estimates, {outside} outside tolerance")


if __name__ == "__main__":
    main()
