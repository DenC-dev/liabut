"""Addendum 20: Idaté and Lakalei tested separately (E60 affiliation, E61 pairing).

    python3 src/47_addendum20_separate.py

Rules are in PROTOCOL.md, Addendum 20, committed before this script was run. Writes results/literature/e60_e61_separate.json.
"""
import csv
import json
import os
from collections import defaultdict

import numpy as np

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAK, IDT = "laka1255", ["idat1237", "idat1237-cribas"]
WEST = ["mamb1306-Slete", "kema1243-kaila", "tuku1254"]
EAST = ["tetu1245-suai", "habu1241", "waim1252", "midi1237", "naue1237"]
LECTS = [LAK] + IDT + WEST + EAST
N = 10000


def read(path, **kw):
    with open(os.path.join(REPO, path), encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh, **kw))


def stable_concepts():
    lj = {r["CONCEPTICON_ID"] for r in read("data/screen/leipzig_jakarta_tadmor2009.tsv", delimiter="\t")}
    return {r["ID"] for r in read("data/d1/concepts.csv") if r["Concepticon_ID"].split(".")[0] in lj}


def matrices(coding, concepts):
    """shared[i, j, c] and both[i, j, c] for every pair of lects and concept."""
    loans = {r["ID"] for r in read("derived/audit/exclusions.csv") if r["Level"] == "form" and r["Code"].startswith("LOAN-")}
    sets = defaultdict(set)
    for r in read(f"results/cognates/d1_{coding}.csv"):
        if r["Lect_ID"] in LECTS and r["Form_ID"] not in loans:
            sets[r["Lect_ID"], r["Concept_ID"]].add(r["Cognateset_ID"])
    n = len(LECTS)
    shared, both = np.zeros((n, n, len(concepts))), np.zeros((n, n, len(concepts)))
    for i, a in enumerate(LECTS):
        for j, b in enumerate(LECTS):
            for k, c in enumerate(concepts):
                x, y = sets.get((a, c)), sets.get((b, c))
                if x and y:
                    both[i, j, k], shared[i, j, k] = 1, bool(x & y)
    return shared, both


def main():
    ix = {l: i for i, l in enumerate(LECTS)}
    west, east, habu = [ix[l] for l in WEST], [ix[l] for l in EAST], [ix["habu1241"]]
    stable = stable_concepts()
    allc = sorted(r["ID"] for r in read("data/d1/concepts.csv"))
    out = dict(n_stable=len(stable), n_concepts=len(allc), results=[])
    for coding in ("lexstat", "sca"):
        shared, both = matrices(coding, allc)
        for subset in ("all", "stable", "other"):
            keep = np.array([subset == "all" or (c in stable) == (subset == "stable") for c in allc])
            s, b = shared[:, :, keep], both[:, :, keep]
            rng = np.random.default_rng(1)
            weights = np.vstack([np.ones(keep.sum()), rng.multinomial(keep.sum(), np.ones(keep.sum()) / keep.sum(), N)])
            sim = np.einsum("ijk,rk->rij", s, weights) / np.einsum("ijk,rk->rij", b, weights)
            for idt in IDT:
                def lean(l, e):
                    return sim[:, ix[l], west].mean(1) - sim[:, ix[l], e].mean(1)
                row = dict(coding=coding, concepts=subset, idate_list=idt, W_Lakalei=lean(LAK, east)[0], W_Idate=lean(idt, east)[0],
                           W_Lakalei_vs_Habu=lean(LAK, habu)[0], W_Idate_vs_Habu=lean(idt, habu)[0])
                for name, e in (("D", east), ("D_H", habu)):
                    d = lean(LAK, e) - lean(idt, e)
                    row[name], row[name + "_ci"] = d[0], list(np.percentile(d[1:], [2.5, 97.5]))
                pair = sim[:, ix[LAK], ix[idt]]
                rest = np.maximum(sim[:, ix[LAK]][:, west + east].max(1), sim[:, ix[idt]][:, west + east].max(1))
                row.update(pair_similarity=pair[0], best_other=rest[0], pair_support=float((pair[1:] > rest[1:]).mean()),
                           nearest_Lakalei=sorted(((sim[0, ix[LAK], ix[l]], l) for l in WEST + EAST), reverse=True)[:3],
                           nearest_Idate=sorted(((sim[0, ix[idt], ix[l]], l) for l in WEST + EAST), reverse=True)[:3])
                out["results"].append(row)
    full = [r for r in out["results"] if r["concepts"] == "all"]
    out["E60_differ"] = all(r["D_ci"][0] > 0 or r["D_ci"][1] < 0 for r in full)
    out["E61_pair_supported"] = all(r["pair_support"] >= 0.95 for r in full)
    with open(os.path.join(REPO, "results", "literature", "e60_e61_separate.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1, default=lambda x: round(float(x), 4))
        fh.write("\n")
    for r in out["results"]:
        print(r["coding"], r["concepts"], r["idate_list"], *(f"{k}={r[k]:.3f}" for k in ("W_Lakalei", "W_Idate", "D", "D_H")),
              "D", np.round(r["D_ci"], 3), "D_H", np.round(r["D_H_ci"], 3), f"pair {r['pair_similarity']:.2f} vs {r['best_other']:.2f} support {r['pair_support']:.3f}",
              [(l, round(float(v), 2)) for v, l in r["nearest_Lakalei"]], [(l, round(float(v), 2)) for v, l in r["nearest_Idate"]])
    print({k: out[k] for k in ("n_stable", "E60_differ", "E61_pair_supported")})


if __name__ == "__main__":
    main()
