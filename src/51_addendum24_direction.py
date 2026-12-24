"""Addendum 24 (24 December 2026): which way the words shared with Papuan languages went (E68).

    IQTREE=/path/to/iqtree2 python3 src/51_addendum24_direction.py [workers]

Rules are in PROTOCOL.md, Addendum 24, committed before this script was run. Needs IQ-TREE 2.3.6. Writes
e68_direction_sets.csv, e68_direction_trees.csv and e68_direction.json to results/literature/.
"""
import csv
import importlib
import json
import os
import random
import sys
import tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
e66 = importlib.import_module("49_addendum22_papuan")

SCHAPPER = ["moon", "meat", "sun", "good", "thousand", "cloud"]  # Schapper (2011), table 8.3, meanings in D1
MAIN = "with Central Timor"


def classify(kind, members):
    group = {r["ID"]: r["Group"] for r in e66.read("data", "d1", "lects.csv")}
    status = {r["Cognateset_ID"]: r["Status"] for r in e66.read("derived", "innovations", "cognate_set_status_r2.csv")}
    rows = []
    for s, k in kind.items():
        groups = {group[l] for l in members[s]}
        direction = ("Austronesian" if k == "widespread" or status.get(s) == "retention"
                     else "Papuan" if {"Bunak", "East Timor TAP"} <= groups else "undetermined")
        rows.append(dict(Cognateset_ID=s, Kind=k, Status=status.get(s, ""), Direction=direction,
                         Lakalei_or_Idate=bool(groups & {"Lakalei", "Idate"}), Bunaq="Bunak" in groups,
                         Mambae_or_Kemak=bool(groups & {"Mambae", "Kemak"}), Lects=" ".join(sorted(members[s]))))
    return rows


def write(name, rows):
    with open(os.path.join(e66.LIT, name), "w", newline="") as fh:
        w = csv.DictWriter(fh, list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def against(run, controls):
    v = sorted(r[MAIN] for r in controls)
    return dict(support=run[MAIN], sets_removed=run["sets_removed"], control_min=v[0],
                control_median=(v[9] + v[10]) / 2, control_max=v[-1], below_all_controls=run[MAIN] < v[0])


def main():
    chars, kind, members = e66.split_sets()
    rows = classify(kind, members)
    write("e68_direction_sets.csv", rows)
    known = [r for r in rows if r["Cognateset_ID"].rsplit("-", 1)[0] in SCHAPPER and r["Bunaq"] and r["Mambae_or_Kemak"]]
    lines = open(os.path.join(e66.RES, "total_evidence", "lex.phy")).read().splitlines()[1:]
    matrix = dict(l.split() for l in lines if l.strip())
    assert all(len(s) == len(chars) for s in matrix.values())
    size = [sum(s[j] == "1" for s in matrix.values()) for j in range(len(chars))]
    where = {s: j for j, s in enumerate(chars)}
    pool = [j for j, s in enumerate(chars) if s not in kind]
    drop = {"p_papuan": [where[r["Cognateset_ID"]] for r in rows if r["Direction"] == "Papuan"],
            "u_papuan_and_undetermined": [where[r["Cognateset_ID"]] for r in rows if r["Direction"] != "Austronesian"]}
    rng = random.Random(20261225)
    jobs = [("none", [])] + list(drop.items())
    for k, cols in drop.items():
        jobs += [(f"control_{k}_{i:02d}", e66.matched(cols, pool, size, rng)) for i in range(1, e66.CONTROLS + 1)]
    with tempfile.TemporaryDirectory() as wd, ThreadPoolExecutor(int(sys.argv[1]) if len(sys.argv) > 1 else 1) as ex:
        trees = list(ex.map(lambda j: e66.support(*j, matrix, wd), jobs))
    write("e68_direction_trees.csv", trees)
    by = {r["run"]: r for r in trees}
    out = dict(
        note="Exploratory (Addendum 24). Does not change the C1 decision.",
        sets=Counter(r["Direction"] for r in rows),
        sets_with_Lakalei_or_Idate=Counter(r["Direction"] for r in rows if r["Lakalei_or_Idate"]),
        schapper_check={r["Cognateset_ID"]: r["Direction"] for r in known},
        rule_reliable=all(r["Direction"] != "Papuan" for r in known),
        nothing_removed=by["none"][MAIN],
        runs={k: against(by[k], [r for r in trees if r["run"].startswith("control_" + k)]) for k in drop})
    with open(os.path.join(e66.LIT, "e68_direction.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
