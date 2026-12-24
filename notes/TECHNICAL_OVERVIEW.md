# Liabut: technical overview

Liabut is a reproducible computational-historical-linguistics project testing competing classifications of Timor's Austronesian languages. Its engineering contribution is the construction of a traceable data-to-inference pipeline: source material is normalized into documented datasets, cognate hypotheses are generated and evaluated, competing trees and networks are tested, and reported estimates are tied back to machine-readable outputs.

This document describes the implementation and the limits of what its outputs establish. It is not an independent validation of the linguistic conclusions.

## Problem and scope

The central comparison concerns the placement of Idaté and Lakalei, with a secondary test involving Welaun. The project deliberately separates lexical phylogenetic evidence from comparative-phonological evidence. A lexical result that is unresolved is not silently converted into a decisive historical classification by combining unlike evidence after the fact.

## Data engineering

The repository brings together several kinds of material:

- LexiRumah lexical data: 70 lects and 152 concepts in the primary regional dataset.
- ABVD data with expert cognate judgments, used for a separate benchmark and comparison.
- Grimes and Edwards (2026) comparative tables converted into machine-readable data: 14,401 forms from 257 tables, mapped to 207 Glottocodes.
- Expert and automatically extracted reflex atlases, innovation profiles, and source-specific word-list additions.

The derived datasets retain source identifiers, locality distinctions, transcription and coding decisions, exclusions, and provenance. The project treats locality as analytically important: for example, Laclubar Idaté is not merged with Cribas Idaté simply because both are labelled Idaté.

See [DATA_DICTIONARY.md](../DATA_DICTIONARY.md), [PROVENANCE.md](../PROVENANCE.md), and [derived/README.md](../derived/README.md).

## Computational pipeline

The analysis is organized as executable stages rather than a single opaque notebook:

1. Fetch upstream datasets at pinned revisions.
2. Build normalized analysis datasets.
3. Generate automatic cognate hypotheses using LingPy methods (including LexStat and SCA).
4. Score automatic cognate assignments against available expert-coded judgments.
5. Screen likely loans and apply documented inclusion/exclusion rules.
6. Run known-answer checks before proceeding to the main inference.
7. Estimate and compare candidate subgroupings using bootstrap, likelihood and Bayesian phylogenetic analyses.
8. Examine network structure, treelikeness, contact-sensitive alternatives, rooting and sensitivity to coding choices.
9. Export estimates, figures, audit tables and manuscript materials.

The implementation uses Python for data preparation and orchestration, LingPy for cognate analysis, IQ-TREE for maximum-likelihood phylogenetic tests, MrBayes for Bayesian inference, and supporting scientific Python libraries for statistics and visualization. Exact versions and external executable requirements are documented in [REPLICATION.md](../REPLICATION.md) and [requirements.txt](../requirements.txt).

## Reproducibility and quality controls

There are two distinct reproduction levels:

- `bash reproduce.sh principal` rebuilds the estimates reported in the main text from the stored codings and tree samples. This checks the transformation from frozen analytical inputs to reported results.
- `bash reproduce.sh full` starts from pinned upstream data and reruns the larger pipeline. It requires external phylogenetic executables and can take many hours.

The distinction matters: a successful principal reproduction does not establish that every upstream transcription, cognate judgment, or historical interpretation is correct.

Continuous integration runs release-integrity checks, the original descriptive agreement benchmark, and a separate leakage-aware pairwise model evaluation. The latter uses leave-one-lect-out and concept-held-out folds, reports ranking and calibration metrics against confident ABVD judgments, and creates an uncertainty-ranked queue for expert review. It is a supervised diagnostic, not independent adjudication or a universal gold standard. The classification-sensitivity report summarizes existing runs and is not a new inference. See [qa/README.md](../qa/README.md), [qa/COGNATE_MODEL.md](../qa/COGNATE_MODEL.md), and [REPLICATION.md](../REPLICATION.md).

## Results should be read with their evidentiary status

The preregistered lexical decision for the principal Idaté–Lakalei contrast remains unresolved. A later comparative-phonological audit (Addendum 17, E58–E59) is explicitly post hoc and points toward Timor-Babar; it does not retroactively become a preregistered result. It is provisional, has limited sound-change coverage, and needs independent specialist checking at the level of etyma, environments, and source readings.

The post-hoc E58 sound-change audit also exports an etymon-level table (`results/literature/e58_etyma_audit.csv`) grouped by source atlas, lect and etymon. This makes the underlying reflexes inspectable and helps prevent multiple tokens from one etymon being mistaken for independent evidence. Addenda 19 and 27 correct the audit: Lakalei-Idaté lacks \*ŋ > g/k, the main Proto-Central-Timor innovation (\*R > ∅ is unclear), and `e58_etymon_counts.csv` counts each word once, giving five informative words for \*p and two for \*ŋ. It remains descriptive and does not replace specialist review.

The repository therefore distinguishes:
- preregistered lexical findings;
- exploratory and post-hoc analyses;
- comparative-method interpretation;
- claims that still require independent specialist review.

No claim of a completed independent replication is made. The [independent replication checklist](../qa/independent_replication_checklist.md) specifies the work still needed.

## Engineering decisions worth examining

- **Data lineage:** analytical rows are traceable to source material and documented transformations.
- **Separation of evidence:** lexical cognate patterns and sound-change evidence are not treated as interchangeable characters.
- **Known-answer checks:** the pipeline tests whether it recovers accepted groups before interpreting disputed ones.
- **Negative-result handling:** unresolved outcomes and failed tests remain documented rather than being removed from the record.
- **Reproducible outputs:** principal estimates point to source files; scripts rebuild tables, figures and manuscript artifacts.
- **Auditability:** exclusions, decisive comparisons, source versions and methodological addenda are committed alongside the analysis.

## Start here

- [Repository README](../README.md): research question and current result summary.
- [Technical walkthrough](TECHNICAL_WALKTHROUGH.md): worked example from source forms through cognate clustering, phylogenetic characters, trees, networks and uncertainty.
- [Replication guide](../REPLICATION.md): environment, commands and agreement criteria.
- [QA documentation](../qa/README.md): release checks and cognate benchmark limitations.
- [Cognate model notes](../qa/COGNATE_MODEL.md): held-out evaluation design, metrics and review queue.
- [Specialist review request](../SPECIALIST_REVIEW.md): targeted linguistic checks.
- [Current Diálogos revision memo](../paper/review/dialogos_research_update_2026-12-15.md): source audit and publication priorities.
