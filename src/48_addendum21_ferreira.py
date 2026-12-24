"""Addendum 21 (24 December 2026): new Idaté words from Ferreira (2005), and initial *R (E63, E64).

    python3 src/48_addendum21_ferreira.py match   gloss matches against the ACD -> e63_gloss_matches.csv
    python3 src/48_addendum21_ferreira.py score   decisions and rule -> e63_candidates.csv, e63_summary.json, e64_initial_R.csv

`match` needs data/upstream/acd (src/01_fetch.sh) and data/upstream/ferreira2005_out_of_papua_756.csv (Headword, English),
the 327 entries of https://database.outofpapua.com/sources/756/entries (Kamholz and Schapper, CC BY-NC 4.0), typed from
the web page. One of the two entries for 'son' is left out. The full list is not redistributed here. `score` needs only
this file. E65, the recount, is in src/45_addendum17.py (EXTRA_WORDS).
"""
import json
import os
import re
import sys

import pandas as pd

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIT = os.path.join(REPO, "results", "literature")
UP = os.path.join(REPO, "data", "upstream")
STOP = set("the a an of to in on or be for by with and not no up down one get like very as at is from out off".split())
TETUN_LIKE = 0.34

# Every gloss match with some likeness of form, and what was decided. type: CT, TB or "" (not scored).
CANDIDATES = [  # headword, English, Tetun in Ferreira, etymon, target, type, tier, decision
    ("waur", "lime (for chewing)", "ahu", "*qapuR", "p", "TB", "supporting",
     "accepted: *p lost, w- before a as in wai 'fire' < *hapuy, final *R > r as in telor 'egg'; Lakalei ʔaːur, Galoli aur; Kemak and Tokodede rapo is *dapuR 'ash'"),
    ("yian", "good", "diak", "*pia", "p", "TB", "supporting",
     "accepted: *p lost, y- before i as in yila < *pija; Lakalei ʔiyan, Habu hian, Midiki and Naueti hia, Waimaʔa hie; "
     "Central Timor has other words. ACD also has *ma-pia, and *ma-p is excluded by rule, but *ma-p gives b in Idaté"),
    ("mali", "laugh", "hamanasa", "*malip", "p", "", "",
     "not scored: final *p is lost on both sides (Tokodede and Welaun mali, Habu and Galoli mali)"),
    ("ni'i", "bat", "niki", "*paniki", "p", "", "", "rejected: the whole first syllable is lost, as in Tetun and Galoli; left out to be cautious, although Mambae fniː keeps the consonant"),
    ("hasan", "cheek", "hasan", "*pasu", "p", "", "",
     "rejected: vowels do not match and the word is identical to Tetun; it would also fail the Tetun screen"),
    ("bian", "plate", "bikan", "*piŋgan", "p", "", "", "rejected: Malay pinggan, a known loan, through Tetun bikan"),
    ("abo", "grandparent", "abo", "*empu", "p", "", "", "rejected: Portuguese avo, avó, identical in Tetun"),
    ("abas", "cotton", "kabas", "*kapas", "p", "", "", "rejected: kapas is a loan across the region, not a PMP etymon"),
    ("bau", "beat", "baku", "*pukpuk, *pekpek", "p", "", "", "rejected: consonants do not match; Tetun baku"),
    ("mu", "banana", "hudi", "*punti", "p", "", "", "rejected: from *muku"),
    ("soai", "snake", "samea", "*nipay", "p", "", "", "rejected: marked non-cognate by Grimes and Edwards"),
    ("beli", "hungry", "hamlaha", "*lapaR", "p", "", "", "rejected: marked non-cognate by Grimes and Edwards"),
    ("biti", "mat", "biti", "*tepiR", "p", "", "", "rejected: consonants do not match"),
    ("esi", "tie", "kesi", "*kapit", "p", "", "", "rejected: consonants do not match"),
    ("anau", "wake up", "hader", "*baŋun", "ŋ", "", "", "rejected: *b should give h, and final *n is missing"),
    ("ulas", "wind", "anin", "*haŋin", "ŋ", "", "", "rejected: a different word"),
    ("sero", "cry", "tanis", "*taŋis", "ŋ", "", "", "rejected: a different word"),
    ("sei", "hear", "rona", "*deŋeR", "ŋ", "", "", "rejected: marked non-cognate by Grimes and Edwards"),
    ("lalehan", "sky", "lalehan", "*laŋit", "ŋ", "", "", "rejected: a different word, shared with Tetun"),
    ("lamuruk", "cold", "malirin", "*diŋin", "ŋ", "", "", "rejected: consonants do not match"),
    ("woar", "night", "kalan", "*Rabiqi, *beRŋi", "R", "", "", "rejected: *R and *b do not match"),
    ("ru'ut", "grass", "du'ut", "*Ramut", "R", "", "", "rejected: Tetun du'ut shows initial *d, not *R"),
    ("rihun", "heavy", "todan", "*Ribu", "R", "", "", "rejected: the gloss does not match; probably 'thousand' (D1 Cribas rihun isa)"),
]
REPEATS = {"wai": "*hapuy", "yila": "*pija", "nean": "*nipən", "at": "*əpat", "usar": "*pusəj", "hitu": "*pitu",
           "talinan": "*taliŋa", "yinun": "*ijuŋ", "sanulu": "*saŋapuluq"}

INITIAL_R = [  # etymon, gloss, Lakalei, Idaté, Mambae/Kemak/Tokodede, other Timor-Babar, note
    ("*Ramut (or *RabuC 'uproot')", "root", "rabut", "raput, rabut", "ramut (Tokodede), ramu-n (Mambae), sərabutul (Diirubati Kemak)",
     "abut (Tetun), amun (Habu), amut (Galoli)",
     "r kept in both; Tetun and Habu have lost it, so not a Tetun loan; the b for expected m is unexplained"),
    ("*Ratus", "hundred", "atus", "atus", "atus (Mambae, Kemak, Tokodede)", "atus (Tetun, Habu, Galoli), atu (Midiki, Waimaʔa)",
     "lost in both, and across the region; a trade numeral, so probably borrowed"),
    ("*Ribu", "thousand", "", "rihun", "rihun (Mambae), ribu (Kemak)", "rihun (Tetun, Habu, Midiki, Waimaʔa, Naueti)",
     "r kept, but also in every language said to lose *R; a loan"),
    ("*Rumaq", "house", "lehu", "ada", "uma", "uma", "neither form continues *Rumaq (Grimes and Edwards)"),
    ("*Rusuk", "rib", "", "", "", "", "no form in D1 or Ferreira"),
]


def words(g):
    return set(re.findall(r"[a-z]+", str(g).lower())) - STOP


def ned(a, b):
    a, b = (re.sub(r"[^a-z]", "", x) for x in (a, b))
    d = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        p, d = d, [i] + [0] * len(b)
        for j, cb in enumerate(b, 1):
            d[j] = min(p[j] + 1, d[j - 1] + 1, p[j - 1] + (ca != cb))
    return d[-1] / max(len(a), len(b))


def match():
    s = pd.read_csv(os.path.join(UP, "acd", "cldf", "cognatesets.csv"), low_memory=False)
    s = pd.DataFrame({"level": s.Name.str.extract(r"^(P\w+) ")[0], "etymon": s.Name.str.extract(r"\*(.+?) '")[0],
                      "gloss": s.Name.str.extract(r" '(.+)'$")[0]})
    s = s[s.level.isin(["PAN", "PMP", "PCEMP", "PCMP"]) & s.etymon.fillna("").str.contains(r"p|ŋ|^\(?R")]
    f = pd.read_csv(os.path.join(UP, "ferreira2005_out_of_papua_756.csv"))
    sw = [words(re.split("[;:]", str(g))[0]) for g in s.gloss]
    rows = []
    for h, e in zip(f.Headword, f.English):
        w = words(re.sub(r"\(.*?\)", "", e))
        rows += [dict(Headword=h, English=e, ACD_level=l, ACD_etymon="*" + t, ACD_gloss=g)
                 for l, t, g, x in zip(s.level, s.etymon, s.gloss, sw) if w & x]
    pd.DataFrame(rows).to_csv(os.path.join(LIT, "e63_gloss_matches.csv"), index=False)
    print(len(f), "entries;", len(rows), "gloss matches;", len({r["Headword"] for r in rows}), "headwords")


def score():
    c = pd.DataFrame(CANDIDATES, columns="Headword English Tetun Etymon Target Type Tier Decision".split())
    c["NED_Tetun"] = [round(ned(a, b), 2) for a, b in zip(c.Headword, c.Tetun)]
    c["Tetun_like"] = c.NED_Tetun <= TETUN_LIKE
    c.to_csv(os.path.join(LIT, "e63_candidates.csv"), index=False)
    pd.DataFrame(INITIAL_R, columns=["Etymon", "Gloss", "Lakalei", "Idate", "Central_Timor", "Timor_Babar_other", "Note"]
                 ).to_csv(os.path.join(LIT, "e64_initial_R.csv"), index=False)
    new = c[c.Type != ""]
    ok = new[~new.Tetun_like]
    n, ct = len(ok), int((ok.Type == "CT").sum())
    verdict = "weakened" if ct >= 2 else "strengthened" if n >= 3 and ct <= 1 else "no change"
    out = dict(rule="Addendum 21", new_words=new.Headword.tolist(), pass_Tetun_screen=n, Central_Timor_type=ct,
               informative=int((ok.Tier == "informative").sum()), supporting=int((ok.Tier == "supporting").sum()),
               verdict=verdict, repeat_attestations=REPEATS)
    json.dump(out, open(os.path.join(LIT, "e63_summary.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    {"match": match, "score": score}[sys.argv[1]]()
