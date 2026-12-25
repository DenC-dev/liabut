"""E76: words that only Lakalei and Idaté share (Addendum 33, step 1)

    python3 src/57_addendum33_shared_words.py PATH_TO_LEXIRUMAH_CLONE

-> results/literature/e76_candidates.csv, results/literature/e76_pairs.csv
"""
import csv
import itertools
import os
import random
import sys
import unicodedata
from collections import defaultdict

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLDF = os.path.join(sys.argv[1], "cldf")
OUT = os.path.join(REPO, "results", "literature")
WEST, EAST, SOUTH, NORTH = 122.7, 127.6, -11.0, -7.4
N, SEED = 1000, 20261229


def simplify(form):
    text = unicodedata.normalize("NFD", form.lower())
    return "".join(c for c in text if unicodedata.category(c) == "Ll" and c != "ʔ")


def distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        new = [i]
        for j, y in enumerate(b, 1):
            new.append(min(row[j] + 1, new[-1] + 1, row[j - 1] + (x != y)))
        row = new
    return row[-1] / max(len(a), len(b))


CACHE = {}


def near(a, b, limit):
    key = (a, b) if a < b else (b, a)
    if key not in CACHE:
        CACHE[key] = distance(*key)
    return CACHE[key] <= limit


def table(name):
    with open(os.path.join(CLDF, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def exclusive(words, concept, a, b, forms_b=None):
    """Forms of a and b for the concept that match each other and nothing elsewhere, or None."""
    entry = words[concept]
    others = [l for l in entry if l not in (a, b)]
    if len(others) < 15:
        return None
    for x, y in itertools.product(sorted(entry.get(a, ())), sorted(forms_b if forms_b is not None else entry.get(b, ()))):
        if near(x, y, 0.4) and not any(near(z, w, 0.5) for l in others for z in entry[l] for w in (x, y)):
            return x, y
    return None


if __name__ == "__main__":
    language, austronesian = {}, set()
    for r in table("lects.csv"):
        if r["Latitude"] and SOUTH <= float(r["Latitude"]) <= NORTH and WEST <= float(r["Longitude"]) <= EAST:
            language[r["ID"]] = r["ID"].split("-")[0]
            if r["Family"] == "Austronesian":
                austronesian.add(r["ID"].split("-")[0])
    words = defaultdict(lambda: defaultdict(set))
    for r in table("forms.csv"):
        if r["Lect_ID"] in language:
            form = simplify(r["Form"])
            if len(form) >= 3:
                words[r["Concept_ID"]][language[r["Lect_ID"]]].add(form)

    a, b = "laka1255", "idat1237"
    shared = sorted(c for c in words if a in words[c] and b in words[c])
    found = {c: p for c in shared if (p := exclusive(words, c, a, b))}
    rng, counts = random.Random(SEED), []
    for _ in range(N):
        order = rng.sample(shared, len(shared))
        counts.append(sum(exclusive(words, c, a, b, words[o][b]) is not None for c, o in zip(shared, order)))
    with open(os.path.join(OUT, "e76_candidates.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["Concept", "Lakalei", "Idate"])
        w.writerows([c, *p] for c, p in found.items())
    print(len(shared), "shared concepts,", len(found), "found nowhere else; shuffled: mean",
          sum(counts) / N, "max", max(counts))
    for c, p in found.items():
        print(" ", c, *p)

    pairs = []
    for x, y in itertools.combinations(sorted(austronesian), 2):
        both = [c for c in words if x in words[c] and y in words[c] and len(words[c]) >= 17]
        if len(both) >= 150:
            n = sum(exclusive(words, c, x, y) is not None for c in both)
            pairs.append([x, y, len(both), n, round(n / len(both), 4)])
    pairs.sort(key=lambda p: -p[4])
    with open(os.path.join(OUT, "e76_pairs.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["Language_1", "Language_2", "Shared_concepts", "Found_nowhere_else", "Share"])
        w.writerows(pairs)
    print(len(pairs), "pairs; Lakalei-Idaté rank", 1 + [set(p[:2]) for p in pairs].index({a, b}))
    for p in pairs[:14]:
        print(" ", *p)
