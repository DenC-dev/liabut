"""Addendum 25 (24 December 2026): a screen for Tetun loans in Lakalei and Idaté (E69).

    IQTREE=/path/to/iqtree2 python3 src/52_addendum25_tetun.py [workers]

Rules are in PROTOCOL.md, Addendum 25, committed before this script was run. Needs IQ-TREE 2.3.6 and lingpy. Writes
e69_tetun_screen.csv, e69_tetun_trees.csv and e69_tetun.json to results/literature/.
"""
import importlib
import json
import os
import random
import sys
import tempfile
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ned, sca_string  # noqa: E402

e66 = importlib.import_module("49_addendum22_papuan")
e67 = importlib.import_module("50_addendum23_regularity")
e68 = importlib.import_module("51_addendum24_direction")

NEAR = 0.20
DONORS = ["Tetun", "Mambae"]
TESTED = {"laka1255": "laka1255", "idat1237-cribas": "idat1237_cribas"}  # D1 list: tree name
CONTROL_LISTS = ["west2547-welaun", "kema1243-kaila", "tuku1254"]
MAIN = e68.MAIN


def screen():
    """One row per form of each screened list and donor, with the distance to the donor and to the nearest other list."""
    group = {r["ID"]: r["Group"] for r in e66.read("data", "d1", "lects.csv") if r["Role"] == "Timor AN"}
    words = defaultdict(list)
    for r in e66.read("data", "d1", "forms.csv"):
        toks = [t for t in r["Segments"].split() if t not in ("+", "_")]
        if r["Lect_ID"] in group and len(toks) >= 3:
            words[r["Concept_ID"]].append((r["Lect_ID"], r["Form"], sca_string(toks)))
    rows = []
    for concept, ws in words.items():
        for lect, form, s in ws:
            if lect not in [*TESTED, "idat1237", *CONTROL_LISTS]:
                continue
            for donor in DONORS:
                skip = {group[lect], donor, "Lakalei", "Idate", "Welaun"}
                d = [ned(s, x) for l, _, x in ws if group[l] == donor]
                other = [ned(s, x) for l, _, x in ws if group[l] not in skip]
                if d:
                    near = min(d) <= NEAR
                    rows.append(dict(Lect_ID=lect, Concept_ID=concept, Form=form, Donor=donor, Donor_distance=round(min(d), 3),
                                     Nearest_other=round(min(other), 3) if other else "", like=near,
                                     only=near and (not other or min(d) < min(other))))
    return pd.DataFrame(rows)


def mask(matrix, columns, concepts):
    """The matrix with the given concepts missing in each tree language."""
    out = dict(matrix)
    for taxon, cs in concepts.items():
        s = list(matrix[taxon])
        for c in cs:
            for j in columns[c]:
                s[j] = "?"
        out[taxon] = "".join(s)
    return out


def lr(sounds, drop_by_language):
    """E67 main ratio for some sounds, dropping words for the tested language only."""
    v, out = e67.votes(False), {}
    for x, drop in drop_by_language.items():
        total = 0.0
        for s in sounds:
            ref = e67.reference_counts(v, s, e67.CT, e67.TB, set())
            k, n = e67.target_counts(s, drop)[x]
            total += (e67.log_predictive([ref[l] for l in e67.TB], k, n) - e67.log_predictive([ref[l] for l in e67.CT], k, n))
        out[x] = dict(LR=round(float(np.exp(total)), 3), reading=e67.reading(np.exp(total)))
    return out


def h_words():
    """Informative *p words with h in Lakalei or in either Idaté list."""
    a = pd.read_csv(os.path.join(e66.LIT, "e58_etyma_audit.csv"))
    extra = pd.DataFrame(e67.A17.EXTRA_WORDS, columns=["target", "etymon", "group", "lect", "reflexes", "reflex_class", "source"])
    a = pd.concat([a, extra], ignore_index=True)
    a = a[(a.target == "p") & (a.group == "LI") & (a.reflexes == "h")]
    return {"Lakalei": set(a[a.lect.str.startswith(("laka", "Laka"))].etymon),
            "Idaté": set(a[a.lect.str.startswith(("idat", "Idat"))].etymon)}


def main():
    scr = screen()
    scr.to_csv(os.path.join(e66.LIT, "e69_tetun_screen.csv"), index=False)
    share = {l: {d: dict(words=len(g), like=int(g.like.sum()), only=int(g.only.sum()), only_share=round(float(g.only.mean()), 3))
                 for d, g in x.groupby("Donor")} for l, x in scr.groupby("Lect_ID")}
    tetun_only = {l: share[l]["Tetun"]["only_share"] for l in CONTROL_LISTS}

    chars = e66.read("results", "bayes", "characters.csv")
    columns = defaultdict(list)
    for j, r in enumerate(chars):
        columns[r["Concept_ID"]].append(j)
    lines = open(os.path.join(e66.RES, "total_evidence", "lex.phy")).read().splitlines()[1:]
    matrix = dict(l.split() for l in lines if l.strip())
    assert all(len(s) == len(chars) for s in matrix.values())
    has = {t: sorted(c for c, js in columns.items() if any(matrix[t][j] == "1" for j in js)) for t in TESTED.values()}
    rng, jobs, runs = random.Random(20261226), [("none", matrix)], []
    for donor in DONORS:
        for kind in ("only", "like"):
            hit = scr[(scr.Donor == donor) & scr[kind]]
            cs = {t: sorted(set(hit[hit.Lect_ID == l].Concept_ID) & set(has[t])) for l, t in TESTED.items()}
            name = f"{donor}-{kind}"
            runs.append((name, cs))
            jobs.append((name, mask(matrix, columns, cs)))
            jobs += [(f"control_{name}_{i:02d}", mask(matrix, columns, {t: rng.sample(has[t], len(c)) for t, c in cs.items()}))
                     for i in range(1, e66.CONTROLS + 1)]
    with tempfile.TemporaryDirectory() as wd, ThreadPoolExecutor(int(sys.argv[1]) if len(sys.argv) > 1 else 1) as ex:
        trees = list(ex.map(lambda j: e66.support(j[0], [], j[1], wd), jobs))
    for r in trees:
        del r["sets_removed"]
    e68.write("e69_tetun_trees.csv", trees)
    by, res = {r["run"]: r[MAIN] for r in trees}, {}
    for name, cs in runs:
        v = sorted(by[f"control_{name}_{i:02d}"] for i in range(1, e66.CONTROLS + 1))
        med = (v[9] + v[10]) / 2
        res[name] = dict(concepts_masked={t: len(c) for t, c in cs.items()}, support=by[name], control_min=v[0],
                         control_median=med, control_max=v[-1], from_median=round(by[name] - med, 1))
    t, m = res["Tetun-only"], res["Mambae-only"]
    hw = h_words()
    none = {"Lakalei": set(), "Idaté": set()}
    out = dict(
        note="Exploratory (Addendum 25). Does not change the C1 decision.", screen=share,
        control_passed=tetun_only["west2547-welaun"] == max(tetun_only.values()) and list(tetun_only.values()).count(max(tetun_only.values())) == 1,
        nothing_masked=by["none"], trees=res,
        tetun_loans_hide_link=t["support"] > t["control_max"] and abs(t["from_median"]) > abs(m["from_median"]),
        p_words_with_h={k: sorted(v) for k, v in hw.items()},
        ratio_g_without_h_words=lr(e67.SOUNDS, hw), ratio_h_without_ng=lr(["p", "b"], none), ratio_main=lr(e67.SOUNDS, none))
    with open(os.path.join(e66.LIT, "e69_tetun.json"), "w") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
