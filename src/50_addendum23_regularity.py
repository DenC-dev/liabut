"""Addendum 23 (24 December 2026): the *p, *ŋ and *b words weighed by how regular each group is (E67).

    python3 src/50_addendum23_regularity.py

Rules are in PROTOCOL.md, Addendum 23, committed before this script was run. Reads e58_etyma_audit.csv,
e58_etymon_counts.csv and the added words in 45_addendum17.py. Writes e67_regularity_counts.csv and e67_regularity.json
to results/literature/.
"""
import importlib.util
import json
import os

import numpy as np
import pandas as pd
from scipy.special import betaln, gammaln, logsumexp

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIT = os.path.join(REPO, "results", "literature")
spec = importlib.util.spec_from_file_location("addendum17", os.path.join(REPO, "src", "45_addendum17.py"))
A17 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(A17)

SOUNDS = ["p", "ŋ", "b"]
CT, TB = ["Mambae", "Kemak", "Tokodede"], ["Tetun", "Habu", "Waimaʔa", "Naueti", "Midiki", "Galoli"]
EASTERN = ["Waimaʔa", "Naueti", "Midiki"]
FLAGGED = {"*putput", "*binəhiq", "*basəq", "*binahi"}                # blow, seed, wash, wife
TETUN_LIKE = {"*əpat", "*puqun", "*pusəj", "*ŋajan", "*naŋuy"}        # four, trunk, navel, name, swim
ROTE_METO = {"p": (42, 51), "ŋ": (21, 25), "b": (60, 60)}             # Edwards (2023), table 4.13: (TB type, both types)
PATTERNS = [("ambae", "Mambae"), ("mamb1306", "Mambae"), ("Kemak", "Kemak"), ("kema1243", "Kemak"),
            ("Tokodede", "Tokodede"), ("tuku1254", "Tokodede"), ("Tetun", "Tetun"), ("tetu124", "Tetun"),
            ("Habu", "Habu"), ("habu1241", "Habu"), ("Waima", "Waimaʔa"), ("waim1252", "Waimaʔa"),
            ("Naueti", "Naueti"), ("naue1237", "Naueti"), ("Midiki", "Midiki"), ("midi1237", "Midiki"),
            ("Galolen", "Galoli"), ("galo1243", "Galoli"), ("Welaun", "Welaun"), ("west2547", "Welaun")]
MU, RHO = np.meshgrid((np.arange(200) + 0.5) / 200, (np.arange(200) + 0.5) / 200)
ALPHA, BETA = MU * (1 - RHO) / RHO, (1 - MU) * (1 - RHO) / RHO


def language(lect):
    found = {name for key, name in PATTERNS if key in lect}
    assert len(found) == 1, f"no single language for {lect}: {found}"
    return found.pop()


def votes(pool_eastern):
    """{sound: {word: {language: +1 Timor-Babar type, -1 Central Timor type}}}; ties are dropped."""
    a = pd.read_csv(os.path.join(LIT, "e58_etyma_audit.csv"))
    extra = pd.DataFrame(A17.EXTRA_WORDS, columns=["target", "etymon", "group", "lect", "reflexes", "reflex_class", "source"])
    a = pd.concat([a, extra], ignore_index=True)
    a = a[a.target.isin(SOUNDS) & (a.group != "LI")]
    a = a.assign(word="*" + a.etymon.map(A17.etym_key), lang=a.lect.map(language),
                 v=a.reflex_class.map({"Timor-Babar-type": 1, "Central-Timor-type": -1}).fillna(0))
    if pool_eastern:
        a["lang"] = a.lang.replace({x: "Eastern" for x in EASTERN})
    out = {s: {} for s in SOUNDS}
    for (s, w, lang), v in a.groupby(["target", "word", "lang"]).v.sum().items():
        if v:
            out[s].setdefault(w, {})[lang] = int(np.sign(v))
    return out


def reference_counts(v, sound, ct, tb, drop):
    """{language: (Timor-Babar-type words, words)}, choosing each language's words from the other languages only."""
    counts = {}
    for lang in ct + tb:
        k = n = 0
        for word, d in v[sound].items():
            if word in drop or lang not in d:
                continue
            if sum(d.get(x, 0) for x in ct if x != lang) < 0 < sum(d.get(x, 0) for x in tb if x != lang):
                n += 1
                k += d[lang] == 1
        counts[lang] = (k, n)
    return counts


def target_counts(sound, drop):
    w = pd.read_csv(os.path.join(LIT, "e58_etymon_counts.csv"))
    w = w[(w.target == sound) & w.informative & ~w.etymon.isin(drop)]
    return {x: (int((w[x] == "TB").sum()), int(w[x].isin(["CT", "TB"]).sum())) for x in ("Lakalei", "Idaté")}


def log_bb(k, n):
    return gammaln(n + 1) - gammaln(k + 1) - gammaln(n - k + 1) + betaln(k + ALPHA, n - k + BETA) - betaln(ALPHA, BETA)


def log_predictive(members, k, n):
    """Log probability of k of n for a new member, given the members' counts."""
    fit = sum((log_bb(a, b) for a, b in members if b), np.zeros_like(ALPHA))
    return logsumexp(fit + log_bb(k, n)) - logsumexp(fit)


def log_independent(members, k, n):
    a, b = sum(m[0] for m in members) + 0.5, sum(m[1] - m[0] for m in members) + 0.5
    return betaln(a + k, b + n - k) - betaln(a, b)


def reading(lr):
    if lr >= 10:
        return "supports Timor-Babar"
    if lr >= 3:
        return "leans Timor-Babar"
    if lr > 1 / 3:
        return "does not decide"
    return "leans Central Timor" if lr > 1 / 10 else "supports Central Timor"


def main():
    variants = {
        "a main": {}, "b Welaun as Central Timor": dict(welaun=True), "c without four flagged words": dict(drop=FLAGGED),
        "d without words close to Tetun": dict(drop=TETUN_LIKE), "e Rote-Meto added": dict(rote_meto=True),
        "f Eastern Timor as one unit": dict(pool=True)}
    rows, out = [], {}
    for name, o in variants.items():
        drop = o.get("drop", set())
        v = votes(o.get("pool", False))
        ct = CT + (["Welaun"] if o.get("welaun") else [])
        tb = [x for x in TB if x not in EASTERN] + ["Eastern"] if o.get("pool") else TB
        logs = {x: {"language": {}, "independent": {}} for x in ("Lakalei", "Idaté")}
        for s in SOUNDS:
            ref = reference_counts(v, s, ct, tb, drop)
            if o.get("rote_meto"):
                ref["Rote-Meto"] = ROTE_METO[s]
            tgt = target_counts(s, drop)
            for lang, (k, n) in {**ref, **tgt}.items():
                side = "tested" if lang in tgt else "Central Timor" if lang in ct else "Timor-Babar"
                rows.append(dict(variant=name, sound="*" + s, language=lang, side=side, TB_type=k, words=n))
            mct = [ref[x] for x in ref if x in ct]
            mtb = [ref[x] for x in ref if x not in ct]
            for x, (k, n) in tgt.items():
                logs[x]["language"][s] = log_predictive(mtb, k, n) - log_predictive(mct, k, n)
                logs[x]["independent"][s] = log_independent(mtb, k, n) - log_independent(mct, k, n)
        out[name] = {}
        for x, d in logs.items():
            total = float(np.exp(sum(d["language"].values())))
            out[name][x] = dict(
                LR_by_sound={"*" + s: round(float(np.exp(d["language"][s])), 3) for s in SOUNDS},
                LR_combined=round(total, 3), reading=reading(total),
                words_as_independent={**{"*" + s: float(f"{np.exp(d['independent'][s]):.3g}") for s in SOUNDS},
                                      "combined": float(f"{np.exp(sum(d['independent'].values())):.3g}")})
    summary = {}
    for x in ("Lakalei", "Idaté"):
        lrs = [out[n][x]["LR_combined"] for n in variants]
        reads = {out[n][x]["reading"] for n in variants}
        summary[x] = dict(range=[min(lrs), max(lrs)], stable=len(reads) == 1, readings=sorted(reads))
    pd.DataFrame(rows).to_csv(os.path.join(LIT, "e67_regularity_counts.csv"), index=False)
    with open(os.path.join(LIT, "e67_regularity.json"), "w") as fh:
        json.dump(dict(note="Exploratory (Addendum 23). LR above 1 favors Timor-Babar. Does not change the C1 decision.",
                       summary=summary, variants=out), fh, ensure_ascii=False, indent=1)
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
