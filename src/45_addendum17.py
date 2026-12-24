"""Addendum 17 (post hoc, 2 December 2026): the comparative-method check on Lakalei-Idate.

    python3 src/45_addendum17.py e58   Lakalei-Idate against every Central Timor change in Grimes and Edwards ch. 5
    python3 src/45_addendum17.py e59   *ma-p 'white'/'hot' across Timor and the Indonesian-loan screen
    python3 src/45_addendum17.py all

Reads only files already in the repository: derived/ge2026_tables/, derived/reflex_atlas/, derived/audit/exclusions.csv.
E58 has two parts. (a) A hand-coded table, one row per Central Timor change, giving the Lakalei-Idate forms and status.
The coding is in CODING below, so a reviewer can change it. (b) Token tests on both reflex atlases for five diagnostic
consonants, with Lakalei-Idate tokens near-identical to a Tetun form for the same etymon (normalised edit distance
<= 0.34) removed. Writes results/literature/e58_ct_innovations.csv, e58_token_tests.csv, e58_summary.json,
e59_ma_p.csv, e59_ma_p.json, and the etymon-level e58_etyma_audit.csv.

Corrected by Addendum 19 (24 December 2026). The *R and *-uR# codings were wrong or too strong and are now
proto_ct_unclear, and e58_etymon_counts.csv counts each reconstructed word once instead of once per recorded form.
Addendum 21 (24 December 2026) adds words that neither atlas had linked to Lakalei or Idaté, 'ten' above all.
"""
import json
import os
import re
import sys
import unicodedata

import numpy as np
import pandas as pd
from scipy.stats import binomtest, fisher_exact

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # not common.py, which needs lingpy
RES = os.path.join(REPO, "results")

LIT = os.path.join(RES, "literature")
DER = os.path.join(REPO, "derived")
GROUP = {"idat1237": "LI", "laka1255": "LI", "mamb1306": "NCT", "kema1243": "NCT", "tuku1254": "NCT",
         "wela1235": "Welaun", "west2547": "Welaun", "east2473": "Tetun", "tetu1245": "Tetun", "sout2898": "Tetun",
         "habu1241": "Habu", "waim1252": "ET", "naue1237": "ET", "kair1265": "ET", "galo1243": "Galoli"}
TB_OTHER = ["Tetun", "Habu", "ET", "Galoli"]
NED_LOOKALIKE = 0.34

# (GE table, change, scope within Central Timor, Lakalei-Idate forms, status, Timor-Babar comparanda, class)
# class: proto_ct_not_shared | proto_ct_unclear | nuclear_ct_unclear | separate_ct_not_shared | ct_retention_li_tb | partial | shared_not_proto_ct | shared_not_exclusive |
#        sub_ct_not_shared | no_data
CODING = [
    ("05-04", "*ŋ > **g/k", "Proto-CT (Mambae, Kemak, Tokodede, Welaun)",
     "talina 'ear', naran 'name', Idaté sanulu 'ten', sene/senar 'fry' (n); Lakalei saˈkulu 'ten' (k, isolated)",
     "Not shared; one isolated k, probably a Mambae loan", "n throughout (Tetun, Habun, Waimaʔa, Naueti, Galoli)",
     "proto_ct_not_shared"),
    ("05-05", "*R > ∅ (the *baqəRu, *duRi class)", "Proto-CT",
     "r kept in meren/meran 'red', wɛːr 'water', Idaté lurik 'bone', oor 'bamboo'; lost in Lakalei rui-n 'bone', "
     "rius/a-rius 'bathe'; morin 'new' is marked non-cognate in table 04-10",
     "Unclear; Mambae keeps r in the same words (mera 'red', eer 'water', oor 'bamboo')",
     "∅ too (E. Tetun, Habun rui-n 'bone'), so the loss does not separate the two sides", "proto_ct_unclear"),
    ("05-11", "*-uR# > o", "Nuclear Central Timor (not Welaun)", "telor 'egg' (o, but R kept); Lakalei hiʔon, Idaté yiʔan 'tail'",
     "Unclear; the vowel is o in 'egg' and in Lakalei 'tail' (cf. Kemak hiʔo-r), but 'egg' keeps r",
     "Tetun tolun, Habun telin; but Midiki htelo", "nuclear_ct_unclear"),
    ("05-14", "*z > s", "Each language separately (Welaun s/d, Tokodede s/r)", "lal/lala 'path', huʔan/wari 'rain' (no s); arook/roon 'far' (r, cf. C. Mambae roo)",
     "Not shared in 'path' or 'rain'; 'far' has r on both sides", "d/y (Tetun dalan, dook; Habun yala); but s in Galolen, Iliʔuun, Tugun", "separate_ct_not_shared"),
    ("05-13", "*j > l", "Nuclear Central Timor (Welaun l/r)",
     "yila/ila 'how much', lelo 'sun', melu-k 'bile' (l); naran, maran, huran (r); inun (n)",
     "Partial (3 l, 3 r)", "r in Tetun, Habun, Eastern Timor; Galoli l/r, like Lakalei-Idate", "partial"),
    ("05-01", "*p = **p (a retention)", "Proto-CT retention",
     "aat 'four', yila 'how much', wai 'fire', nean 'teeth', hitu 'seven', mihis 'thin'",
     "Lakalei-Idate has the Timor-Babar innovation *p > h/∅", "h/∅ throughout Timor-Babar (and Welaun)",
     "ct_retention_li_tb"),
    ("05-15", "*b > h", "Mambae, Kemak, Liquiçá Tokodede only (Welaun f, Maubara Tokodede v)",
     "hatu 'stone', huan 'fruit', hula 'moon', hitu 'star', hahi 'pig'", "Shared, but not Proto-CT",
     "Galoli h; Tetun f; Habun and Eastern Timor w", "shared_not_proto_ct"),
    ("05-16", "*k > ∅", "Mambae, Kemak (Tokodede keeps k)", "utu 'louse', lau 'go', saen 'go up', ɔː '2sg', yiʔan 'tail'",
     "Shared, but not Proto-CT", "Galoli ∅; Tetun utu, ai, ó", "shared_not_proto_ct"),
    ("05-08", "*ma-p > b", "Central Timor", "butin 'white', banas 'hot', benu 'full'", "Shared, not exclusive",
     "Habun butin, Midiki buti, Naueti buta/benu, Waimaʔa buto; only Tetun has m", "shared_not_exclusive"),
    ("05-07", "word-final *ə > a", "Central Timor", "nean 'teeth', metan 'black', lalan 'inside'",
     "Shared, not exclusive", "Tetun laran, metan", "shared_not_exclusive"),
    ("05-12", "non-final *ə > e", "Central Timor", "telu 'three', telor 'egg', lelo 'sun'", "Shared, not exclusive",
     "Waimaʔa, Naueti, Midiki telu; Habun relen (Tetun o)", "shared_not_exclusive"),
    ("05-17", "*-ay > e, *-aw > o", "Central Timor", "mate 'die', ater 'liver', lelo 'sun', malaho 'rat' (but lau 'go')",
     "Shared, not exclusive", "Tetun mate, aten, loro, laho", "shared_not_exclusive"),
    ("05-10", "*d > r", "Central Timor", "raan, rius, roːn (r); lurik, larek (l)", "Shared, not exclusive", "Tetun r",
     "shared_not_exclusive"),
    ("05-18", "*w > b (Kemak), ∅ (Mambae)", "within Central Timor", "walu 'eight', wɛːr 'water' (w kept)", "Not shared",
     "w", "sub_ct_not_shared"),
    ("05-19, 05-20", "Kemak *t > ʧ; Kemak-Tokodede *n > ∅ with lengthening", "within Central Timor",
     "butin, hatu, banas, morin", "Not shared", "", "sub_ct_not_shared"),
    ("05-09", "**mb > b", "Central Timor", "", "No usable Lakalei-Idate data", "", "no_data"),
]

DIAG = {  # PMP target: (Central Timor-type reflexes, Timor-Babar-type reflexes, label)
    "p": ({"p", "f", "b"}, {"h", "∅", "ʔ", "w"}, "*p: retained p/f (CT) vs h/∅ (Timor-Babar)"),
    "ŋ": ({"g", "k"}, {"n"}, "*ŋ: > g/k (CT) vs > n (Timor-Babar)"),
    "j": ({"l"}, {"r"}, "*j: > l (Nuclear CT) vs > r (Timor-Babar)"),
    "b": ({"h"}, {"f", "w"}, "*b: > h (Mambae, Kemak, Liquiçá Tokodede) vs f/w (Tetun, Habu, Eastern Timor)"),
    "k": ({"∅", "ʔ"}, {"k", "kʰ", "kʼ"}, "*k: > ∅/ʔ vs k retained"),
}


def norm(s):
    s = "".join(c for c in unicodedata.normalize("NFD", str(s)) if not unicodedata.combining(c))
    return re.sub(r"[^a-zəɛɔɑŋʔɲʃʧ]", "", s.lower().replace("ː", ""))


def ned(a, b):
    a, b = norm(a), norm(b)
    if not a or not b:
        return 1.0
    d = np.arange(len(b) + 1)
    for i, ca in enumerate(a, 1):
        prev = d.copy()
        d[0] = i
        for j, cb in enumerate(b, 1):
            d[j] = min(prev[j] + 1, d[j - 1] + 1, prev[j - 1] + (ca != cb))
    return d[-1] / max(len(a), len(b))


def etym_key(e):
    return re.sub(r"[₀-₉*()\-\s]", "", str(e))


def tokens():
    ex = pd.read_csv(os.path.join(DER, "reflex_atlas", "expert_tokens.csv"))
    au = pd.read_csv(os.path.join(DER, "reflex_atlas", "automatic_tokens.csv"))
    ex["G"] = ex.Glottocode.map(lambda x: GROUP.get(str(x)[:8]))
    au["G"] = au.Lect_ID.map(lambda x: GROUP.get(str(x)[:8]))
    t = pd.concat([
        ex.assign(atlas="expert")[["atlas", "G", "Language", "Etymon", "Target", "Reflex", "Form"]]
          .rename(columns={"Language": "Lect"}),
        au.assign(atlas="automatic", Etymon="*" + au.PMP)[["atlas", "G", "Lect_ID", "Etymon", "Target", "Reflex", "Form"]]
          .rename(columns={"Lect_ID": "Lect"})])
    t = t[t.G.notna()].copy()
    t["Rf"] = t.Reflex.map(lambda x: "∅" if pd.isna(x) or x in ("-", "", "None") else x)
    t["k"] = t.Etymon.map(etym_key)
    tet = t[t.G == "Tetun"].groupby("k").Form.apply(list).to_dict()
    t["tetun_like"] = [G == "LI" and any(ned(f, x) <= NED_LOOKALIKE for x in tet.get(k, []))
                       for G, f, k in zip(t.G, t.Form, t.k)]
    return t


# Words the reflex atlases miss: (target, etymon, group, lect, reflexes, class, source). *puqun is tabulated for *q in
# table 04-15, not for *p; the Idaté forms are in D1 but fell outside the automatic atlas's alignment threshold.
EXTRA_WORDS = [
    ("p", "*puqun", "NCT", "Kemak", "p", "Central-Timor-type", "table 05-01 ai puun"),
    ("p", "*puqun", "NCT", "Tokodede", "p", "Central-Timor-type", "table 05-01 puu"),
    ("p", "*puqun", "NCT", "C. Mambae", "f", "Central-Timor-type", "table 05-01 fuu"),
    ("p", "*puqun", "Tetun", "E. Tetun", "h", "Timor-Babar-type", "table 04-15 huun"),
    ("p", "*puqun", "ET", "Waimaʔa", "h", "Timor-Babar-type", "table 04-15 hoʔo"),
    ("p", "*puqun", "LI", "Lakalei", "∅", "Timor-Babar-type", "table 04-15 ai uun; laka1255-tree-1"),
    ("p", "*puqun", "LI", "Idate", "∅", "Timor-Babar-type", "idat1237-tree-1 ɑi uːn"),
    ("p", "*nipən", "LI", "Idate", "∅", "Timor-Babar-type", "idat1237-teeth-1 nean"),
    # Addendum 21 (E65): words in D1, the tables or the full LexiRumah lists (which go beyond D1's 152 concepts) that
    # neither atlas had linked to these etyma for one side or the other. Rule: every word whose etymon is in the ACD or
    # the Grimes and Edwards tables. Left out: *paniki 'bat', whose whole first syllable is lost.
    ("ŋ", "*saŋapuluq", "LI", "Lakalei", "k", "Central-Timor-type", "D1 saˈkulu"),
    ("ŋ", "*saŋapuluq", "LI", "Idate", "n", "Timor-Babar-type", "D1 saˈnulu"),
    ("ŋ", "*saŋapuluq", "Tetun", "tetu1246", "n", "Timor-Babar-type", "D1 saˈnulu"),
    ("ŋ", "*saŋapuluq", "Habu", "habu1241", "n", "Timor-Babar-type", "D1 sanulu"),
    ("ŋ", "*naŋuy", "NCT", "kema1243 (nine lists)", "g", "Central-Timor-type", "LexiRumah nagi"),
    ("ŋ", "*naŋuy", "NCT", "tuku1254", "g", "Central-Timor-type", "LexiRumah nagi"),
    ("p", "*pusəj", "Tetun", "tetu1246", "h", "Timor-Babar-type", "LexiRumah husɑr"),
    ("p", "*pusəj", "ET", "waim1252", "h", "Timor-Babar-type", "LexiRumah huso"),
    ("p", "*pusəj", "LI", "Lakalei", "∅", "Timor-Babar-type", "LexiRumah uˈsar"),
    ("p", "*pusəj", "LI", "Idate", "∅", "Timor-Babar-type", "LexiRumah uˈsɑr; Ferreira usar"),
    ("p", "*putput", "NCT", "kema1243", "p", "Central-Timor-type", "LexiRumah puː 'blow'"),
    ("p", "*putput", "NCT", "tuku1254", "p", "Central-Timor-type", "LexiRumah pɔː"),
    ("p", "*putput", "NCT", "mamb1306", "p", "Central-Timor-type", "LexiRumah pua; fuː in five lists"),
    ("p", "*putput", "Tetun", "tetu1246", "h", "Timor-Babar-type", "LexiRumah huː"),
    ("p", "*putput", "ET", "waim1252", "h", "Timor-Babar-type", "LexiRumah huː"),
    ("p", "*putput", "LI", "Lakalei", "f", "Central-Timor-type", "LexiRumah fuː"),
    ("p", "*putput", "LI", "Idate", "p", "Central-Timor-type", "LexiRumah sɑˈpuː"),
    ("p", "*qapuR", "Tetun", "tetu1246", "h", "Timor-Babar-type", "LexiRumah ʔahu 'lime'"),
    ("p", "*qapuR", "ET", "waim1252", "∅", "Timor-Babar-type", "LexiRumah au"),
    ("p", "*qapuR", "Galoli", "galo1243", "∅", "Timor-Babar-type", "LexiRumah aur"),
    ("p", "*qapuR", "LI", "Lakalei", "∅", "Timor-Babar-type", "LexiRumah ʔaːur"),
    ("p", "*qapuR", "LI", "Idate", "∅", "Timor-Babar-type", "LexiRumah waˈʔur; Ferreira waur"),
    ("p", "*pia", "Habu", "habu1241", "h", "Timor-Babar-type", "D1 hian 'good'"),
    ("p", "*pia", "ET", "waim1252", "h", "Timor-Babar-type", "D1 hie"),
    ("p", "*pia", "ET", "naue1237", "h", "Timor-Babar-type", "D1 hia"),
    ("p", "*pia", "LI", "Lakalei", "∅", "Timor-Babar-type", "D1 ʔiyɑn"),
    ("p", "*pia", "LI", "Idate", "∅", "Timor-Babar-type", "D1 jian; Ferreira yian"),
    ("b", "*bituqən", "LI", "Lakalei", "h", "Central-Timor-type", "D1 hitu"),
    ("b", "*bituqən", "LI", "Idate", "h", "Central-Timor-type", "D1 hitu"),
    ("b", "*babuy", "LI", "Idate", "h", "Central-Timor-type", "table 04-16 hahi"),
    ("b", "*bulu", "Habu", "habu1241", "w", "Timor-Babar-type", "LexiRumah wulun"),
    ("b", "*bulu", "ET", "waim1252", "w", "Timor-Babar-type", "LexiRumah wulu"),
    ("b", "*bulu", "Tetun", "tetu1246", "f", "Timor-Babar-type", "LexiRumah fulun"),
    ("b", "*basəq", "NCT", "Kemak", "h", "Central-Timor-type", "table 05-18 hasa 'wash'"),
    ("b", "*basəq", "NCT", "Tokodede", "h", "Central-Timor-type", "kahasa"),
    ("b", "*basəq", "NCT", "C. Mambae", "h", "Central-Timor-type", "haes"),
    ("b", "*basəq", "Galoli", "galo1243", "h", "Central-Timor-type", "LexiRumah hase"),
    ("b", "*basəq", "Tetun", "tetu1246", "f", "Timor-Babar-type", "LexiRumah fɑse"),
    ("b", "*basəq", "ET", "waim1252", "w", "Timor-Babar-type", "LexiRumah wˀase"),
    ("b", "*basəq", "LI", "Lakalei", "h", "Central-Timor-type", "LexiRumah hasɛ"),
    ("b", "*basəq", "LI", "Idate", "h", "Central-Timor-type", "LexiRumah hase"),
    ("b", "*binahi", "NCT", "kema1243", "h", "Central-Timor-type", "LexiRumah hine 'woman', hɛːr 'wife'"),
    ("b", "*binahi", "NCT", "tuku1254", "h", "Central-Timor-type", "LexiRumah heː 'wife'"),
    ("b", "*binahi", "NCT", "mamb1306", "h", "Central-Timor-type", "LexiRumah hiːn 'woman'"),
    ("b", "*binahi", "Tetun", "tetu1246", "f", "Timor-Babar-type", "LexiRumah fɛːn 'wife'"),
    ("b", "*binahi", "ET", "waim1252", "w", "Timor-Babar-type", "LexiRumah wiː 'wife'"),
    ("b", "*binahi", "ET", "midi1237", "w", "Timor-Babar-type", "LexiRumah wiː 'wife'"),
    ("b", "*binahi", "LI", "Lakalei", "h", "Central-Timor-type", "LexiRumah hɛːn 'wife', hina 'woman'"),
    ("b", "*binahi", "LI", "Idate", "h", "Central-Timor-type", "LexiRumah mahiˈnɑn, mahiˈnak"),
    ("b", "*binəhiq", "NCT", "kema1243", "h", "Central-Timor-type", "LexiRumah hini 'seed'"),
    ("b", "*binəhiq", "NCT", "mamb1306", "h", "Central-Timor-type", "LexiRumah hiːn; fini in three lists"),
    ("b", "*binəhiq", "Galoli", "galo1243", "h", "Central-Timor-type", "LexiRumah hini"),
    ("b", "*binəhiq", "Tetun", "tetu1246", "f", "Timor-Babar-type", "LexiRumah fini"),
    ("b", "*binəhiq", "ET", "waim1252", "w", "Timor-Babar-type", "LexiRumah wine"),
    ("b", "*binəhiq", "LI", "Lakalei", "h", "Central-Timor-type", "LexiRumah hini"),
    ("b", "*binəhiq", "LI", "Idate", "h", "Central-Timor-type", "LexiRumah hini"),
]


def etymon_counts(audit):
    """One vote per reconstructed word. A word is informative if the majority of Nuclear Central Timor lects has the
    Central Timor-type reflex and the majority of the other Timor-Babar lects the Timor-Babar-type one."""
    extra = pd.DataFrame(EXTRA_WORDS, columns=["target", "etymon", "group", "lect", "reflexes", "reflex_class", "source"])
    a = pd.concat([audit, extra], ignore_index=True)
    a = a.assign(k=a.etymon.map(etym_key),
                     vote=a.reflex_class.map({"Central-Timor-type": 1, "Timor-Babar-type": -1}).fillna(0),
                     variety=a.lect.map(lambda x: "Lakalei" if x in ("Lakalei", "laka1255") else "Idaté"))

    def side(d):
        v = np.sign(d.vote.sum())
        return {1: "CT", -1: "TB"}.get(int(v), "")
    rows = []
    for (tgt, k), d in a.groupby(["target", "k"], sort=True):
        li = d[d.group == "LI"]
        if li.empty:
            continue
        nct, tbo = side(d[d.group == "NCT"]), side(d[d.group.isin(TB_OTHER)])
        rows.append(dict(target=tgt, etymon="*" + k, NCT=nct, TB_other=tbo, informative=nct == "CT" and tbo == "TB",
                         **{v: side(li[li.variety == v]) for v in ("Lakalei", "Idaté")},
                         **{v + "_reflexes": "; ".join(sorted(set(li[li.variety == v].reflexes)))
                            for v in ("Lakalei", "Idaté")}))
    return pd.DataFrame(rows)


def e58():
    coding = pd.DataFrame(CODING, columns=["GE_table", "change", "scope_in_CT", "Lakalei_Idate_forms", "LI_status",
                                           "Timor_Babar_comparanda", "class"])
    coding.to_csv(os.path.join(LIT, "e58_ct_innovations.csv"), index=False)
    t = tokens()
    rows = []
    etyma_audit = []
    for tgt, (cs, ts, lab) in DIAG.items():
        d = t[t.Target == tgt]
        # Preserve the underlying observations at the etymon level. Token counts can
        # overstate replication when several forms come from the same etymon.
        for (atlas, group, lect, etymon), part in d.groupby(
                ["atlas", "G", "Lect", "Etymon"], dropna=False, sort=True):
            reflexes = sorted(set(part.Rf.astype(str)))
            has_ct = any(reflex in cs for reflex in reflexes)
            has_tb = any(reflex in ts for reflex in reflexes)
            reflex_class = ("mixed" if has_ct and has_tb else
                            "Central-Timor-type" if has_ct else
                            "Timor-Babar-type" if has_tb else "other")
            etyma_audit.append(dict(
                target=tgt, atlas=atlas, group=group, lect=lect, etymon=etymon,
                reflexes="; ".join(reflexes), reflex_class=reflex_class,
                token_count=len(part), Tetun_like_token_count=int(part.tetun_like.sum())
            ))

        def cnt(s):
            return int(s.Rf.isin(cs).sum()), int(s.Rf.isin(ts).sum())
        nct, wel, gal, tbo = cnt(d[d.G == "NCT"]), cnt(d[d.G == "Welaun"]), cnt(d[d.G == "Galoli"]), cnt(d[d.G.isin(TB_OTHER)])
        li_all = cnt(d[d.G == "LI"])
        lf = d[(d.G == "LI") & (~d.tetun_like)]
        li = cnt(lf)
        rows.append(dict(character=lab, target=tgt, NCT_ct_tb=f"{nct[0]}:{nct[1]}", Welaun=f"{wel[0]}:{wel[1]}",
                         Galoli=f"{gal[0]}:{gal[1]}", TB_other=f"{tbo[0]}:{tbo[1]}", LI_all=f"{li_all[0]}:{li_all[1]}",
                         LI_non_Tetun_like=f"{li[0]}:{li[1]}",
                         LI_distinct_etyma=int(lf[lf.Rf.isin(cs | ts)].k.nunique()),
                         p_LI_vs_NCT=float(fisher_exact([list(li), list(nct)])[1]),
                         p_LI_vs_TB_other=float(fisher_exact([list(li), list(tbo)])[1])))
    tests = pd.DataFrame(rows)
    tests.to_csv(os.path.join(LIT, "e58_token_tests.csv"), index=False)
    audit = pd.DataFrame(etyma_audit).sort_values(
        ["target", "atlas", "group", "lect", "etymon"], kind="stable"
    )
    audit.to_csv(os.path.join(LIT, "e58_etyma_audit.csv"), index=False)
    words = etymon_counts(audit)
    words.to_csv(os.path.join(LIT, "e58_etymon_counts.csv"), index=False)
    word_tests = {}
    for tgt in DIAG:
        inf = words[(words.target == tgt) & words.informative]
        word_tests[tgt] = {}
        for v in ("Lakalei", "Idaté"):
            tb, n = int((inf[v] == "TB").sum()), int(inf[v].isin(["CT", "TB"]).sum())
            word_tests[tgt][v] = dict(TB_type=tb, informative_words=n,
                                      sign_test_p=float(binomtest(tb, n).pvalue) if n else None)
    summ = dict(
        note="Post hoc (Addendum 17, corrected by Addenda 19 and 27). Not part of the pre-registered decision, which stays 'unresolved'.",
        ct_changes_with_data=int((coding["class"] != "no_data").sum()),
        by_class=coding["class"].value_counts().to_dict(),
        proto_ct_innovations_tested=int(coding["class"].str.startswith("proto_ct_").sum()),
        proto_ct_innovations_not_shared_by_LI=int((coding["class"] == "proto_ct_not_shared").sum()),
        proto_ct_innovations_unclear=int((coding["class"] == "proto_ct_unclear").sum()),
        word_level_tests=word_tests,
        tetun_lookalike_threshold=NED_LOOKALIKE,
        li_tokens=int((t.G == "LI").sum()), li_tetun_like=int(t[t.G == "LI"].tetun_like.sum()),
        tests={r["target"]: {k: r[k] for k in ("NCT_ct_tb", "Galoli", "TB_other", "LI_non_Tetun_like",
                                               "LI_distinct_etyma", "p_LI_vs_NCT", "p_LI_vs_TB_other")} for r in rows},
        reading=("Lakalei-Idate lacks *ŋ > g/k, the main innovation defining Central Timor; *R > ∅ is unclear. "
                 "*z > s and *-uR > o are not Proto-Central-Timor (Addendum 27). Of eleven informative *p and *ŋ words, Idaté has the "
                 "Timor-Babar reflex in ten and Lakalei in nine; the exceptions are 'blow' in both (possibly sound-symbolic) and "
                 "Lakalei saˈkulu 'ten' (possibly a loan). Token p-values count one word many times and should not "
                 "be cited as evidence of strength. Its Central Timor-like *b > h and *k > ∅ are not "
                 "Proto-Central-Timor and occur in Galoli, though in *b's informative words (nine in Idaté, eight in Lakalei) it sides with Central "
                 "Timor. The evidence leans towards Timor-Babar and is provisional; "
                 "membership of Eastern Timor within Timor-Babar is not decided."))
    json.dump(summ, open(os.path.join(LIT, "e58_summary.json"), "w"), ensure_ascii=False, indent=1)
    print(tests[["target", "NCT_ct_tb", "Galoli", "TB_other", "LI_non_Tetun_like", "p_LI_vs_NCT", "p_LI_vs_TB_other"]]
          .to_string(index=False))
    print(coding["class"].value_counts().to_string())


def e59():
    ge = pd.read_csv(os.path.join(DER, "ge2026_tables", "forms.csv"))
    ge["Etymon"] = ge.Etymon.fillna("")
    mp = ge[ge.Etymon.isin(["*ma-putiq", "*ma-panas", "*ma-pənuq", "*ma-paqit"])]
    mp = mp[["Etymon", "Gloss", "Language", "Glottocode", "Form", "Table", "Caption"]].drop_duplicates(["Etymon", "Language", "Form"])
    mp["Group"] = mp.Glottocode.map(lambda x: GROUP.get(str(x)[:8], ""))
    mp.to_csv(os.path.join(LIT, "e59_ma_p.csv"), index=False)
    ex = pd.read_csv(os.path.join(DER, "audit", "exclusions.csv"))
    flagged = ex[ex.ID.isin(["idat1237-white-1", "idat1237-hot-1"])][["ID", "Form", "Code"]].to_dict("records")
    white = mp[mp.Etymon == "*ma-putiq"]
    out = dict(
        note="Post hoc (Addendum 17).",
        white_forms={r.Language: r.Form for r in white.itertuples()},
        initial_b_in_white=sorted(white[white.Form.str.match(r"^‹?(ba)?b[uú]")].Language.unique().tolist()),
        initial_m_in_white=sorted(white[white.Form.str.startswith("m")].Language.unique().tolist()),
        li_repeats=dict(hot="banas (Idaté, Lakalei)", full="na-beno (Idaté), benu (Lakalei)"),
        exclusions_flagged=flagged,
        verdict=("Idaté /butin/ 'white' is inherited by the regular *ma-p > b shared by Central Timor and the eastern "
                 "languages alike. Only Tetun has m-. Indonesian putih cannot give b-...-n. The LOAN-INDONESIAN "
                 "codes on idat1237-white-1 and idat1237-hot-1 are false positives caused by the [p] allophone of /b/ "
                 "in the Dawson transcription. Being regular on both sides, the item does not bear on C1. The "
                 "exclusions are left in place so the principal estimates stay as published."))
    json.dump(out, open(os.path.join(LIT, "e59_ma_p.json"), "w"), ensure_ascii=False, indent=1)
    print(out["initial_b_in_white"], out["initial_m_in_white"], len(flagged))


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("e58", "all"):
        e58()
    if what in ("e59", "all"):
        e59()
