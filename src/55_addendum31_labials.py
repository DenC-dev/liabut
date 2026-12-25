"""E74: is there a variety with h for both *b and *p at the start of a word? (Addendum 31, tests 3 to 5)

Reads LexiRumah 3.0.1 (e10af03) and derived/reflex_atlas/expert_tokens.csv.
Writes results/literature/e74_scan.csv and e74_space.json.

    python3 src/55_addendum31_labials.py /path/to/lexirumah-data
"""
import csv
import itertools
import json
import math
import os
import re
import sys
import unicodedata
from collections import defaultdict

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(REPO, "results", "literature")
V = "aeiouəɛɔɪʊæɐ"
# concept -> (etymon, target, what follows the target consonant). The first consonant is captured.
WORDS = {
    "stone": ("*batu", "b", r"[ao]u?t"), "moon": ("*bulan", "b", r"[uo]i?l"), "fruit": ("*buaq", "b", r"[uow]a"),
    "pig": ("*babuy", "b", r"[aeə]+[bvwfhʔβɸ]?[iueɛ]"), "star": ("*bituqən", "b", r"i[tu]+"),
    "body_hair": ("*bulu", "b", r"ul"), "feather": ("*bulu", "b", r"ul"), "price": ("*bəli", "b", r"[eəo]li"),
    "how_much_how_many": ("*pija", "p", r"i[lrdɗ ]"), "navel": ("*pusəj", "p", r"u[sʃh]"),
    "tree": ("*puqun", "p", r"u[uʔ]*n?$"), "banana": ("*punti", "p", r"u[nd]"), "turtle": ("*pəñu", "p", r"[eəo][nɲ]"),
    "to_choose": ("*piliq", "p", r"ili"), "to_shoot": ("*panaq", "p", r"ana"), "stingray": ("*paRih", "p", r"a[rlhi]"),
    "mango": ("*pahuq", "p", r"a[uos]"), "rice_plant": ("*pajay", "p", r"a[rl][eai]"),
}
CONSONANTS = "pbfvwhɸβʔmkgtdnŋ"


def write_csv(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def plain(form):
    s = unicodedata.normalize("NFD", form).replace("ɑ", "a").replace("ː", "").replace(":", "")
    return "".join(c for c in s if c not in "ˈˌ+-ʰ" and not unicodedata.combining(c))


def onset(form, rest):
    """The consonant before the first match of `rest`, or '' if the target is lost."""
    for word in re.split(r"[_ ]", plain(form)):
        m = re.search(rf"(?:^|(?<=[{V}{CONSONANTS}]))([{CONSONANTS}]?)({rest})", word)
        if m and m.start() <= 3:
            return m.group(1)
    return None


def km(a, b):
    p1, p2, dl = math.radians(a[0]), math.radians(b[0]), math.radians(b[1] - a[1])
    return 6371 * math.acos(min(1, math.sin(p1) * math.sin(p2) + math.cos(p1) * math.cos(p2) * math.cos(dl)))


def scan(root):
    lects = {r["ID"]: r for r in csv.DictReader(open(os.path.join(root, "cldf", "lects.csv"), encoding="utf-8"))}
    found = defaultdict(lambda: {"b": {}, "p": {}})
    for r in csv.DictReader(open(os.path.join(root, "cldf", "forms.csv"), encoding="utf-8")):
        if r["Concept_ID"] in WORDS and lects[r["Lect_ID"]]["Family"] == "Austronesian":
            etymon, target, rest = WORDS[r["Concept_ID"]]
            c = onset(r["Form"], rest)
            if c is not None:
                found[r["Lect_ID"]][target].setdefault(etymon, (c or "∅", r["Form"]))
    rows = []
    for lect, d in sorted(found.items()):
        h = {t: sum(1 for c, _ in d[t].values() if c == "h") for t in "bp"}
        rows.append({
            "Lect_ID": lect, "Name": lects[lect]["Name"], "b_words": len(d["b"]), "b_h": h["b"],
            "p_words": len(d["p"]), "p_h": h["p"], "both_h": h["b"] >= 2 and h["p"] >= 2,
            "b_forms": "; ".join(f"{e} {f}" for e, (_, f) in d["b"].items()),
            "p_forms": "; ".join(f"{e} {f}" for e, (_, f) in d["p"].items())})
    write_csv(os.path.join(OUT, "e74_scan.csv"), rows)
    return lects, rows


# Test 4: groups accepted by Grimes and Edwards (2026) and split by *b > h. Coordinates: their Appendix A, except
# the two Tokodede varieties (the towns they are named after) and Lakalei, Idaté, Mambae and Kemak (LexiRumah).
SPLIT = {
    "Tokodede": {"Maubara": ("v", -8.612, 125.206), "Liquiçá": ("h", -8.588, 125.342)},
    "Atauro": {"Raklungu": ("h", -8.28, 125.58), "Hresuk": ("h", -8.23, 125.58), "Rasua": ("w", -8.19, 125.60),
               "Daduʔa": ("w", -8.50, 125.89)},
    "Wetar-Galolen": {"Iliʔuun": ("h", -7.84, 125.90), "Galolen": ("h", -8.57, 126.02),
                      "Talur": ("h", -7.89, 126.34), "Aputai": ("f", -7.74, 126.24),
                      "Perai": ("f", -7.62, 126.58), "Tugun": ("f", -7.73, 126.70)},
}
FOCAL = ("laka1255", "idat1237", "idat1237-cribas")


def split_test(lects):
    fixed = [r for k, r in lects.items() if k in FOCAL or k.startswith(("mamb1306", "kema1243"))]
    outside = [(float(r["Latitude"]), float(r["Longitude"])) for r in fixed]
    names = [(g, v) for g in SPLIT for v in SPLIT[g]]
    at = {(g, v): SPLIT[g][v][1:] for g, v in names}

    def stat(h):
        near = [min([km(at[x], p) for p in outside] + [km(at[x], at[y]) for y in h if y[0] != x[0]]) for x in h]
        return sum(near) / len(near)

    observed = tuple(x for x in names if SPLIT[x[0]][x[1]][0] == "h")
    ways = [itertools.combinations([(g, v) for v in SPLIT[g]], sum(d[0] == "h" for d in SPLIT[g].values()))
            for g in SPLIT]
    null = [stat(sum(w, ())) for w in itertools.product(*ways)]
    return result(stat(observed), null)


def result(observed, null):
    return {"observed_km": round(observed, 1), "null_mean_km": round(sum(null) / len(null), 1), "ways": len(null),
            "p": round(sum(x <= observed + 1e-9 for x in null) / len(null), 4)}


def mambae_test(lects, extra=()):
    f = {"Claul", "Caile", "Cliqu", "Chatu", "Slete"}   # 'four' and 'fire' have f in these, p in the rest
    names = ["NWbar", "NWhat", "NWrai", "Claul", "Caile", "Cliqu", "Chatu", "Sudo", "Slete", "Sbeta", *extra]
    pos = {n: lects["mamb1306-" + n if n != "Ainaro" else "mamb1306"] for n in names}
    focal = [(float(lects[k]["Latitude"]), float(lects[k]["Longitude"])) for k in FOCAL]
    d = {n: min(km((float(r["Latitude"]), float(r["Longitude"])), q) for q in focal) for n, r in pos.items()}
    null = [sum(d[n] for n in c) / len(f) for c in itertools.combinations(names, len(f))]
    out = result(sum(d[n] for n in f) / len(f), null)
    out["km"] = {n: [round(x, 1), "f" if n in f else "p"] for n, x in sorted(d.items(), key=lambda t: t[1])}
    return out


if __name__ == "__main__":
    lects, rows = scan(sys.argv[1])
    out = {"varieties": len(rows), "b_h_in_two_words": sum(r["b_h"] >= 2 for r in rows),
           "p_h_in_two_words": sum(r["p_h"] >= 2 for r in rows), "both": [r["Lect_ID"] for r in rows if r["both_h"]],
           "test4_split_groups": split_test(lects), "test5_mambae": mambae_test(lects),
           "test5_with_ainaro": mambae_test(lects, ("Ainaro",))}
    with open(os.path.join(OUT, "e74_space.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    print(json.dumps(out, indent=1, ensure_ascii=False))
