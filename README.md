# Liabut

**Where do Idaté and Lakalei belong? A pre-registered lexical-phylogenetic test of two classifications of Timor's Austronesian languages.**

Dennis Crowley, Phaistos Labs.

- **Working paper:** [`paper/liabut.pdf`](paper/liabut.pdf), version 5 (December 16, 2026), includes the post-hoc E58–E59 comparative-phonology audit and its limitations. The reproducibility workflow reruns that audit, rebuilds the principal analyses and both PDFs, and verifies the principal estimates before publishing the PDFs to `paper/` and `docs/`. The supplement of exploratory analyses is included as an appendix and is also available separately as [`paper/liabut_supplement.pdf`](paper/liabut_supplement.pdf). LaTeX source is in [`paper/latex/`](paper/latex), with the manuscript also in Markdown at `paper/liabut.md` and `paper/supplement.md`; rebuild with `bash paper/build.sh`.
- **Reproduce:** `bash reproduce.sh principal` rebuilds every estimate in the paper's main text (listed with its source in [`results/principal_estimates.csv`](results/principal_estimates.csv)); `bash reproduce.sh full` reruns everything. See [`REPLICATION.md`](REPLICATION.md).
- **Documentation:** [`TECHNICAL_OVERVIEW.md`](TECHNICAL_OVERVIEW.md) (pipeline architecture, data lineage, reproducibility and limitations), [`TECHNICAL_WALKTHROUGH.md`](TECHNICAL_WALKTHROUGH.md) (worked example from forms to cognate clustering, trees, networks and uncertainty), [`qa/COGNATE_MODEL.md`](qa/COGNATE_MODEL.md) (held-out cognate evaluation and uncertainty-ranked review queue), [`DATA_DICTIONARY.md`](DATA_DICTIONARY.md) (lects, characters, cognate assignments, exclusion codes), [`PROVENANCE.md`](PROVENANCE.md) (sources, versions, permissions), [`derived/audit/`](derived/audit) (exclusion trail, decisive comparisons, \*p reflexes), [`SPECIALIST_REVIEW.md`](SPECIALIST_REVIEW.md) (what a specialist reviewer is asked to check).
- **Website:** [`docs/index.html`](docs/index.html), for GitHub Pages at <https://denc-dev.github.io/liabut/>.

# Liabut

**Where do Idaté and Lakalei belong? A pre-registered lexical-phylogenetic test of two classifications of Timor's Austronesian languages.**

Dennis Crowley, Phaistos Labs.

## Liabut, in plain English

Liabut is a research project about the history of the languages spoken on Timor and nearby islands. It asks a deceptively simple question: **which Timorese languages are most closely related to one another?**

Languages change over time. When two languages share words that came from the same older word, those words are called *cognates*. By comparing lots of words across languages, researchers can look for patterns that help reconstruct a language family’s history, much like building a family tree from shared ancestors.

Liabut brings together word lists and historical sound-change evidence to test two competing ideas about how Timor’s Austronesian languages are related. The main focus is Idaté and Lakalei: should they be grouped with the languages of Central Timor, or with the wider Timor-Babar group?

In practice, the project:
1. **Collects and organizes word lists** from published linguistic sources, keeping track of where each form came from.
2. **Compares words across languages** to identify likely cognates, while checking for words that may have spread through borrowing rather than shared ancestry.
3. **Builds and compares language family trees** using several established statistical and computational methods.
4. **Checks how reliable the patterns are** by changing assumptions, testing alternative groupings, and looking at conflicting signals in the data.
5. **Publishes the data, code, and analysis** so other researchers can inspect the evidence and rerun the work.

The project is not a machine that automatically discovers the “true” family tree. Computers help organize large datasets, measure similarities, and test competing explanations; historical conclusions still depend on the quality of the source data and linguistic interpretation. Liabut also includes a small supervised model that tests how well phonological similarities predict expert cognate judgments. That model is an evaluation tool, not the basis for the project's main historical conclusion.

**The current answer is cautious:** the vocabulary analysis does not settle whether Idaté and Lakalei belong with Central Timor or elsewhere in Timor-Babar. A later, exploratory comparison of sound changes points in the direction of Timor-Babar, but it is not decisive and does not establish their exact place within that group.

If you are a linguist, the sections below give the detailed hypotheses, results, datasets, methods, and reproduction instructions. If you are new to historical linguistics, the short version is that Liabut uses code and comparative evidence to investigate how Timor's languages are related, while being explicit about what the evidence can and cannot tell us.

## Release integrity checks

Run `python qa/check_release.py` to verify release integrity, `python qa/benchmark_cognates.py` to reproduce the descriptive in-sample D2 agreement scores, `python qa/heldout_cognate_evaluation.py` to run leave-one-lect-out and concept-held-out pairwise validation and build an uncertainty-ranked expert-review queue, and `python qa/classification_sensitivity.py` to summarize the existing threshold/method robustness runs. All three run in [GitHub Actions](.github/workflows/release-qa.yml). The original B-cubed benchmark is agreement with the supplied expert reference on clusters generated from the full dataset, not held-out validation. The separate pairwise model uses leakage-aware held-out folds, but remains a compact supervised diagnostic rather than independent adjudication; the sensitivity report summarizes existing trees, not a new inference. See [`qa/README.md`](qa/README.md).

## The question

Two classifications disagree.

- **Hull (1998, 2001)** puts all of Timor's Austronesian languages in one *Timoric* group, split into *Ramelaic* (Mambae, Kemak, Tokodede, Idaté, Lakalei) and *Fabronic* (Tetun, Habun, Kawaimina, Galoli, Wetarese, Meto).
- **Edwards (2021)** and **Grimes and Edwards (2026)** make *Central Timor* (Mambae, Kemak, Tokodede, Welaun) a separate branch of Malayo-Polynesian. Everything else, including Idaté and Lakalei, belongs to *Timor-Babar*, defined by the sound change *p > h.

The sharpest point of disagreement is where Idaté and Lakalei belong (contrast C1). A second is whether Welaun is a Tetun dialect or a Central Timor language (C2).

The method follows Robinson and Holton (2012), who used lexical data to find subgroups in Alor-Pantar that sound changes alone couldn't settle.

## Results in brief

- **The pre-registered verdict is "unresolved" for both C1 and C2.** The two replications with predictions stated in advance (Addendum 9) failed against Tetun.
- **Hull's Fabronic, Timor-Babar and Eastern Timor get no lexical support** (0–3% bootstrap; posterior 0.00), under every coding and on lists collected independently of Grimes and Edwards. Lexical trees here also miss about half of the undisputed sound-change subgroups (E43), so this does not refute Timor-Babar.
- **Idaté-Lakalei (C1) is unresolved by the vocabulary, with no lean.** That is the verdict of the second round's decision rule, declared before it was run (Addendum 12).
  - For Central Timor: the trees put Lakalei-Idate beside Central Timor and never with Eastern Timor; with seven outgroups beyond Flores the root falls on the Flores or Rote-Meto branch, not on the Central Timor stem, so the pair is a rooted clade (E40).
  - Against it: kept together, Lakalei-Idate gets 70% with Central Timor on the main lists (E44); Idaté alone leans partly towards neighbouring Habu; once identified retentions are removed and the counts polarised, shared innovations tie or lose against Habu (E46); and if lenition cannot reverse, \*p lenition needs six origins on the lexical tree against two on Grimes and Edwards's (E42).
  - After Holm correction over every AU topology test, nothing is rejected (E45). A direct Bayesian comparison does favour Lakalei-Idate + Central Timor over Lakalei-Idate + Eastern Timor (ln BF +11.8, E47), and parametric bootstraps reject the eastern placement (p = 0.01, E38); both treat borrowed words as inherited.
  - A contact-aware tree capped at five transfer edges (E39) puts Lakalei-Idate with Tetun and Habu and carries its Central Timor resemblance through a transfer edge from Tokodede. The model always uses all five edges, so it is strained, but it shows the Central Timor signal can be explained by a few transfer events as well as by descent.
- **Welaun (C2) is consistent with Edwards (2019) once borrowable vocabulary is set aside**: posterior 0.86 for Central Timor with Welaun, ln BF +7.6 against Welaun + Tetun, and its Tetun look sits in borrowable words. Distance trees and the consensus coding put it with Tetun, and the protocol said in advance that C2 can't be settled lexically.
- **The low-level groups are confirmed:** Lakalei-Idate, Kawaimina, Wetar-Atauro, Wetar, Nuclear Rote, Kisar-Luang and Babar.
- A mock referee report (`paper/review/referee_report.md`) prompted the second round; the earlier "leans Central Timor" reading is withdrawn.
- **Five last checks (Addendum 13, exploratory) leave the verdict unchanged.** Cognates coded by morpheme merge the split 'wife' sets and favour Nuclear Central Timor more sharply (UFBoot 65%), while their polarised innovations lean towards Tetun and Habu (E51). The decisive sets have too few regular correspondences to tell loans from inheritance (E52). A fuller phonology of 36 characters ties Grimes and Edwards's split with the lexical tree (E53). A learned retention classifier doesn't beat the current rule (0.788 against 0.791; E54). A split network puts Lakalei-Idate with Central Timor in 47% of bootstrap networks and Idaté with Habu in 45% (E55).
- **Two sensitivity analyses requested in review (Addendum 14) support the framing.** With the cost of restoring a lost \*p varied from a tenth to a thousand times the cost of losing it, \*p lenition favours Grimes and Edwards's tree from twice the cost upwards, and no set of sound changes ever favours the lexical tree (E56). Leaving out each outgroup in turn, coding missing data as absence, or keeping only concepts all outgroups attest never puts the root on the Central Timor stem (E57).

- **A post hoc comparative-method check (Addendum 17, 2 December 2026) directionally favors Timor-Babar over Proto-Central-Timor membership for Lakalei-Idate.** It was not pre-registered, so the lexical verdict above stands as declared; the audit is limited and does not establish Lakalei-Idate’s exact position within Timor-Babar.
  - Set against every Central Timor change in Grimes and Edwards's tables, Lakalei-Idate shares none of the four Proto-Central-Timor innovations with data (\*ŋ > g/k, \*R > ∅, \*-uR > o, \*z > s), and it has Timor-Babar's \*p > h/∅ and \*ŋ > n (E58).
  - Its Central Timor-like \*b > h and \*k > ∅ do not go back to Proto-Central-Timor and also occur in Galoli.
  - Idaté *butin* 'white' is inherited, by the regular \*ma-p > b, and not an Indonesian loan (E59).
  - Whether it belongs with Eastern Timor inside Timor-Babar is not decided.

## New data

The expansion (Addendum 4) built datasets that didn't exist in machine-readable form. They are in [`derived/`](derived), each documented in [`derived/README.md`](derived/README.md).

- **Grimes and Edwards (2026) comparative tables as data:** 14,401 forms from 257 tables, mapped to 207 Glottocodes, with the authors' highlighted reflexes.
- **Reflex atlases of PMP consonants.**
  - Expert: 8,426 tokens across 186 languages.
  - Automatic: 4,978 tokens across 64 LexiRumah lects.
  - The two agree on 94% of tokens.
- **Innovation profiles:** eight diagnostic sound changes coded for 65 Timor-region languages.
- **Loans identified by sound change:** 740 Tetun look-alikes classified, 21 of them as probable loans.
- **Cognate sets exclusive to Lakalei-Idate and Central Timor**, including 'cry' (Idaté *sɛro*, Mambae *sero*, Welaun *soː*, against *tanis* < *taŋis elsewhere).
- **Idaté word list from Alcantara (2015):** 184 forms from Laclubar, machine-readable, with PMP alignments.
- **Retention or innovation status for every cognate set** in the 24-taxon analysis, measured against Proto-Malayo-Polynesian (`derived/innovations/`).

## What's new

This was checked against the published literature on 10 October 2026. See *Novelty check* in the report.

- **First cognate-based phylogenetic placement of Idaté, Lakalei, Welaun, Habu, Midiki and Helong.**
  - None of them is in ABVD, so none appears in the Bayesian Austronesian tree of Gray et al. (2009).
  - Idaté, Welaun, Habu and Helong do have short ASJP lists, so they sit in ASJP's global automated similarity data. No study was found that examines those results for Timor.
  - Kaiping and Klamer (2022) used LexiRumah for the Papuan languages only.
- **First explicit test of Hull against Edwards / Grimes and Edwards.** Grimes and Edwards (2026) do not cite Hull.
- **New results.**
  - Lakalei-Idate's vocabulary sits with Central Timor, and geography doesn't explain the tie. Its sound changes go the other way.
  - Welaun sits in Central Timor once borrowing is controlled.
  - Tetun similarity in the disputed languages is concentrated in borrowable words.
  - LexiRumah's automatic cognates are validated for Timor's Austronesian languages.
  - Total-evidence trees (vocabulary plus sound changes) for these languages, and the datasets listed under *New data*.
  - Welaun's *p > h breaks Timor-Babar's single defining change, and *ŋ > n turns up in the outgroup.
- **Confirmations rather than discoveries.**
  - The lexical absence of Timor-Babar and of Hull's Fabronic, and Tetun's lexical pull towards Central Timor, are already in Gray et al.'s 2009 posterior trees. Re-scored here (`results/gray2009_timor_clades.json`), they give Timor-Babar 0.00 and Tetum + Mambai + Kemak 0.71. As far as could be found, this was never written up.
  - The low-level groups and the *p and *ŋ diagnostics were already known.

See [`results/REPORT.md`](results/REPORT.md) for the full write-up and [`results/figures/`](results/figures) for the charts.

## How it was done

| Step | What | Where |
|---|---|---|
| 0 | Protocol frozen before any analysis; 17 dated addenda, distinguishing pre-declared tests from post-hoc analyses | `PROTOCOL.md`, `PROTOCOL.sha256` |
| 1 | Datasets: D1 = LexiRumah (70 lects, 152 concepts); D2 = ABVD with expert cognates (30 lects) | `data/` |
| 2 | Automatic cognates (LexStat, SCA), scored against the ABVD experts | `results/cognates/`, `results/scores/` |
| 3 | Loan screening: Indonesian, Portuguese, Tetun look-alikes, Austronesian–Papuan contact sets | `results/loans/` |
| 4 | Known-answer checks and gate | `results/known_answers.csv`, `results/gate.json` |
| 5 | Bootstrap support for 30 hypothesis clades (Hull, Edwards, Grimes and Edwards) | `results/hypotheses/` |
| 6 | Treelikeness (delta scores, Q-residuals) and a NeighborNet | `results/network/` |
| 7 | Bayesian constraint tests (MrBayes stepping-stone, Bayes factors) | `results/bayes/` |
| 8 | Pre-registered decision | `results/decision.json` |
| E1–E5 | Exploratory: borrowing-resistant vocabulary, *p and *ŋ reflexes (automatic and by hand), Tetun affinity, retentions, geography | `results/exploratory/` |
| E6 | Maximum-likelihood cross-check (IQ-TREE, AU test) | `results/ml/` |
| E7–E9 | Grimes and Edwards tables as data; expert and automatic reflex atlases | `derived/ge2026_tables/`, `derived/reflex_atlas/` |
| E10–E11 | Sound-change characters; total-evidence trees (IQ-TREE, MrBayes) | `derived/sound_change_matrix/`, `results/total_evidence/` |
| E12 | Loans identified by sound change; rerun without them | `derived/loans/`, `results/total_evidence/loan_rerun.json` |
| Lit. | Literature scan; E13 Hull's *b/*k characters; E14 independent ASJP Idaté list | `results/LITERATURE.md`, `results/literature/` |
| Lit. 2 | E15 cognate-coding robustness (after Kaiping and Klamer 2022); E16 Alcantara (2015) Idaté data | `results/literature/`, `derived/alcantara2015_idate/` |
| Lit. 3 | E17 shared lexical innovations; E18 triplet contact test; E19 contacTrees (uninformative) | `results/literature/`, `derived/innovations/` |
| Lit. 4 | E20 Idaté-vs-Lakalei split test; E21 borrowing simulation (ABC); E22 glottometry; E23 strict-clock dating; E24 other branches | `results/literature/` |
| Lit. 5 | Addendum 9, the limitations tested: E25 multiple testing; E26 dialect replication and E28 independent data (confirmatory); E27 consensus cognates and reviewer packet; E29 sound changes on rival trees; E30 classifier validation; E31 triplet null and power; E32 two-way ABC; E33 correspondence loan test; E34 rooted clock | `results/literature/`, `derived/innovations/` |
| Lit. 6 | Addendum 10: E35 words inherited from above the Timor groups (Austronesian Comparative Dictionary); E36 AU tests on the independent lists | `results/literature/` |
| Lit. 7 | Addendum 11: E37 decisive sets against Grimes and Edwards's tables; E38 parametric bootstrap (SOWH); E39 contacTrees capped at five edges | `results/literature/` |
| Lit. 8 | Addendum 12, a second round after a mock referee report: E40 root with seven outgroups; E41 relaxed clock; E42 irreversible sound changes; E43 known-group calibration; E44 Lakalei-Idate together and apart; E45 rooted AU tests with Holm over all; E46 cleaned and polarised innovations, tree-pair calibration; E47 direct marginal likelihoods; E48 without Tetun or Papuan-shared sets; E49 heights; E50 glottometry intervals | `results/literature/`, `derived/innovations/` |
| Lit. 9 | Addendum 13 (exploratory): E51 partial cognates; E52 regular correspondences in the decisive sets; E53 a fuller phonology; E54 a learned retention classifier (not adopted); E55 NeighborNet split support | `results/literature/` |
| Lit. 10 | Addendum 14, requested in review: E56 reversibility of sound change; E57 root under other outgroups and missing-data treatments; audit trail, decisive comparisons, \*p reflex table | `results/literature/`, `derived/audit/` |
| Lit. 11 | Addendum 17 (post hoc): E58 Lakalei-Idate against every Central Timor change in Grimes and Edwards ch. 5, with token tests; E59 \*ma-p and Idaté *butin* | `results/literature/e58_*`, `e59_*` |

## Diálogos revision

A dated research memo assessing the current evidence, the post-hoc E58–E59 comparative-phonology audit, source-expansion priorities for Idaté and Lakalei, and a cautious submission framing is available at [paper/review/dialogos_research_update_2026-12-15.md](paper/review/dialogos_research_update_2026-12-15.md). The memo does not claim that inaccessible sources have been transcribed or added to the analysis.

## Rerun

```
pip install lingpy==2.6.14 python-igraph pandas numpy scipy matplotlib biopython SplitsPy==0.0.10 scikit-learn
./src/01_fetch.sh                 # upstream data at pinned commits
cd src
python3 02_build_dataset.py       # step 1
python3 03_cognates.py            # step 2a (about 7 minutes)
python3 04_score.py               # step 2b
python3 05_loans.py               # step 3
python3 06_known_answers.py       # step 4 and the gate
python3 07_hypotheses.py          # step 5 (about an hour)
python3 08_network.py             # step 6
python3 09_bayes.py nexus         # step 7: needs MrBayes 3.2.7a on the PATH or in $MRBAYES
python3 09_bayes.py run unconstrained c1pos c1neg c2pos c2neg tbpos tbneg
python3 09_bayes.py summarize
python3 10_exploratory.py         # E1, E3, E3b
python3 11_sound_changes.py       # E2
python3 14_retentions.py          # E4
python3 15_post_hoc.py e2b        # E2b, hand-check table
python3 15_post_hoc.py e5         # E5, geography
python3 15_post_hoc.py e6         # E6: needs IQ-TREE 2 on the PATH or in $IQTREE
python3 16_posterior.py           # posterior clade probabilities
python3 17_gray2009.py            # novelty check against Gray et al. 2009 posterior trees
python3 18_ge_tables.py ../data/upstream/langsci526   # E7
python3 19_reflex_atlas.py        # E8, E9
python3 20_total_evidence.py matrix   # E10
python3 21_innovations.py         # E10b
python3 20_total_evidence.py iqtree   # E11 (IQ-TREE)
python3 20_total_evidence.py mrbayes  # E11 (MrBayes, several hours)
python3 20_total_evidence.py supports
python3 20_total_evidence.py summary
python3 22_tetun_loans.py         # E12
python3 23_ct_loans.py            # E12b
python3 24_figures_expansion.py
python3 25_literature_checks.py e13      # Addendum 5
python3 25_literature_checks.py e13s     # sensitivity, not pre-declared
python3 25_literature_checks.py e14 <path to a clone of github.com/lexibank/asjp>
python3 26_coding_robustness.py cognates  # Addendum 6, E15
python3 26_coding_robustness.py trees
python3 26_coding_robustness.py fit       # diagnostic, not pre-declared
python3 27_alcantara.py parse <Alcantara 2015 thesis PDF>   # E16
python3 27_alcantara.py reflexes
python3 27_alcantara.py rerun
python3 28_innovations_contact.py         # Addendum 7, E17 and E18
python3 29_contactrees.py xml             # E19: needs BEAST 2.6.7 + contacTrees 1.1.0 on the classpath (see the script)
python3 30_more_tests.py all              # Addendum 8: E20, E22, E24
python3 31_borrowing_abc.py               # E21 (about 15 minutes)
python3 33_dating.py run && python3 33_dating.py summarize   # E23
python3 35_classifier.py                  # E30 (run before the reruns below)
RETENTION_RULE=chosen python3 28_innovations_contact.py && RETENTION_RULE=chosen python3 30_more_tests.py all   # E30 reruns (*_r2)
python3 34_addendum9.py all               # E25-E29 (E27-E29 need IQ-TREE)
python3 36_triplet_power.py               # E31
RETENTION_RULE=chosen python3 37_abc2.py  # E32 (about 15 minutes)
python3 38_correspondences.py             # E33
python3 33_dating.py run rooted && python3 33_dating.py summarize rooted   # E34
python3 39_addendum10.py all              # E35 (needs data/upstream/acd), E36 (IQ-TREE)
python3 40_addendum11.py e37 && python3 40_addendum11.py e38 primary 100 && python3 40_addendum11.py e38 independent 100
CT_CHAIN=2000000 CT_CAP=5 CT_FIXCONV=1 CT_TAG=ct_C_cap5 python3 29_contactrees.py xml   # E39, then run BEAST as for E19 (4-hour limit); python3 40_addendum11.py e39
python3 41_addendum12.py e40code && python3 41_addendum12.py e40iq && python3 41_addendum12.py e40mb && python3 41_addendum12.py e40sum
python3 41_addendum12.py e41 all && python3 41_addendum12.py e41 no_tela && python3 41_addendum12.py e41sum
for e in e42 e43 e44 e45 e46 e46cal e48 e49 e50 house packet2; do python3 41_addendum12.py $e; done
for n in c1H c1G c2T; do python3 41_addendum12.py e47 $n; done; python3 41_addendum12.py e47sum
python3 42_addendum13.py e51code && python3 42_addendum13.py e51   # E51 (Partial is slow; needs IQ-TREE)
for e in e52 e53; do python3 42_addendum13.py $e; done; MRBAYES=/path/to/mb python3 42_addendum13.py e53mb && python3 42_addendum13.py e53sum
for e in e54 e55; do python3 42_addendum13.py $e; done
python3 43_addendum14.py e56 && python3 43_addendum14.py e57   # E56, E57 (IQ-TREE)
for e in audit decisive reflexes; do python3 43_addendum14.py $e; done
python3 45_addendum17.py all       # E58, E59 (Addendum 17, post hoc; seconds)
python3 44_principal.py           # results/principal_estimates.csv
python3 12_decide.py              # step 8
python3 13_figures.py
```

The paper and website rebuild with `bash paper/build.sh` (pdfLaTeX, from `paper/latex/liabut.tex`) and `python3 paper/make_site.py`.

## Data and licences

- **LexiRumah 3.0.1** (Kaiping, Edwards and Klamer 2019), CC-BY 4.0. Its cognate judgments are all automatic.
- **ABVD** (Greenhill, Blust and Gray 2008), CC-BY 4.0. Source of the expert cognates, of the Proto-Malayo-Polynesian forms used in E2, and of the E40 outgroups (Tagalog, Buginese, Uma, Kambera, Bima, Manggarai).
- **IDS** Portuguese list (Key and Comrie), CC-BY 4.0.
- **Glottolog 5.3**, CC-BY 4.0.
- **Gray, Drummond and Greenhill (2009)** posterior trees, via phlorest/gray_et_al2009, CC-BY 4.0 (novelty check only).
- **Concepticon**: the Leipzig-Jakarta list (Tadmor 2009), CC-BY 4.0.
- **ASJP v21** (Wichmann, Holman and Brown), via lexibank/asjp, CC-BY 4.0. Used only for the E14 Idaté check.
- **ACD**, the Austronesian Comparative Dictionary (Blust, Trussel and Smith), via lexibank/acd, CC-BY 4.0. Used only for E35.
- **Natural Earth** 10m land and country boundaries, public domain, clipped in `paper/data/` for the maps.
- **Fonts** in `paper/fonts/`: Alegreya and Gentium Book Plus, SIL Open Font License 1.1.
- **Grimes and Edwards (2026)**, CC-BY 4.0. Their subgroups and comparative tables were read from the book's LaTeX source (github.com/langsci/526); the tables are re-released as data in `derived/ge2026_tables/` under the same licence. Their full wordlists are not released, so they aren't used.

The code is MIT (`LICENSE`). The data keep their source licences; please cite the sources above.
