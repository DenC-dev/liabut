"""E75: which language shares most sound changes with Lakalei and Idaté? (Addendum 32)

    python3 src/56_addendum32_neighbours.py      -> results/literature/e75_neighbours.json
"""
import csv
import json
import os
import random
from collections import Counter, defaultdict

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FOCAL = ("laka1255", "idat1237", "idat1237-cribas")
OTHERS = {"Galoli": "galo1243", "Mambae": "mamb1306", "Kemak": "kema1243", "Tokodede": "tuku1254",
          "Welaun": "west2547", "Tetun": "tetu124", "Habu": "habu1241", "Midiki": "midi1237", "Waimaʔa": "waim1252",
          "Naueti": "naue1237", "Daduʔa": "dadu1237", "Iliʔuun": ("eray1237", "ilma1240")}
KEPT = {"p": "labial stop", "b": "labial stop", "t": "coronal stop", "d": "coronal stop", "k": "velar stop",
        "g": "velar stop", "s": "sibilant", "m": "m", "n": "n", "ŋ": "ŋ", "ñ": "ɲ", "l": "l", "R": "rhotic",
        "r": "rhotic", "w": "w", "y": "y"}   # *j, *z and *c count as changed whatever the outcome
N, SEED = 10000, 20261228


def distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        new = [i]
        for j, y in enumerate(b, 1):
            new.append(min(row[j] + 1, new[-1] + 1, row[j - 1] + (x != y)))
        row = new
    return row[-1] / max(len(a), len(b), 1)


def load():
    votes, forms = defaultdict(lambda: defaultdict(Counter)), defaultdict(lambda: defaultdict(set))
    with open(os.path.join(REPO, "derived", "reflex_atlas", "automatic_tokens.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            names = [r["Lect_ID"]] if r["Lect_ID"] in FOCAL else \
                [n for n, code in OTHERS.items() if r["Lect_ID"].startswith(code)]
            for n in names:
                forms[n][r["Key"]].add(r["Form"])
                if r["Target"] not in "qh":
                    votes[n][(r["Key"], r["Index"], r["Target"])][r["Class"]] += 1
    major = defaultdict(dict)
    for n, d in votes.items():
        for k, c in d.items():
            top = c.most_common(2)
            if len(top) == 1 or top[0][1] > top[1][1]:
                major[n][k] = top[0][0]
    return major, forms


def rank(major, focal, keep):
    slots = {k: v for k, v in major[focal].items() if v != KEPT.get(k[2]) and keep(k)}
    hits = {o: {k: major[o][k] == v for k, v in slots.items() if k in major[o]} for o in OTHERS}
    hits = {o: h for o, h in hits.items() if len(h) >= 15}
    if not hits:
        return {}   # too few shared votes for any language
    words = sorted({k[0] for k in slots})
    by_word = {o: {w: [sum(x), len(x)] for w in words if (x := [v for k, v in h.items() if k[0] == w])}
               for o, h in hits.items()}
    rng, first = random.Random(SEED), Counter()
    for _ in range(N):
        draw = Counter(rng.choices(words, k=len(words)))
        rate = {}
        for o, d in by_word.items():
            n = sum(m * d[w][1] for w, m in draw.items() if w in d)
            rate[o] = sum(m * d[w][0] for w, m in draw.items() if w in d) / n if n else 0
        best = max(rate.values())
        tied = [o for o in rate if rate[o] == best]
        for o in tied:
            first[o] += 1 / len(tied)
    table = {o: {"same": sum(h.values()), "of": len(h), "rate": round(sum(h.values()) / len(h), 3),
                 "first": round(first[o] / N, 3)} for o, h in hits.items()}
    return dict(sorted(table.items(), key=lambda t: -t[1]["rate"]))


if __name__ == "__main__":
    major, forms = load()
    out = {}
    for focal in FOCAL:
        near_tetun = {w for w in forms[focal] if any(
            distance(a, b) <= 0.2 for a in forms[focal][w] for b in forms["Tetun"].get(w, ()))}
        out[focal] = {"all": rank(major, focal, lambda k: True),
                      "without_p_b": rank(major, focal, lambda k: k[2] not in "pb"),
                      "without_tetun_like": rank(major, focal, lambda k: k[0] not in near_tetun)}
    with open(os.path.join(REPO, "results", "literature", "e75_neighbours.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    for focal, d in out.items():
        for name, t in d.items():
            print(focal, name, " ".join(f"{o} {v['same']}/{v['of']}={v['rate']} ({v['first']})" for o, v in t.items()))
