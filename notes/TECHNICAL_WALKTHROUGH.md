# Liabut technical walkthrough

This walkthrough follows one observed form pair through the repository, from source rows to a cognate character and then to the comparative analyses. It uses the committed D2 benchmark as a concrete example; D2 is separate from the primary D1 matrix used for the main phylogenetic result.

## 1. Start with source forms

The D2 source table records one row per form, including a stable form ID, lect ID, concept ID, source value and segment sequence. For the concept `1_hand`, two actual rows are:

| Form ID | Lect ID | Value | Segments |
|---|---:|---|---|
| `1368-1_hand-1` | 1368 (Waima'a) | lime | `l i m e` |
| `297-1_hand-2` | 297 (Tugun) | liman | `l i m a n` |

The stable IDs preserve the source lect and concept rather than relying on the spelling alone. The original rows are in `data/d2/forms.csv`; expert cognate judgments are in `data/d2/cognates_expert.csv`.

## 2. Generate cognate hypotheses

`src/03_cognates.py` builds a LingPy `LexStat` object from the form table. It passes the lect, concept, IPA string, token sequence and stable form ID, then runs two clusterings:

- LexStat with threshold 0.55 and Infomap clustering;
- SCA with threshold 0.45 and Infomap clustering.

For the example above, both forms receive the same committed LexStat cluster ID, `1_hand-1061`. The expert reference gives both forms the confident labels `hand-1` and `hand-64`. The shared expert label and shared automatic cluster therefore agree on this pair. This is an example of agreement, not a performance estimate by itself.

## 3. Score the automatic clustering

`qa/benchmark_cognates.py` reproduces the existing D2 B-cubed agreement score and a pairwise sensitivity score. Those are descriptive because the automatic clusters were generated using the full D2 dataset. They must not be presented as held-out performance.

The new `qa/heldout_cognate_evaluation.py` adds a separate supervised diagnostic. It builds cross-lect pairs within each concept and predicts whether each pair shares at least one non-doubtful expert cognate-set label. Its ten symmetric features measure segmental similarity. A simple edit-similarity-only logistic regression is the baseline.

## 4. Test generalization without leakage

The new evaluation has two splits:

- Leave-one-lect-out: all pairs involving the held-out lect are excluded from training.
- Five-fold concept-held-out: all forms and cognate judgments for test concepts are excluded from training.

It reports precision, recall and F1 at a fixed 0.5 threshold, average precision, ROC AUC, Brier score and calibration bins. The same folds are used for the edit-similarity baseline. This tests generalization within the ABVD sample; it does not establish transfer to unrelated language families. Pair-level observations are dependent, so the reported metrics are descriptive.

## 5. Convert cognate clusters into phylogenetic characters

For the primary D1 analysis, each cognate set is encoded as a binary character across lects: a lect either has a form assigned to that set or does not; unavailable concepts remain missing rather than being silently coded as absence. The resulting 24-lect analysis has 1,353 characters.

The project then estimates trees and evaluates competing placements using multiple methods. MrBayes supplies Bayesian tree samples and constrained comparisons; IQ-TREE provides maximum-likelihood cross-checks and bootstrap support. The repository records the relevant scripts, frozen estimates and result files rather than treating a single tree image as the whole analysis.

## 6. Inspect conflicting signal and uncertainty

A bifurcating tree is not the only representation used. `src/08_network.py` computes treelikeness diagnostics and a NeighborNet, allowing incompatible splits to remain visible rather than forcing every relationship into one branching history. Sensitivity analyses then vary cognate coding, thresholds, taxon sets, outgroups, borrowing screens and sound-change assumptions.

The pairwise diagnostic also writes `qa/cognate_review_queue.csv`. It ranks unadjudicated cross-lect pairs by uncertainty, with probabilities nearest 0.5 first. This queue is for human review; it is not an automatic list of new cognates. Expert decisions should be recorded with reasons before being used as additional labels.

## 7. Reproduce the outputs

From the repository root:

```bash
python qa/check_release.py
python qa/benchmark_cognates.py
python qa/heldout_cognate_evaluation.py
python qa/classification_sensitivity.py
bash reproduce.sh principal
```

The first four commands check the data, descriptive benchmark, held-out diagnostic and committed sensitivity summary. The principal reproduction rebuilds the manuscript's main estimates from the stored codings and tree samples. A successful reproduction verifies the computation from those stored inputs; it does not independently validate the original transcriptions, cognate judgments or linguistic interpretation.
