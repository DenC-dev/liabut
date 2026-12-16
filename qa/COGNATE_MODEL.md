# Pairwise cognate model and held-out evaluation

## Purpose

The existing D2 B-cubed score measures agreement between LexStat/SCA clusters and ABVD expert judgments after the clustering has been run on the complete D2 dataset. It is useful as a descriptive benchmark, but it is not a held-out estimate of how a cognate detector generalizes.

`heldout_cognate_evaluation.py` adds a separate supervised diagnostic. It learns whether two forms in the same concept are likely to share a confident expert cognate-set label, using only their segmental forms. It does not replace the preregistered LexStat/SCA workflow or alter the manuscript's historical conclusions.

## Data and target

- Source: `data/d2/forms.csv` and `data/d2/cognates_expert.csv`.
- Rows marked `Doubt=True` are excluded from training and evaluation.
- A pair is positive when the two forms share at least one non-doubtful expert cognate-set label; otherwise it is negative.
- Only cross-lect pairs within the same concept are evaluated. Same-lect variant pairs are excluded.
- Forms without a confident expert judgment do not enter the supervised benchmark.

This target follows the supplied expert coding. It is not a claim that every reference judgment is correct, and it cannot independently validate the expert codings.

## Model

The model is standardized logistic regression over ten symmetric, language-agnostic features:

1. normalized segment edit similarity;
2. normalized longest-common-subsequence similarity;
3. segment multiset Dice similarity;
4. segment-bigram Dice similarity;
5. consonant multiset Dice similarity;
6. shared initial segment;
7. shared final segment;
8. length ratio;
9. length similarity;
10. vowel-sequence similarity.

The model receives no lect identity, concept identity, cognate-set identifier, or expert label as a predictor. A one-feature logistic regression using normalized edit similarity is evaluated as a deliberately simple baseline. Both use the same folds and a fixed probability threshold of 0.5 for thresholded metrics. Average precision and ROC AUC provide threshold-free ranking measures; Brier score and reliability bins summarize probability calibration.

## Leakage-aware validation

Two complementary tests are run:

### Leave-one-lect-out

For each lect, every pair containing a form from that lect is held out. The fold's training set excludes all pairs containing that lect. Thus no form from the held-out lect enters that fold's training data. A pair connecting two lects is predicted in both corresponding folds; those probabilities are averaged before pooled metrics are calculated.

This asks whether phonological similarity patterns learned from the other lects transfer to a lect omitted from training. It does not test transfer to a wholly unrelated language family.

### Five-fold concept-held-out

Concepts are split into five deterministic folds. Every pair and every expert judgment associated with a test concept is excluded from training. This tests whether the model's phonological cues generalize to meanings and cognate sets not represented in its training fold.

The folds use a fixed random seed (1234). No threshold is tuned on the test folds. Pair observations are not statistically independent because forms and cognate sets recur in multiple pairs; metrics are descriptive and should not be treated as independent-sample significance tests.

## Uncertainty-ranked review queue

After validation, a diagnostic model is fit to all confident expert pairs. It scores cross-lect pairs that are not already fully adjudicated by the available confident reference labels. The 200 pairs whose predicted probabilities are closest to 0.5 are written to `qa/cognate_review_queue.csv`.

The queue is an active-review aid: it surfaces ambiguous examples for a linguist to inspect. It is not a list of newly discovered cognates, and its probabilities must not be converted directly into historical claims. Human reviewers should record accepted, rejected, and unresolved decisions with reasons before those decisions are used as new training labels.

## Outputs and reproduction

Run:

```bash
python qa/heldout_cognate_evaluation.py
```

The script writes:

- `qa/heldout_cognate_evaluation.json`: dataset counts, model specification, held-out metrics, fold-level results, calibration bins, and the edit-similarity baseline.
- `qa/cognate_review_queue.csv`: the uncertainty-ranked review candidates.

GitHub Actions reruns the script and checks that both committed outputs are reproducible.

## Interpretation limits

- This is a compact supervised baseline, not a novel neural architecture or a production-ready cognate detector.
- The reference labels are ABVD expert judgments, not independent adjudication.
- Pairwise observations are dependent.
- Held-out lects are drawn from the same ABVD sample; performance on new families or unrelated typologies is unknown.
- Cognate agreement does not by itself measure semantic accuracy, distinguish borrowing from inheritance, or validate a phylogenetic tree.
- The model and review queue are diagnostic additions. They do not change the project's preregistered lexical decision or the post-hoc status of E58–E59.
