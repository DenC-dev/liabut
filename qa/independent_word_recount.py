"""Independent recount of the *p, *ŋ and *b words for Lakalei and Idaté.

    python3 qa/independent_word_recount.py [path to a lexirumah-data clone]

Uses none of the study's reflex atlases or scripts. Every form below was read by hand from LexiRumah 3.0.1 (all concepts,
not only the 152 in D1) or from Grimes and Edwards (2026), marked "GE". The script stops if a LexiRumah form is not in
the source file. Each language, not each village list, has one vote. A word is informative if at least two of Mambae,
Kemak and Tokodede, and most of those with a cognate, have the Central Timor-type reflex, and most of the eastern
languages with a cognate (Tetun, Habu, Waima'a, Midiki, Naueti) have the other. Writes qa/independent_word_recount.csv.
"""
import csv
import os
import re
import sys
from collections import defaultdict
from math import comb

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEST, EAST = ("Mambae", "Kemak", "Tokodede"), ("Tetun", "Habu", "Waima'a", "Midiki", "Naueti")
FOCAL = ("Lakalei", "Idaté")
PREFIX = {"mamb1306": "Mambae", "kema1243": "Kemak", "tuku1254": "Tokodede", "tetu1245": "Tetun", "tetu1246": "Tetun",
          "habu1241": "Habu", "waim1252": "Waima'a", "midi1237": "Midiki", "naue1237": "Naueti", "galo1243": "Galoli",
          "laka1255": "Lakalei", "idat1237": "Idaté"}
CT_TYPE = {"p": {"p", "f"}, "ŋ": {"g", "k"}, "b": {"h"}}
TB_TYPE = {"p": {"h", "ʔ", "w", "∅"}, "ŋ": {"n"}, "b": {"f", "w"}}

# (sound, etymon, gloss, LexiRumah concept, etymology certain?, {language: "form reflex [GE]"})
WORDS = [
    ("p", "*əpat", "four", "four", True, {
        "Mambae": "paːt p", "Kemak": "paːt p", "Tokodede": "paːt p", "Tetun": "haːt h", "Habu": "haʔa h", "Waima'a": "kai_haː h",
        "Midiki": "kai+haː h", "Naueti": "kaihaː h", "Galoli": "ihaːt h", "Lakalei": "ʔaːt ∅", "Idaté": "aːt ∅"}),
    ("p", "*pija", "how much", "how_much_how_many", True, {
        "Mambae": "piːl p", "Kemak": "pila p", "Tokodede": "piːl p", "Tetun": "hira h", "Habu": "hira h", "Waima'a": "hire h",
        "Midiki": "kaihira h", "Naueti": "kaihira h", "Lakalei": "ʔila ∅", "Idaté": "ila ∅"}),
    ("p", "*hapuy", "fire", "fire", True, {
        "Mambae": "aːp p", "Kemak": "api p", "Tokodede": "api p", "Tetun": "ʔahi h", "Habu": "ahi h", "Lakalei": "wai w",
        "Idaté": "wai w"}),
    ("p", "*nipən", "teeth", "teeth", True, {
        "Mambae": "nipa p", "Kemak": "nipar p", "Tokodede": "nipa p", "Tetun": "nɛhan h", "Habu": "niʔin ʔ", "Waima'a": "nihi h",
        "Midiki": "niha h", "Naueti": "nihi h", "Galoli": "niːs ∅", "Lakalei": "nian ∅", "Idaté": "nean ∅"}),
    ("p", "*puqun", "trunk", "tree", True, {
        "Mambae": "ai_fuː f", "Kemak": "ʔai_puːn p", "Tokodede": "kai_puː p", "Tetun": "ʔai_huːn h", "Waima'a": "hoʔo h",
        "Midiki": "kai_hoʔo h", "Naueti": "hoʔo h GE", "Lakalei": "ʔai_ʔuːn ∅", "Idaté": "ai_uːn ∅"}),
    ("p", "*pusəj", "navel", "navel", True, {
        "Mambae": "pusaʔ p", "Kemak": "pusar p", "Tokodede": "kupusa p", "Tetun": "husar h", "Waima'a": "huso h",
        "Naueti": "wusa w", "Lakalei": "usar ∅", "Idaté": "usar ∅"}),
    ("p", "*pu", "blow", "to_blow", False, {  # possibly sound-symbolic; suggested by the parallel recount in pull request 6
        "Mambae": "pua p", "Kemak": "puː p", "Tokodede": "pɔː p", "Tetun": "huː h", "Waima'a": "huː h", "Lakalei": "fuː f",
        "Idaté": "sapuː p"}),
    ("ŋ", "*taliŋa", "ear", "ear", True, {
        "Mambae": "teliga g", "Kemak": "ligar g", "Tokodede": "təligi_rɔa g", "Habu": "hinan n", "Lakalei": "tina_rɔː n",
        "Idaté": "talina n"}),
    ("ŋ", "*ŋajan", "name", "name", True, {
        "Mambae": "gala g", "Kemak": "galar g", "Tokodede": "gala g", "Tetun": "naran n", "Habu": "naran n", "Waima'a": "nai n",
        "Midiki": "nain n", "Naueti": "nai n", "Lakalei": "naran n", "Idaté": "naran n"}),
    ("ŋ", "*naŋuy", "swim", "to_swim", True, {
        "Mambae": "naːn n", "Kemak": "nagi g", "Tokodede": "nagi g", "Tetun": "nani n", "Habu": "nani n", "Midiki": "nani n",
        "Lakalei": "nani n", "Idaté": "nani n"}),
    ("ŋ", "*sa-ŋa-puluq", "ten", "ten", True, {
        "Mambae": "saguːl g", "Kemak": "sapulu ∅", "Tokodede": "sagulu g", "Tetun": "sanulu n", "Habu": "sanulu n",
        "Galoli": "sanulu n", "Lakalei": "sakulu k", "Idaté": "sanulu n"}),
    ("b", "*batu", "stone", "stone", True, {
        "Mambae": "haːt h", "Kemak": "hatu h", "Tokodede": "hatu h", "Tetun": "fatuk f", "Habu": "watu w", "Waima'a": "watu w",
        "Midiki": "watu w", "Naueti": "watu w", "Galoli": "hatu h", "Lakalei": "hatuk h", "Idaté": "hatu h"}),
    ("b", "*bulan", "moon", "moon", True, {
        "Mambae": "hula h", "Kemak": "hula h", "Tokodede": "hula h", "Tetun": "fulan f", "Habu": "wulan w", "Waima'a": "wulo w",
        "Midiki": "wula w", "Naueti": "wula w", "Galoli": "hulan h", "Lakalei": "hul_kai h", "Idaté": "hula h"}),
    ("b", "*buaq", "fruit", "fruit", True, {
        "Mambae": "hua h", "Kemak": "huan h", "Tokodede": "kai_huː h", "Tetun": "fuan f", "Habu": "wuan w GE", "Waima'a": "wuo w",
        "Midiki": "wua w", "Naueti": "wua w", "Galoli": "huan h", "Lakalei": "huan h", "Idaté": "huan h"}),
    ("b", "*bituqən", "star", "star", True, {
        "Mambae": "hiːt h", "Kemak": "hitu h", "Tokodede": "hitu h", "Tetun": "fitun f", "Habu": "witun w", "Lakalei": "hitu h",
        "Idaté": "hitu h"}),
    ("b", "*bulu", "body hair, feather", "feather body_hair", True, {
        "Mambae": "hulu h", "Kemak": "hulur h", "Tokodede": "hulu h", "Tetun": "fulun f", "Habu": "wulun w", "Waima'a": "wulu w",
        "Midiki": "wulu w", "Naueti": "wulu w", "Lakalei": "hulun h", "Idaté": "huluk h"}),
    ("b", "*babuy", "pig", "pig", True, {
        "Mambae": "haɛh h", "Kemak": "ahi ∅", "Tokodede": "hahi h GE", "Tetun": "fahi f", "Habu": "wabi w GE", "Waima'a": "wau w",
        "Naueti": "wou w", "Galoli": "hahi h", "Idaté": "hahi h GE"}),
    ("b", "*binəhiq", "seed", "seed", False, {
        "Mambae": "hiːn h", "Kemak": "hini h", "Tokodede": "hiːni h", "Tetun": "fini f", "Waima'a": "wine w", "Galoli": "hini h",
        "Lakalei": "hini h", "Idaté": "hini h"}),
    ("b", "*basəq", "wash", "to_wash", False, {
        "Mambae": "haːs h", "Kemak": "hasa h", "Tokodede": "kahasa h", "Tetun": "fase f", "Waima'a": "wˀase w",
        "Galoli": "hase h", "Lakalei": "hasɛ h", "Idaté": "hase h"}),
    ("b", "*b<in>ahi", "wife, woman", "wife woman", False, {
        "Mambae": "hiːn h", "Kemak": "hine h", "Tokodede": "heː h", "Tetun": "fɛːn f", "Waima'a": "wiː w", "Midiki": "wiː w",
        "Lakalei": "hɛːn h", "Idaté": "mahinak h"}),
]


def clean(s):
    return re.sub("[ˈˌʰ]", "", s).replace("ɑ", "a").replace("+", "_")


def source_forms(path):
    out = defaultdict(set)
    with open(os.path.join(path, "cldf", "forms.csv"), encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh):
            lang = PREFIX.get(r["Lect_ID"][:8])
            if lang:
                f = clean(r["Form"])
                out[lang, r["Concept_ID"]] |= {f, *f.split("_")}
    return out


def kind(sound, reflex):
    return "CT" if reflex in CT_TYPE[sound] else "TB" if reflex in TB_TYPE[sound] else "other"


def sign_p(k, n):
    return min(1.0, 2 * sum(comb(n, i) for i in range(max(k, n - k), n + 1)) / 2 ** n)


def main():
    src = source_forms(sys.argv[1] if len(sys.argv) > 1 else os.path.join(REPO, "data", "upstream", "lexirumah"))
    rows = []
    for sound, etymon, gloss, concepts, certain, forms in WORDS:
        votes = {}
        for lang, text in forms.items():
            form, reflex, *ge = text.split()
            if not ge and not any(clean(form) in src[lang, c] for c in concepts.split()):
                raise ValueError(f"{lang} {form} '{gloss}' is not in LexiRumah")
            votes[lang] = kind(sound, reflex)
        w, e = [votes[x] for x in WEST if x in votes], [votes[x] for x in EAST if x in votes]
        informative = w.count("CT") >= 2 and w.count("CT") > len(w) / 2 and e.count("TB") > len(e) / 2
        rows.append(dict(sound="*" + sound, etymon=etymon, gloss=gloss, etymology="clear" if certain else "to be checked",
                         west_CT_type=f"{w.count('CT')}/{len(w)}", east_other_type=f"{e.count('TB')}/{len(e)}",
                         informative=informative, **{x: votes.get(x, "") for x in FOCAL}, Galoli=votes.get("Galoli", ""),
                         forms="; ".join(f"{k} {v}" for k, v in forms.items())))
    with open(os.path.join(REPO, "qa", "independent_word_recount.csv"), "w", encoding="utf-8", newline="") as fh:
        out = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(rows)
    for r in rows:
        print(*(r[k] for k in ("sound", "etymon", "gloss", "west_CT_type", "east_other_type", "informative", *FOCAL, "Galoli")))
    for label, keep in (("clear etymologies", ("clear",)), ("all", ("clear", "to be checked"))):
        for sound in ("*p", "*ŋ", "*b"):
            for x in FOCAL:
                v = [r[x] for r in rows if r["sound"] == sound and r["informative"] and r["etymology"] in keep and r[x]]
                print(f"{label}: {sound} {x}: {v.count('TB')} of {len(v)} with Timor-Babar, sign test p = {sign_p(v.count('TB'), len(v)):.3f}")


if __name__ == "__main__":
    main()
