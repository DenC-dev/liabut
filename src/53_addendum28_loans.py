"""Addendum 28 (24 December 2026): are the *b words, or the *p words, loans from another Austronesian language? (E71)

    python3 src/53_addendum28_loans.py [path to a lexibank/wold clone]

Rules are in PROTOCOL.md, Addendum 28, committed before the words below were collected. WORDS was made by hand from
LexiRumah 3.0.1 (all concepts), Alcantara (2015), the Grimes and Edwards tables and Ferreira (2005), after a listing of
every Austronesian Comparative Dictionary etymon with *b or *p whose gloss and shape resemble a Lakalei or Idaté form.
A form marked + is from a source read after the rules were committed: ALK1-026 (Kline and do Rego Fernandes 2026) and
Hull (2006), whose main text was gone through in full. The verdict is given without and with those forms.
Writes e71_words.csv and e71_loans.json to results/literature/.
"""
import json
import os
import sys

import numpy as np
import pandas as pd

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIT = os.path.join(REPO, "results", "literature")
SEED, RUNS, MIN_WORDS, MIN_TESTABLE = 20261227, 10_000, 12, 3

# Outcomes of other consonants that are regular in Lakalei-Idate words without *b or *p, and in the possible living
# donors. *k, *R, *j and *z have split outcomes in Lakalei-Idate, so they are not used.
REGULAR = {"ŋ": "n", "t": "t", "l": "l", "n": "n", "s": "s"}
DONORS = {"Central Timor (Mambae, Kemak, Tokodede)": {**REGULAR, "ŋ": "g"}, "Galoli": REGULAR}

# status: main (counts), probable (etymology or meaning less certain; not counted), apart (loan from Tetun, Malay or
# Portuguese, or a separate development; not counted), unclear (possible leftover, etymon not secure; not counted).
# others: outcomes of the other testable consonants. wold: World Loanword Database meaning.
COLUMNS = ["sound", "etymon", "gloss", "position", "outcome", "status", "Lakalei", "Idaté", "others", "wold", "note"]
WORDS = [
    ("b", "*batu", "stone", "initial", "h", "main", "hatuk", "hatu", "t=t", "the stone or rock", ""),
    ("b", "*bulan", "moon", "initial", "h", "main", "hul_kai", "hula", "l=l", "the moon", ""),
    ("b", "*buaq", "fruit", "initial", "h", "main", "huan", "huan", "", "the fruit", "also 'heart'"),
    ("b", "*bituqən", "star", "initial", "h", "main", "hitu", "hitu(n)", "t=t", "the star", "Galoli has another word"),
    ("b", "*bulu", "body hair, feather", "initial", "h", "main", "hulun", "huluk", "l=l", "the feather", ""),
    ("b", "*binəhiq", "seed", "initial", "h", "main", "hini", "hini", "n=n", "the seed", ""),
    ("b", "*basəq", "wash", "initial", "h", "main", "hasɛ", "hase", "s=s", "to wash", ""),
    ("b", "*b<in>ahi", "woman, wife", "initial", "h", "main", "hina, hɛːn", "mahinak", "n=n", "the woman", "Galoli has another word"),
    ("b", "*bəRas", "husked rice", "initial", "h", "main", "hɔːs", "lahɔːs", "s=s", "the rice", "Galoli breas; *R lost, but the outcome of *R is not regular"),
    ("b", "*babuy", "pig", "initial", "h", "main", "hahi+", "hahi", "", "the pig", "medial *b also h"),
    ("b", "*baqəRu", "new", "initial", "h", "main", "manhou, hinhou+", "", "", "new", "in 'son-in-law' and 'daughter-in-law', literally new man and new woman; the ordinary word is now morin"),
    ("b", "*buŋa", "flower", "initial", "h", "main", "", "hunan", "ŋ=n", "the flower", "Galoli hunan; Lakalei hɛtuk is the Mambae word"),
    ("b", "*bujəq", "foam", "initial", "h", "main", "", "huran", "", "the foam", ""),
    ("b", "*bəli", "price", "initial", "h", "main", "", "helin", "l=l", "the price", ""),
    ("b", "*buni", "hide", "initial", "h", "main", "", "ahunik", "n=n", "to hide", "a- is a verb prefix"),
    ("b", "*buliR", "ear of grain", "initial", "h", "main", "", "hulin", "l=l", "", "in batar hulin 'corn cob'"),
    ("b", "*bayu", "pound", "initial", "h", "main", "", "hai", "", "to pound", ""),
    ("b", "*baŋun", "wake someone", "initial", "h", "main", "", "hanu", "ŋ=n", "to wake up", "Alcantara (2015) 'acordar alguém'"),
    ("b", "*təbuh", "sugarcane", "medial", "h", "main", "tehu+", "tehu", "t=t", "the sugar cane", "Tetun has o, not e; Lakalei form from Hull (2006: 20)"),
    ("b", "*balabaw", "rat", "medial", "h", "main", "", "malaho", "l=l", "the mouse or rat", "initial m- for *b also elsewhere"),
    ("b", "*nabuq", "fall", "medial", "h", "main", "", "manahu", "n=n", "to fall", "Kemak manahu"),
    ("b", "*bobo", "upper surface, above", "initial", "h", "probable", "hɔhɔn", "houk", "", "above", ""),
    ("b", "*baqbaq", "mouth", "initial", "h", "probable", "", "hahar 'lips'", "", "the mouth", "Grimes and Edwards give another word"),
    ("b", "*bubun", "crown of the head", "initial", "h", "probable", "", "huhun 'head'", "n=n", "the head", ""),
    ("b", "*buhat", "lift, take", "initial", "h", "probable", "", "huat 'take'", "t=t", "", ""),
    ("b", "*buqaya", "crocodile", "initial", "h", "probable", "", "lahaek", "", "", "irregular shape, as in Tetun lafaek"),
    ("b", "*buluq₂", "slender bamboo", "initial", "h", "main", "hulu+", "lahulu+", "l=l", "the bamboo", "Hull (2006: 19); Kemak hulo, Tetun fafulu"),
    ("b", "*qubi", "yam", "medial", "h", "apart", "ai-uhi+", "uhi", "", "the yam", "Tetun medial *b is also h, so a Tetun loan is possible"),
    ("b", "*qabu", "ash", "medial", "h", "apart", "ahouk", "ahuk", "", "the ash", "Tetun ahuk"),
    ("b", "*Ribu", "thousand", "medial", "h", "apart", "", "rihun", "", "", "Tetun rihun"),
    ("b", "*buaq", "areca nut", "initial", "b", "apart", "bua", "bua", "", "", "the same form in Tetun, Galoli, Habu and Welaun; beside huan 'fruit'"),
    ("b", "*betuŋ₁", "large bamboo", "initial", "b", "apart", "betu+", "betuk+", "", "", "Hull (2006: 19) calls it a Malay loan in all these languages"),
    ("b", "*batad", "millet, maize", "initial", "b", "apart", "batar", "batar", "", "", "Tetun batar"),
    ("b", "*babaq", "low, short", "medial", "d", "apart", "badak", "badak", "", "", "not this etymon; Tetun badak"),
    ("b", "*qabaRa", "shoulder", "medial", "b", "apart", "", "labas", "", "", "not this etymon (s for *R); Tetun kabas"),
    ("b", "*bañən", "sneeze", "initial", "f", "apart", "fani+", "", "", "", "Tetun fani"),
    ("b", "*buRay?", "bean", "initial", "h", "unclear", "hura-+", "", "", "", "Hull (2006: 29-30), in hura-kasa and hura-laku; he does not link the Lakalei form to this etymon himself"),
    ("b", "*buRuk", "rotten", "initial", "b", "unclear", "", "laburuk", "", "", "final k kept and vowels as in Malay buruk"),
    ("b", "*Rabut", "root (uproot)", "medial", "b", "unclear", "rabut", "rabut", "", "", "Grimes and Edwards give *Ramut 'root'; Tetun abut"),
    ("p", "*pija", "how much", "initial", "∅", "main", "ʔila", "yila", "", "how much?", ""),
    ("p", "*puqun", "trunk", "initial", "∅", "main", "ʔuːn", "uːn", "n=n", "the tree trunk", "Tetun huun"),
    ("p", "*pusəj", "navel", "initial", "∅", "main", "usar", "usar", "s=s", "the navel", "Tetun husar"),
    ("p", "*pia", "good", "initial", "∅", "main", "ʔiyan", "yian", "", "good", ""),
    ("p", "*pajay", "rice plant", "initial", "∅", "main", "arɛː", "arek", "", "the rice", ""),
    ("p", "*panaq", "shoot (arrow)", "initial", "∅", "main", "", "ana", "n=n", "to shoot", "Alcantara (2015) 'atirar a flecha'"),
    ("p", "*nipən", "tooth", "medial", "∅", "main", "nian", "nean", "n=n", "the tooth", ""),
    ("p", "*qapuR", "lime", "medial", "∅", "main", "ʔaːur", "waʔur", "", "", ""),
    ("p", "*əpat", "four", "medial", "∅", "main", "ʔaːt", "aːt", "t=t", "four", "Tetun haat"),
    ("p", "*hapuy", "fire", "medial", "∅", "main", "wai", "wai", "", "the fire", "w is a glide"),
    ("p", "*pitu", "seven", "initial", "h", "apart", "hitu", "hitu", "", "", "Tetun hitu"),
    ("p", "*ma-nipis", "thin", "medial", "h", "apart", "mihis", "mihis", "", "", "Tetun mihis"),
    ("p", "*pahuq", "mango", "initial", "∅", "apart", "aas+", "as", "", "", "Tetun haas"),
    ("p", "*sapu", "wipe", "medial", "p", "apart", "", "sapu", "", "", "Malay sapu"),
    ("p", "*paniki", "bat", "initial", "∅", "apart", "", "niʔi", "", "", "whole syllable lost, as in Tetun and Galoli"),
    ("p", "*sa-ŋa-puluq", "ten", "medial", "∅", "apart", "sakulu", "sanulu", "", "", "contracted compound"),
    ("p", "*palu", "hit", "initial", "b", "apart", "baʔu", "baʔu", "", "", "not this etymon; Tetun baku"),
    ("p", "*ma-p", "white, hot, full", "initial", "b", "apart", "butin, banas, benu", "butin, banas, nabeno", "", "", "separate development *ma-p > b (E59)"),
    ("p", "*paŋudaN", "pandanus", "initial", "h", "unclear", "hedek+", "hedan+", "", "", "Hull (2006: 17); Tetun hedan is the same as the Idaté form"),
    ("p", "*putiq", "white (in garlic)", "initial", "h", "unclear", "liis-hutin+", "", "", "", "Hull (2006: 14), who gives no etymon; the ordinary word is butin, from *ma-p"),
    ("p", "*putput", "blow", "initial", "p, f", "unclear", "fuː", "sapuː", "", "", "sound-symbolic"),
]
LAYERS = {  # outcomes in published layers of loans from unidentified languages in the region
    "Huber and Schapper (2019), Eastern Timor Papuan": {"b": ["b"], "p": ["p", "f"]},
    "Schapper and Wellfelt (2018), Alor": {"b": ["b", "w"], "p": ["∅"]},  # *p lost in 'thin', their example 45
    "Edwards (2016), Uab Meto": {"b": ["b", "p"], "p": []},
}


def words():
    w = pd.DataFrame(WORDS, columns=COLUMNS)
    marks = [dict(o.split("=") for o in x.split()) for x in w.others]
    w["testable"] = [bool(m) for m in marks]
    w["foreign_marked"] = [any(REGULAR[k] != v for k, v in m.items()) for m in marks]
    for donor, reg in DONORS.items():
        w["native_against_" + donor.split(" (")[0].replace(" ", "_")] = [any(reg[k] != v for k, v in m.items()) for m in marks]
    return w


def borrowability(w, wold):
    """Mean Borrowed score by group, and one-sided permutation tests that the group's meanings are more borrowable."""
    par = pd.read_csv(os.path.join(wold, "cldf", "parameters.csv"), dtype={"Concepticon_ID": str})
    by_name = par.set_index("Name").Borrowed_score.astype(float)
    by_id = par.dropna(subset=["Concepticon_ID"]).drop_duplicates("Concepticon_ID").set_index("Concepticon_ID").Borrowed_score.astype(float)
    named = w[(w.status == "main") & (w.wold != "")]
    missing = sorted(set(named.wold) - set(by_name.index))
    if missing:
        raise ValueError(f"not in WOLD: {missing}")
    score = {s: by_name[named[named.sound == s].wold].to_numpy() for s in "bp"}
    a = pd.read_csv(os.path.join(REPO, "derived", "reflex_atlas", "automatic_tokens.csv"))
    a = a[a.Lect_ID.str.startswith(("laka1255", "idat1237")) & ~a.PMP.str.contains("[bp]")].drop_duplicates("PMP")
    ids = pd.read_csv(os.path.join(REPO, "data", "d1", "concepts.csv"), dtype=str).set_index("ID").Concepticon_ID.str.replace(".0", "", regex=False)
    score["other"] = by_id.reindex(ids.reindex(a.Concept_ID)).dropna().to_numpy()
    rng, out = np.random.default_rng(SEED), {}
    for x, y in (("b", "p"), ("b", "other"), ("p", "other")):
        pool, n = np.concatenate([score[x], score[y]]), len(score[x])
        seen = score[x].mean() - score[y].mean()
        null = np.array([(p := rng.permutation(pool))[:n].mean() - p[n:].mean() for _ in range(RUNS)])
        out[f"*{x} above {'*p' if y == 'p' else 'other words'}"] = dict(
            difference=round(float(seen), 3), p_one_sided=round(float((1 + (null >= seen - 1e-12).sum()) / (RUNS + 1)), 4))
    return dict(means={k: dict(words=len(v), mean=round(float(v.mean()), 3)) for k, v in score.items()}, tests=out)


def judge(w, sound, language=None, declared=False):
    """Apply the declared verdict. declared=True leaves out the forms marked +, from sources added afterwards."""
    d = w[w.sound == sound].copy()
    if declared:
        d = d.assign(**{x: d[x].where(~d[x].str.endswith("+"), "") for x in ("Lakalei", "Idaté")})
        d = d[(d.Lakalei != "") | (d["Idaté"] != "")]
    if language:
        d = d[d[language] != ""]
    main = d[d.status == "main"]
    outcome = main.outcome.mode()[0]
    left = d[(d.status == "main") & (d.outcome != outcome)]
    second = bool((left.groupby(["position", "outcome"]).size() >= 2).any())
    n, layers = len(main), [k for k, v in LAYERS.items() if outcome in v[sound]]
    foreign, testable = int(main.foreign_marked.sum()), int(main.testable.sum())
    missing = [text for bad, text in (
        (second, "a second layer was found"), (n < MIN_WORDS, f"{n} words, {MIN_WORDS} needed"),
        (foreign > 0, "foreign-marked words"), (testable < MIN_TESTABLE, "too few testable words"),
        (bool(layers), "a published lost layer has the same outcome")) if bad]
    verdict = ("loans supported" if second and testable and foreign / testable >= 1 / 3 else
               "can't tell" if missing else "not loans from a lost language")
    return dict(verdict=verdict, missing=missing, main_outcome=outcome, words=n, by_position=main.position.value_counts().to_dict(),
                leftovers=int(len(left)), unclear=d[d.status == "unclear"].etymon.tolist(),
                largest_native_share_missed=round(1 - 0.05 ** (1 / n), 3), testable=testable, foreign_marked=foreign,
                native_marked={c.replace("native_against_", ""): int(main[c].sum()) for c in main if c.startswith("native_against_")},
                published_layers_with_outcome=layers)


def main():
    w = words()
    w.to_csv(os.path.join(LIT, "e71_words.csv"), index=False)
    out = dict(note="Addendum 28. Not blind. Does not change the C1 decision.",
               results={kind: {"*" + s: {"both languages": judge(w, s, None, dec), **{x: judge(w, s, x, dec) for x in ("Lakalei", "Idaté")}}
                               for s in "bp"} for kind, dec in (("declared sources", True), ("with later sources", False))},
               borrowability=borrowability(w, sys.argv[1] if len(sys.argv) > 1 else os.path.join(REPO, "data", "upstream", "wold")))
    with open(os.path.join(LIT, "e71_loans.json"), "w") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
