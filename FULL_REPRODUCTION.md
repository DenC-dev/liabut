# Full reproduction command sequence

Run from the repository root with `bash reproduce.sh full`. The script fetches the pinned upstream data, changes into `src/`, and runs the commands below in order. Commands requiring a separately obtained thesis PDF, ASJP checkout, or BEAST installation are marked for manual completion in the script output.

```bash
python3 02_build_dataset.py       # step 1
python3 03_cognates.py            # step 2a
python3 04_score.py               # step 2b
python3 05_loans.py               # step 3
python3 06_known_answers.py        # step 4 and the gate
python3 07_hypotheses.py           # step 5
python3 08_network.py              # step 6
python3 09_bayes.py nexus          # step 7: needs MrBayes 3.2.7a
python3 09_bayes.py run unconstrained c1pos c1neg c2pos c2neg tbpos tbneg
python3 09_bayes.py summarize
python3 10_exploratory.py          # E1, E3, E3b
python3 11_sound_changes.py        # E2
python3 14_retentions.py           # E4
python3 15_post_hoc.py e2b         # E2b, hand-check table
python3 15_post_hoc.py e5          # E5, geography
python3 15_post_hoc.py e6          # E6: needs IQ-TREE 2
python3 16_posterior.py            # posterior clade probabilities
python3 17_gray2009.py             # novelty check
python3 18_ge_tables.py ../data/upstream/langsci526
python3 19_reflex_atlas.py         # E8, E9
python3 20_total_evidence.py matrix
python3 21_innovations.py          # E10b
python3 20_total_evidence.py iqtree
python3 20_total_evidence.py mrbayes
python3 20_total_evidence.py supports
python3 20_total_evidence.py summary
python3 22_tetun_loans.py          # E12
python3 23_ct_loans.py             # E12b
python3 24_figures_expansion.py
python3 25_literature_checks.py e13
python3 25_literature_checks.py e13s
python3 25_literature_checks.py e14 <path to a clone of github.com/lexibank/asjp>
python3 26_coding_robustness.py cognates
python3 26_coding_robustness.py trees
python3 26_coding_robustness.py fit
python3 27_alcantara.py parse <Alcantara 2015 thesis PDF>
python3 27_alcantara.py reflexes
python3 27_alcantara.py rerun
python3 28_innovations_contact.py
CT_CHAIN=1500000 CT_CAP=200 CT_TAG=ct_A_nogamma python3 29_contactrees.py xml
CT_CHAIN=1500000 CT_CAP=200 CT_GAMMA=1 CT_TAG=ct_B_gamma python3 29_contactrees.py xml
python3 30_more_tests.py all
python3 31_borrowing_abc.py
python3 33_dating.py run && python3 33_dating.py summarize
python3 35_classifier.py
RETENTION_RULE=chosen python3 28_innovations_contact.py && RETENTION_RULE=chosen python3 30_more_tests.py all
python3 34_addendum9.py all
python3 36_triplet_power.py
RETENTION_RULE=chosen python3 37_abc2.py
python3 38_correspondences.py
python3 33_dating.py run rooted && python3 33_dating.py summarize rooted
python3 39_addendum10.py all
python3 40_addendum11.py e37
python3 40_addendum11.py e38 primary 100
python3 40_addendum11.py e38 independent 100
CT_CHAIN=2000000 CT_CAP=5 CT_FIXCONV=1 CT_TAG=ct_C_cap5 python3 29_contactrees.py xml
python3 41_addendum12.py e40code && python3 41_addendum12.py e40iq && python3 41_addendum12.py e40mb && python3 41_addendum12.py e40sum
python3 41_addendum12.py e41 all && python3 41_addendum12.py e41 no_tela && python3 41_addendum12.py e41sum
for e in e42 e43 e44 e45 e46 e46cal e48 e49 e50 house packet2; do python3 41_addendum12.py "$e"; done
for n in c1H c1G c2T; do python3 41_addendum12.py e47 "$n"; done
python3 41_addendum12.py e47sum
python3 42_addendum13.py e51code && python3 42_addendum13.py e51
for e in e52 e53; do python3 42_addendum13.py "$e"; done
MRBAYES=/path/to/mb python3 42_addendum13.py e53mb
python3 42_addendum13.py e53sum
for e in e54 e55; do python3 42_addendum13.py "$e"; done
```

## Steps that need material outside the repository

- **E14:** provide a local clone of `lexibank/asjp`.
- **E16:** provide the Alcantara (2015) thesis PDF. The source is not redistributed by this repository.
- **E19 and E39:** the scripts generate BEAST XML, but the BEAST 2.6.7 / contacTrees runs require a separately installed BEAST environment and substantial runtime. Run BEAST on the generated XML files using the classpath described in `src/29_contactrees.py`. For E39, after the `ct_C_cap5` BEAST run finishes, return to `src/` and run `python3 40_addendum11.py e39` to summarize it. Complete these steps before treating the full reproduction as complete.
- **Phylogenetic executables:** install IQ-TREE 2 and MrBayes 3.2.7a and set `IQTREE` / `MRBAYES` as described in `REPLICATION.md`.

The full run is intentionally expensive. The principal reproduction is the faster check of the committed codings and stored tree samples; it is not a substitute for this upstream rerun.
