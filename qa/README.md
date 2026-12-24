# Release QA and research validation

Run from the repository root (or any directory):

- `python qa/check_full_reproduction.py` checks that the full-reproduction command list is present, shell-parseable, and points to scripts that exist.

- `python qa/check_release.py` checks release integrity.
- `python qa/benchmark_cognates.py` reproduces descriptive agreement scores for D2 automatic LexStat/SCA clusters generated on the full dataset and writes `qa/cognate_benchmark.json`.
- `python qa/compare_tree_rerun.py RERUN.csv OUT.csv` compares a rerun's `principal_estimates.csv` with the published one under the `REPLICATION.md` tolerances. The rerun of 24 December 2026 is in [`tree_rerun_2026-12-24.md`](tree_rerun_2026-12-24.md).
- `python qa/heldout_cognate_evaluation.py` trains a pairwise phonological-similarity classifier and evaluates it with leave-one-lect-out and concept-held-out splits. It writes `qa/heldout_cognate_evaluation.json` and an uncertainty-ranked `qa/cognate_review_queue.csv`.

The cognate benchmark scores unordered form pairs within each concept. Expert rows marked `Doubt=True` are excluded. A pair is reference-positive when the forms share at least one confident expert cognate-set label. The benchmark currently covers the forms for which expert judgments exist; it does not treat unlabeled forms as negatives.

The benchmark also reports the protocol's B-cubed scores (using the first expert set per form, matching `src/04_score.py`) and a separate pairwise sensitivity analysis excluding doubtful judgments. The committed classification sensitivity report summarizes the already-run threshold/method variants in `results/literature/e15_coding_robustness.json`. An independent replication checklist is in [`independent_replication_checklist.md`](independent_replication_checklist.md); completing it requires a researcher outside the original analysis.

The committed B-cubed report is a reproducible in-sample agreement assessment, not held-out validation or an independent gold standard. The new pairwise model has held-out folds, but its pair observations remain dependent and its labels still come from the same ABVD expert coding. It is a diagnostic baseline, not a validated production cognate detector. The uncertainty queue is intended to prioritize human review, not to assign cognates automatically.

GitHub Actions installs NumPy and scikit-learn, then runs the release check, both cognate evaluations and the classification-sensitivity summary on pushes, pull requests and manual dispatch. The separate [principal reproduction workflow](../.github/workflows/reproduce-principal.yml) reruns the stored-coding analyses and rebuilds the figures, paper and supplement. It is not a full upstream-data rerun and does not replace independent replication. None of these checks establishes the validity of the project's historical classification.
