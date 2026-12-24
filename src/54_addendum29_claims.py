"""Addendum 29 (24 December 2026): the published claims taken as true (E72).

    python3 src/54_addendum29_claims.py

Rules are in results/literature/e72_published_claims.md, committed before the searches. Reads the hand-coded words in
e72_words.csv, e58_etymon_counts.csv and derived/ge2026_tables/forms.csv. Writes results/literature/e72_claims.json.
"""
import json
import os
import re

import pandas as pd

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIT = os.path.join(REPO, "results", "literature")
# Subgroups outside Timor-Babar: does any member have h or zero in most *p words, by Grimes and Edwards's account?
# Sources: tables 03-19, 03-20, 05-01, 06-11, 09-07; sections 07-03-03 (Banda), table 08-03 (Taliabu), 13-01-02 (Alune), 15-06-09.
SUBGROUPS = {"Bima-Lembata": False, "Central Timor": True, "Aru": True, "Sula-Buru": False, "Taliabu": True,
             "Ambon-Seram": True, "Banda": True, "Seram-Tanimbar-Bomberai": True}
CT_LANGUAGES = {"Welaun": True, "Kemak": False, "Tokodede": False, "Mambae": False}


def rate(units):
    r = (sum(units.values()) + 1) / (len(units) + 2)
    return dict(hits=sum(units.values()), units=len(units), rate=round(r, 3), LR_C_over_B=round(1 / r, 2))


def t1(w):
    contra = {x: {s: w[(w.sound == s) & (w[x + "_status"] == "contradicts")].gloss.tolist() for s in ("ŋ", "R")}
              for x in ("Lakalei", "Idaté")}
    both = {s: sorted(set(contra["Lakalei"][s]) | set(contra["Idaté"][s])) for s in ("ŋ", "R")}
    reached = [s for s in both if len(both[s]) >= 2]
    return dict(contradicting_words=contra, pooled=both,
                verdict={2: "refuted under the claims", 1: "weakened", 0: "stands"}[len(reached)])


def main():
    w = pd.read_csv(os.path.join(LIT, "e72_words.csv")).fillna("")
    # Dadu'a is spoken on the north coast of Timor, so its words count as possible sources; the second verdict sets that aside.
    verdicts = {"declared_rule": t1(w)}
    no_dadua = w.copy()
    for x in ("Lakalei", "Idaté"):
        no_dadua.loc[w.possible_source.str.startswith("Dadu'a") & (w[x + "_status"] == "possible loan"), x + "_status"] = "contradicts"
    verdicts["if_Dadu'a_is_excluded_as_a_source"] = t1(no_dadua)

    c = pd.read_csv(os.path.join(LIT, "e58_etymon_counts.csv"))
    c = c[c.informative]
    t2 = {x: {"*" + s: [int((c[c.target == s][x] == "TB").sum()), int(c[c.target == s][x].isin(["TB", "CT"]).sum())]
              for s in ("p", "ŋ")} for x in ("Lakalei", "Idaté")}

    f = pd.read_csv(os.path.join(REPO, "derived", "ge2026_tables", "forms.csv")).fillna("")
    b = f[(f.Table == "05-15") & (f.Cognate.astype(str) == "True")]
    first = {k: sorted(set(d.Form.map(lambda s: re.sub(r"^ai ", "", s)[0]))) for k, d in b.groupby("Language")}

    out = dict(note="Conditional on the published claims; exploratory; C1 stays unresolved.",
               T1=verdicts,
               T2_words_against_Hull_criteria=t2, T3_initial_b_in_Central_Timor=first,
               T5=dict(a_by_subgroup=rate(SUBGROUPS), b_within_Central_Timor=rate(CT_LANGUAGES)))
    with open(os.path.join(LIT, "e72_claims.json"), "w") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
