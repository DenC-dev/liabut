#!/usr/bin/env python3
"""Leakage-aware pairwise cognate evaluation and uncertainty review queue.

This is a separate diagnostic model, not a replacement for the preregistered
LexStat/SCA analysis. It trains on confident ABVD expert judgments and tests
generalization under (1) leave-one-lect-out validation and (2) five-fold
concept-held-out validation. No pair from a held-out lect or concept enters
that fold's training data.

Run: python qa/heldout_cognate_evaluation.py
"""
from __future__ import annotations

import csv
import json
import math
from collections import defaultdict
from itertools import combinations
from pathlib import Path

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    average_precision_score,
    brier_score_loss,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import KFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[1]
VOWELS = set("aeiouəɛɔɐɪʊʌœøɨɯɤɑæɐ")
EPS = 1e-9


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def edit_distance(a: tuple[str, ...], b: tuple[str, ...]) -> int:
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(cur[-1] + 1, prev[j] + 1, prev[j - 1] + (x != y)))
        prev = cur
    return prev[-1]


def lcs_length(a: tuple[str, ...], b: tuple[str, ...]) -> int:
    prev = [0] * (len(b) + 1)
    for x in a:
        cur = [0]
        for j, y in enumerate(b, 1):
            cur.append(prev[j - 1] + 1 if x == y else max(prev[j], cur[-1]))
        prev = cur
    return prev[-1]


def dice(a: list[str], b: list[str]) -> float:
    from collections import Counter
    ca, cb = Counter(a), Counter(b)
    denom = sum(ca.values()) + sum(cb.values())
    if not denom:
        return 1.0
    overlap = sum((ca & cb).values())
    return 2.0 * overlap / denom


def features(a: tuple[str, ...], b: tuple[str, ...]) -> list[float]:
    # Symmetric, language-agnostic features. No language identity or cognate
    # labels are available to the classifier.
    la, lb = len(a), len(b)
    scale = max(la, lb, 1)
    lev = edit_distance(a, b)
    lcs = lcs_length(a, b)
    va = tuple(x for x in a if x.lower() in VOWELS)
    vb = tuple(x for x in b if x.lower() in VOWELS)
    ba = [a[i] + " " + a[i + 1] for i in range(max(0, la - 1))]
    bb = [b[i] + " " + b[i + 1] for i in range(max(0, lb - 1))]
    ca = [x for x in a if x.lower() not in VOWELS]
    cb = [x for x in b if x.lower() not in VOWELS]
    return [
        1.0 - lev / scale,
        lcs / scale,
        dice(list(a), list(b)),
        dice(ba, bb),
        dice(ca, cb),
        1.0 if la and lb and a[0] == b[0] else 0.0,
        1.0 if la and lb and a[-1] == b[-1] else 0.0,
        min(la, lb) / scale,
        1.0 - abs(la - lb) / scale,
        1.0 - edit_distance(va, vb) / max(len(va), len(vb), 1),
    ]


FEATURE_NAMES = [
    "normalized_edit_similarity", "normalized_lcs", "segment_multiset_dice",
    "segment_bigram_dice", "consonant_multiset_dice", "same_initial",
    "same_final", "length_ratio", "length_similarity", "vowel_sequence_similarity",
]


def metrics(y_true: np.ndarray, probs: np.ndarray) -> dict:
    pred = probs >= 0.5
    return {
        "pairs": int(len(y_true)),
        "positive_pairs": int(y_true.sum()),
        "positive_rate": round(float(y_true.mean()), 6),
        "precision_at_0_5": round(float(precision_score(y_true, pred, zero_division=0)), 6),
        "recall_at_0_5": round(float(recall_score(y_true, pred, zero_division=0)), 6),
        "f1_at_0_5": round(float(f1_score(y_true, pred, zero_division=0)), 6),
        "average_precision": round(float(average_precision_score(y_true, probs)), 6),
        "roc_auc": round(float(roc_auc_score(y_true, probs)), 6),
        "brier_score": round(float(brier_score_loss(y_true, probs)), 6),
    }


def calibration_bins(y_true: np.ndarray, probs: np.ndarray, bins: int = 10) -> list[dict]:
    out = []
    edges = np.linspace(0.0, 1.0, bins + 1)
    for i in range(bins):
        mask = (probs >= edges[i]) & (
            probs < edges[i + 1] if i < bins - 1 else probs <= edges[i + 1]
        )
        if mask.any():
            out.append({
                "lower": round(float(edges[i]), 2),
                "upper": round(float(edges[i + 1]), 2),
                "n": int(mask.sum()),
                "mean_predicted": round(float(probs[mask].mean()), 6),
                "observed_positive_rate": round(float(y_true[mask].mean()), 6),
            })
    return out


def fit_predict(x_train: np.ndarray, y_train: np.ndarray, x_test: np.ndarray) -> np.ndarray:
    if len(set(y_train.tolist())) < 2:
        raise ValueError("A validation fold's training data contains only one class.")
    model = make_pipeline(
        StandardScaler(),
        LogisticRegression(C=1.0, max_iter=2000, solver="lbfgs", random_state=1234),
    )
    model.fit(x_train, y_train)
    return model.predict_proba(x_test)[:, 1]


def main() -> None:
    forms = read_csv(ROOT / "data/d2/forms.csv")
    expert = read_csv(ROOT / "data/d2/cognates_expert.csv")
    lect_meta = {r["ID"]: r["Name"] for r in read_csv(ROOT / "data/d2/lects.csv")}
    form_by_id = {r["ID"]: r for r in forms}
    labels: dict[str, set[str]] = defaultdict(set)
    doubtful_rows = 0
    for row in expert:
        if row.get("Doubt", "").strip().lower() == "true":
            doubtful_rows += 1
            continue
        if row["Form_ID"] in form_by_id:
            labels[row["Form_ID"]].add(row["Cognateset_ID"])

    # Build one observation per cross-lect form pair within a concept.
    by_concept: dict[str, list[str]] = defaultdict(list)
    for form_id in labels:
        by_concept[form_by_id[form_id]["Concept_ID"]].append(form_id)

    records = []
    for concept, ids in sorted(by_concept.items()):
        for left, right in combinations(sorted(ids), 2):
            a, b = form_by_id[left], form_by_id[right]
            if a["Lect_ID"] == b["Lect_ID"]:
                continue
            sa = tuple(a["Segments"].split())
            sb = tuple(b["Segments"].split())
            if not sa or not sb:
                continue
            records.append({
                "left": left,
                "right": right,
                "concept": concept,
                "left_lect": a["Lect_ID"],
                "right_lect": b["Lect_ID"],
                "x": features(sa, sb),
                "y": int(bool(labels[left] & labels[right])),
            })

    if len(records) < 100 or len({r["y"] for r in records}) < 2:
        raise SystemExit("Insufficient cross-lect expert pairs for held-out evaluation.")

    X = np.asarray([r["x"] for r in records], dtype=float)
    y = np.asarray([r["y"] for r in records], dtype=int)
    pair_keys = [(r["left"], r["right"]) for r in records]
    pair_index = {key: i for i, key in enumerate(pair_keys)}
    lects = sorted({r["left_lect"] for r in records} | {r["right_lect"] for r in records})
    concepts = sorted({r["concept"] for r in records})

    # Leave-one-lect-out: no form from the held-out lect is used for fitting.
    # A pair can be evaluated in two folds if both lects are held out in turn;
    # its fold probabilities are averaged before pooled metrics are computed.
    loo_predictions: dict[tuple[str, str], list[float]] = defaultdict(list)
    loo_fold_rows = []
    for lect in lects:
        test_idx = [
            i for i, r in enumerate(records)
            if lect in (r["left_lect"], r["right_lect"])
        ]
        train_idx = [
            i for i, r in enumerate(records)
            if lect not in (r["left_lect"], r["right_lect"])
        ]
        if not test_idx or not train_idx:
            continue
        probs = fit_predict(X[train_idx], y[train_idx], X[test_idx])
        for idx, p in zip(test_idx, probs):
            loo_predictions[pair_keys[idx]].append(float(p))
        loo_fold_rows.append({
            "held_out_lect": lect,
            "held_out_lect_name": lect_meta.get(lect, lect),
            "train_pairs": len(train_idx),
            "test_pairs": len(test_idx),
            **metrics(y[test_idx], probs),
        })

    loo_y, loo_p = [], []
    for key, ps in loo_predictions.items():
        idx = pair_index[key]
        loo_y.append(y[idx])
        loo_p.append(float(np.mean(ps)))
    loo_y, loo_p = np.asarray(loo_y), np.asarray(loo_p)
    loo_result = {
        "design": "leave-one-lect-out; training pairs exclude the held-out lect entirely",
        "pooled_pair_metrics": metrics(loo_y, loo_p),
        "calibration_bins": calibration_bins(loo_y, loo_p),
        "folds": loo_fold_rows,
        "unique_pairs": len(loo_y),
        "note": "Pairs involving two held-out lects receive one prediction from each corresponding fold; those probabilities are averaged. Pair observations share forms and cognate sets, so metrics are descriptive, not independent-sample inferential tests.",
    }

    # Five-fold concept-held-out: no cognate set or form from a held-out
    # concept appears in training, since cognate labels are concept-specific.
    kf = KFold(n_splits=5, shuffle=True, random_state=1234)
    concept_to_rows: dict[str, list[int]] = defaultdict(list)
    for i, r in enumerate(records):
        concept_to_rows[r["concept"]].append(i)
    concept_pred: dict[int, float] = {}
    concept_folds = []
    for fold, (train_concept_idx, test_concept_idx) in enumerate(kf.split(concepts), 1):
        train_concepts = {concepts[i] for i in train_concept_idx}
        test_concepts = {concepts[i] for i in test_concept_idx}
        train_idx = [i for c in train_concepts for i in concept_to_rows[c]]
        test_idx = [i for c in test_concepts for i in concept_to_rows[c]]
        probs = fit_predict(X[train_idx], y[train_idx], X[test_idx])
        for idx, p in zip(test_idx, probs):
            concept_pred[idx] = float(p)
        concept_folds.append({
            "fold": fold,
            "held_out_concepts": sorted(test_concepts),
            "train_pairs": len(train_idx),
            "test_pairs": len(test_idx),
            **metrics(y[test_idx], probs),
        })
    concept_indices = sorted(concept_pred)
    concept_y = y[concept_indices]
    concept_p = np.asarray([concept_pred[i] for i in concept_indices])
    concept_result = {
        "design": "five-fold concept-held-out; all forms and cognate judgments for test concepts are excluded from training",
        "pooled_pair_metrics": metrics(concept_y, concept_p),
        "calibration_bins": calibration_bins(concept_y, concept_p),
        "folds": concept_folds,
        "unique_pairs": len(concept_y),
        "note": "This tests transfer to unseen concepts. Pairs share lects and forms across concepts, so pair-level metrics are descriptive.",
    }

    # Train the final diagnostic model on all confident expert pairs and rank
    # unadjudicated cross-lect pairs by proximity to p=0.5 for human review.
    full_model = make_pipeline(
        StandardScaler(),
        LogisticRegression(C=1.0, max_iter=2000, solver="lbfgs", random_state=1234),
    )
    full_model.fit(X, y)
    judged_pairs = {tuple(sorted(k)) for k in pair_keys}
    all_by_concept: dict[str, list[str]] = defaultdict(list)
    for form in forms:
        all_by_concept[form["Concept_ID"]].append(form["ID"])
    candidates = []
    for concept, ids in sorted(all_by_concept.items()):
        for left, right in combinations(sorted(ids), 2):
            a, b = form_by_id[left], form_by_id[right]
            if a["Lect_ID"] == b["Lect_ID"] or tuple(sorted((left, right))) in judged_pairs:
                continue
            sa, sb = tuple(a["Segments"].split()), tuple(b["Segments"].split())
            if not sa or not sb:
                continue
            x = np.asarray([features(sa, sb)], dtype=float)
            p = float(full_model.predict_proba(x)[0, 1])
            candidates.append({
                "concept": concept,
                "left_form_id": left,
                "left_lect": a["Lect_ID"],
                "left_value": a["Value"],
                "right_form_id": right,
                "right_lect": b["Lect_ID"],
                "right_value": b["Value"],
                "predicted_cognate_probability": round(p, 6),
                "uncertainty": round(1.0 - 2.0 * abs(p - 0.5), 6),
            })
    candidates.sort(key=lambda r: (-r["uncertainty"], r["concept"], r["left_form_id"], r["right_form_id"]))
    queue = candidates[:200]
    with (ROOT / "qa/cognate_review_queue.csv").open("w", encoding="utf-8", newline="") as handle:
        fields = list(queue[0]) if queue else []
        writer = csv.DictWriter(handle, fieldnames=fields)
        if fields:
            writer.writeheader()
            writer.writerows(queue)

    report = {
        "title": "Leakage-aware pairwise cognate generalization benchmark",
        "dataset": {
            "source_forms": len(forms),
            "lects_in_source": len({r["Lect_ID"] for r in forms}),
            "expert_rows": len(expert),
            "doubtful_expert_rows_excluded": doubtful_rows,
            "confident_labeled_forms": len(labels),
            "concepts_with_expert_labels": len(by_concept),
            "cross_lect_pairs": len(records),
            "positive_pairs": int(y.sum()),
            "negative_pairs": int((1 - y).sum()),
        },
        "model": {
            "family": "standardized logistic regression",
            "features": FEATURE_NAMES,
            "baseline": "one-feature logistic regression using normalized segment edit similarity",
            "full_model": "ten symmetric phonological similarity features; no language identity, concept identity, or cognate labels as predictors",
            "probability_threshold": 0.5,
            "random_seed": 1234,
        },
        "leave_one_lect_out": loo_result,
        "concept_held_out": concept_result,
        "review_queue": {
            "path": "qa/cognate_review_queue.csv",
            "candidates_written": len(queue),
            "ranking": "highest predictive uncertainty first (probability nearest 0.5)",
            "warning": "Predictions are triage suggestions for expert review, not cognate decisions. The queue is generated by a model trained on all available confident D2 judgments and is not an independent test set.",
        },
        "limitations": [
            "ABVD expert judgments are a reference standard, not independent adjudication.",
            "The pair observations are dependent because forms and cognate sets recur across pairs.",
            "The model is a compact supervised baseline, not a novel neural architecture.",
            "Held-out validation tests transfer within the ABVD language sample; it does not establish performance on entirely new language families.",
            "Cognate agreement does not measure semantic correctness, borrowing detection, or phylogenetic accuracy.",
            "The model is diagnostic and does not replace the preregistered LexStat/SCA analyses.",
        ],
    }
    (ROOT / "qa/heldout_cognate_evaluation.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    # A one-feature baseline under the same folds is reported alongside the
    # full model, allowing the added feature set to be judged against edit
    # similarity rather than against a no-information classifier.
    # Baseline predictions are calculated for the same held-out pairs.
    xb = X[:, [0]]
    base_loo: dict[tuple[str, str], list[float]] = defaultdict(list)
    for lect in lects:
        test_idx = [i for i, r in enumerate(records) if lect in (r["left_lect"], r["right_lect"])]
        train_idx = [i for i, r in enumerate(records) if lect not in (r["left_lect"], r["right_lect"])]
        probs = fit_predict(xb[train_idx], y[train_idx], xb[test_idx])
        for idx, p in zip(test_idx, probs):
            base_loo[pair_keys[idx]].append(float(p))
    base_y, base_p = [], []
    for key, ps in base_loo.items():
        idx = pair_keys.index(key)
        base_y.append(y[idx])
        base_p.append(float(np.mean(ps)))
    report["leave_one_lect_out"]["edit_similarity_baseline"] = metrics(
        np.asarray(base_y), np.asarray(base_p)
    )
    base_concept_pred = {}
    for train_concept_idx, test_concept_idx in kf.split(concepts):
        train_concepts = {concepts[i] for i in train_concept_idx}
        test_concepts = {concepts[i] for i in test_concept_idx}
        train_idx = [i for c in train_concepts for i in concept_to_rows[c]]
        test_idx = [i for c in test_concepts for i in concept_to_rows[c]]
        probs = fit_predict(xb[train_idx], y[train_idx], xb[test_idx])
        for idx, p in zip(test_idx, probs):
            base_concept_pred[idx] = float(p)
    base_cp = np.asarray([base_concept_pred[i] for i in concept_indices])
    report["concept_held_out"]["edit_similarity_baseline"] = metrics(concept_y, base_cp)
    (ROOT / "qa/heldout_cognate_evaluation.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    print("Held-out cognate evaluation: PASS")
    print("Leave-one-lect-out:", json.dumps(loo_result["pooled_pair_metrics"]))
    print("  edit baseline:", json.dumps(report["leave_one_lect_out"]["edit_similarity_baseline"]))
    print("Concept-held-out:", json.dumps(concept_result["pooled_pair_metrics"]))
    print("  edit baseline:", json.dumps(report["concept_held_out"]["edit_similarity_baseline"]))
    print(f"Review queue: {len(queue)} pairs -> qa/cognate_review_queue.csv")


if __name__ == "__main__":
    main()
