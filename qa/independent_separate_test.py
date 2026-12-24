"""Independent check of E60 and E61 (Idaté and Lakalei tested separately).

    python3 qa/independent_separate_test.py

Shares no code with src/47_addendum20_separate.py. It reads the same cognate sets and loan codes, and adds:
- a third similarity that uses no cognate detection: the mean normalised edit similarity of the recorded segments;
- lists by one collector only. Klamer (2002) and Dawson (2014) each collected several of the lists, so two lists can look
  alike because one person elicited and transcribed them.
Intervals are 95% percentile intervals from 10,000 resamplings of concepts (seed 20261224). Writes
qa/independent_separate_test.csv.
"""
import csv
import os
from collections import defaultdict

import numpy as np

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAK = "laka1255"
AS_PUBLISHED = (["mamb1306-Slete", "kema1243-kaila", "tuku1254"], ["tetu1245-suai", "habu1241", "waim1252", "midi1237", "naue1237"])
KLAMER = (["mamb1306", "kema1243", "tuku1254"], ["tetu1246"])
DESIGNS = [("as published", "idat1237", *AS_PUBLISHED), ("as published", "idat1237-cribas", *AS_PUBLISHED),
           ("Klamer lists only", "idat1237", *KLAMER)]


def read(path):
    with open(os.path.join(REPO, path), encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def edit_similarity(a, b):
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[-1] + 1, prev[j - 1] + (x != y)))
        prev = cur
    return 1 - prev[-1] / max(len(a), len(b))


def scorer(measure, loans):
    """Function (lect, lect, concept) -> similarity in [0, 1], or nan if either lect lacks the concept."""
    items = defaultdict(list)
    if measure == "edit":
        for r in read("data/d1/forms.csv"):
            if r["ID"] not in loans:
                items[r["Lect_ID"], r["Concept_ID"]].append([s for s in r["Segments"].split() if s not in "+_"])
    else:
        for r in read(f"results/cognates/d1_{measure}.csv"):
            if r["Form_ID"] not in loans:
                items[r["Lect_ID"], r["Concept_ID"]].append(r["Cognateset_ID"])

    def score(a, b, c):
        x, y = items.get((a, c)), items.get((b, c))
        if not x or not y:
            return np.nan
        if measure == "edit":
            return max(edit_similarity(p, q) for p in x for q in y)
        return float(not set(x).isdisjoint(y))
    return score


def main():
    loans = {r["ID"] for r in read("derived/audit/exclusions.csv") if r["Level"] == "form" and r["Code"].startswith("LOAN-")}
    concepts = [r["ID"] for r in read("data/d1/concepts.csv")]
    draws = np.random.default_rng(20261224).integers(len(concepts), size=(10000, len(concepts)))
    rows = []
    for measure in ("lexstat", "sca", "edit"):
        score = scorer(measure, loans)
        for design, idt, west, east in DESIGNS:
            pairs = [(LAK, idt)] + [(f, o) for f in (LAK, idt) for o in west + east]
            table = np.array([[score(a, b, c) for a, b in pairs] for c in concepts])
            point = np.nanmean(table, axis=0)
            boot = np.array([np.nanmean(table[d], axis=0) for d in draws])
            k = len(west + east)

            def lean(m):  # Lakalei's westward lean minus Idaté's
                one = [m[..., s:s + len(west)].mean(-1) - m[..., s + len(west):s + k].mean(-1) for s in (1, 1 + k)]
                return one[0] - one[1]
            lo, hi = np.percentile(lean(boot), [2.5, 97.5])
            nearest = max(range(1, 2 * k + 1), key=lambda i: point[i])
            rows.append(dict(measure=measure, lists=design, idate_list=idt, D=round(lean(point), 3), D_low=round(lo, 3), D_high=round(hi, 3),
                             D_excludes_0=bool(lo > 0 or hi < 0), pair_similarity=round(point[0], 3), next_best=round(point[nearest], 3),
                             next_best_pair=" ~ ".join(pairs[nearest]), pair_support=round(float((boot[:, 0] > boot[:, 1:].max(1)).mean()), 4)))
    with open(os.path.join(REPO, "qa", "independent_separate_test.csv"), "w", encoding="utf-8", newline="") as fh:
        out = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(rows)
    for r in rows:
        print(*r.values(), sep=" | ")


if __name__ == "__main__":
    main()
