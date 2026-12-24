"""Addendum 22 (24 December 2026): what the sets shared with Papuan languages show (E66).

    IQTREE=/path/to/iqtree2 python3 src/49_addendum22_papuan.py [workers]

Needs IQ-TREE 2.3.6. Trees go to a temporary folder; e66_papuan_sets.csv and e66_papuan_sets.json to results/literature/.
"""
import csv
import json
import os
import random
import re
import subprocess
import sys
import tempfile
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(REPO, "results")
LIT = os.path.join(RES, "literature")
IQ = os.environ["IQTREE"]
FAR = {"Flores-Lembata", "Rote", "Meto", "Helong", "Wetar", "Babar", "Luangic-Kisaric"}
LI = ["idat1237_cribas", "laka1255"]
NCT = ["mamb1306_Slete", "kema1243_kaila", "tuku1254"]
CLADES = {"with Central Timor": LI + NCT + ["west2547_welaun"], "with Nuclear Central Timor": LI + NCT}
CONTROLS = 20


def read(*path):
    with open(os.path.join(REPO, *path)) as fh:
        return list(csv.DictReader(fh))


def split_sets():
    lects = {r["ID"]: r for r in read("data", "d1", "lects.csv")}
    flags = {r["Form_ID"]: r for r in read("results", "loans", "d1_flags.csv")}
    members = defaultdict(set)
    for r in read("results", "cognates", "d1_lexstat.csv"):
        f = flags[r["Form_ID"]]
        if "True" not in (f["L1_expert"], f["L3_indonesian"], f["L4_portuguese"]):  # the primary variant
            members[r["Cognateset_ID"]].add(r["Lect_ID"])
    chars = [r["Cognateset_ID"] for r in read("results", "bayes", "characters.csv")]
    kind = {}
    for s in chars:
        if any(lects[l]["Role"] == "TAP" for l in members[s]):
            kind[s] = "widespread" if any(lects[l]["Group"] in FAR for l in members[s]) else "local"
    return chars, kind, members


def matched(drop, pool, size, rng):
    pool = list(pool)
    out = []
    for j in drop:
        gap = min(abs(size[k] - size[j]) for k in pool)
        pick = rng.choice([k for k in pool if abs(size[k] - size[j]) == gap])
        pool.remove(pick)
        out.append(pick)
    return out


def support(name, drop, matrix, wd):
    drop = set(drop)
    n = len(next(iter(matrix.values())))
    keep = [j for j in range(n) if j not in drop]
    with open(os.path.join(wd, name + ".phy"), "w") as fh:
        fh.write(f"{len(matrix)} {len(keep)}\n")
        for taxon, s in matrix.items():
            fh.write(f"{taxon} {''.join(s[j] for j in keep)}\n")
    subprocess.run([IQ, "-T", "1", "-seed", "1234", "-redo", "-quiet", "-s", name + ".phy", "-m", "GTR2+FO+G4",
                    "-pre", name, "-B", "1000"], cwd=wd, check=True)
    txt = open(os.path.join(wd, name + ".splits.nex")).read()
    labels = {int(i): t for i, t in re.findall(r"\[(\d+)\]\s+'?([^'\n]+)'?", txt.split("TAXLABELS")[1].split(";")[0])}
    everyone = frozenset(labels.values())
    found = {}
    for line in txt.split("MATRIX")[1].split(";")[0].strip().splitlines():
        weight, ids = re.match(r"\s*([\d.]+)\s+([\d\s]+)", line).groups()
        side = frozenset(labels[int(i)] for i in ids.split())
        found[side] = found[everyone - side] = float(weight)
    return dict(run=name, sets_removed=len(drop), **{k: found.get(frozenset(v), 0.0) for k, v in CLADES.items()})


def main():
    chars, kind, members = split_sets()
    lines = open(os.path.join(RES, "total_evidence", "lex.phy")).read().splitlines()[1:]
    matrix = dict(l.split() for l in lines if l.strip())
    assert all(len(s) == len(chars) for s in matrix.values())
    size = [sum(s[j] == "1" for s in matrix.values()) for j in range(len(chars))]
    cols = {k: [j for j, s in enumerate(chars) if kind.get(s) == k] for k in ("local", "widespread")}
    pool = [j for j, s in enumerate(chars) if s not in kind]
    rng = random.Random(20261224)
    jobs = [("a_none", []), ("b_all_papuan_shared", cols["local"] + cols["widespread"]),
            ("c_local", cols["local"]), ("d_widespread", cols["widespread"])]
    for k in ("local", "widespread"):
        jobs += [(f"control_{k}_{i:02d}", matched(cols[k], pool, size, rng)) for i in range(1, CONTROLS + 1)]
    with tempfile.TemporaryDirectory() as wd:
        with ThreadPoolExecutor(int(sys.argv[1]) if len(sys.argv) > 1 else 1) as ex:
            rows = list(ex.map(lambda j: support(*j, matrix, wd), jobs))
    by = {r["run"]: r for r in rows}
    summary = dict(sets=dict(local=len(cols["local"]), widespread=len(cols["widespread"])),
                   runs={r["run"]: r for r in rows if not r["run"].startswith("control")}, controls={})
    for k, run in (("local", "c_local"), ("widespread", "d_widespread")):
        ctl = [r for r in rows if r["run"].startswith(f"control_{k}")]
        summary["controls"][k] = {
            c: dict(minimum=min(r[c] for r in ctl), median=sorted(r[c] for r in ctl)[CONTROLS // 2 - 1:CONTROLS // 2 + 1],
                    maximum=max(r[c] for r in ctl), below_observed=sum(r[c] < by[run][c] for r in ctl),
                    equal_to_observed=sum(r[c] == by[run][c] for r in ctl)) for c in CLADES}
        summary["controls"][k]["observed below all controls"] = all(
            by[run]["with Central Timor"] < r["with Central Timor"] for r in ctl)
    json.dump(summary, open(os.path.join(LIT, "e66_papuan_sets.json"), "w"), indent=1)
    with open(os.path.join(LIT, "e66_papuan_sets.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    with open(os.path.join(LIT, "e66_set_kinds.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["Cognateset_ID", "Kind", "Languages_in_matrix"])
        w.writerows([s, kind[s], size[j]] for j, s in enumerate(chars) if s in kind)
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
