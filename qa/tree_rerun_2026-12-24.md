# Rerun of the tree analyses, 24 December 2026

Run by Claude from the pinned upstream data, at commit `ee0f15d`, with the repository's own scripts and new random seeds. New seeds test whether the published numbers depend on one lucky run. This is not the outside replication that `independent_replication_checklist.md` asks for: that still needs a person who did not work on the study.

## Result

Of the 33 main-text estimates in `results/principal_estimates.csv`, 31 agree with the published values under the tolerances in `REPLICATION.md`. The full list is in [`tree_rerun_2026-12-24.csv`](tree_rerun_2026-12-24.csv).

**No conclusion changes.** C1 and C2 stay unresolved, and each of the four conditions for C1 comes out as published: only the root condition holds.

## The two outside tolerance

| Estimate | Published | Rerun | Why |
|---|---|---|---|
| Smallest Holm-adjusted p over the eleven topology tests | 0.118 | 0.093 | Eleven times an AU p that moved from 0.0107 to 0.0085. Nothing is rejected either way. |
| Undisputed groups recovered at posterior 0.95, of 10 | 6 | 5 | Nuclear Central Timor moved from 0.952 to 0.946, across the cut-off. |

`REPLICATION.md` asks for both to be identical. New seeds cannot guarantee that, because both are computed from random draws.

## Numbers that depend on the seed

These are printed in the paper's text or tables but are not among the 33, or sit close to a cut-off.

| Estimate | Published | Rerun |
|---|---|---|
| Far outgroups only: root on Flores / on Rote-Meto + Helong (UFBoot) | 0.16 / 0.77 | 0.27 / 0.64 |
| PMP only: root on Flores / on Rote-Meto + Helong (UFBoot) | 0.04 / 0.70 | 0.07 / 0.63 |
| Idaté alone with Central Timor / with Habu (UFBoot, primary lists) | 52 / 38 | 46 / 40 |
| Timor-Babar rooted, primary lists, Holm within E45 | 0.064 | 0.051 |
| Undisputed groups recovered by the ML tree at UFBoot 95, of 10 | 4 | 5 |

- **Root.** The root still never falls on the Central Timor stem. Which of the other two branches it takes under these outgroups is less certain than two decimals suggest.
- **Idaté alone.** The split between Central Timor and Habu is close to even.
- **Timor-Babar.** The adjusted p is so close to 0.05 that another seed could cross it. Condition 3 would still fail, because it also needs the eastern placement rejected (0.48 and 0.29 here).
- **Smaller analyses.** Some support values printed only in the results files move by more than 5 points, up to 71 for Central Timor on a matrix of nine characters (E13). Read supports from such small matrices as unstable.

## Marginal likelihoods

All 9 stepping-stone runs are within 0.4 log units of the published values.

| ln Bayes factor | Published | Rerun |
|---|---|---|
| Lakalei-Idate + Central Timor against + Eastern Timor (E47) | 11.78 | 11.64 |
| Central Timor with Welaun against Welaun + Tetun (E47) | 7.56 | 7.14 |
| Ramelaic forced against forbidden | 8.02 | 8.22 |
| Central Timor forced against forbidden | 10.25 | 10.20 |
| Timor-Babar forced against forbidden | -7.02 | -7.37 |

These say which placement the model prefers. They do not test the model, which treats every shared word as inherited.

## How it was run

- IQ-TREE 2.3.6, MrBayes 3.2.7a, LingPy 2.6.14, Python 3.11.
- MrBayes seed 1234 became 20261224 and swapseed 20261225. The IQ-TREE and SOWH seeds changed as well. Cognate detection kept seed 1234, as `REPLICATION.md` requires, and gave byte-identical sets.
- Compare another rerun with `python3 qa/compare_tree_rerun.py RERUN/results/principal_estimates.csv OUT.csv`.
- `src/27_alcantara.py` does not rebuild the hand-audited 'white' entry in `derived/alcantara2015_idate/tokens.csv` and `e16_alcantara_idate.json`. The correction is documented and does not affect the characters.

**Not rerun:**

- the contacTrees/BEAST analyses (E19, E39), the relaxed-clock dating and the borrowing simulations (`src/31_borrowing_abc.py`, `src/37_abc2.py`);
- the triplet power simulation, the SOWH test on the independent lists, E41, the E46 calibration, E48 to E55, and the MrBayes run on the combined sound and word matrix;
- the geography model (E5), the ASJP comparison (E14) and the Gray 2009 comparison.

Results added after `ee0f15d` (E60 onwards) were not part of this rerun.
