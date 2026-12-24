# Independent check, 24 December 2026

Run by Claude at commit `535286a` with code written for this check. It is a check by a second route, not the outside replication that `independent_replication_checklist.md` asks for: that still needs a person who did not work on the study.

## What was checked

| Item | Result |
|---|---|
| Word lists rebuilt from the pinned LexiRumah, ABVD and IDS sources (`src/02_build_dataset.py`) | byte-identical |
| LexStat and SCA cognate sets recomputed for D1 and D2 (`src/03_cognates.py`, LingPy 2.6.14) | byte-identical |
| E60 and E61, new code (`independent_separate_test.py`) | reproduced; both verdicts stand |
| E58 word counts, recounted by hand from the raw sources (`independent_word_recount.py`) | direction confirmed, but words are missing from all three counts |

The tree and Bayesian analyses were rerun afterwards: see [`tree_rerun_2026-12-24.md`](tree_rerun_2026-12-24.md).

## Word counts

One vote per language, with the rule stated in the script. "TB" is the number of informative words that side with Timor-Babar.

| Sound | E58, both languages | Recount, Lakalei | Recount, Idaté | Words E58 missed |
|---|---|---|---|---|
| \*p | 5 of 5 TB | 6 of 6 TB | 6 of 6 TB | 'navel' |
| \*ŋ | 2 of 2 TB | 3 of 4 TB | 4 of 4 TB | 'swim', 'ten' |
| \*b | 0 of 3 TB | 0 of 5 TB | 0 of 6 TB | 'star', 'body hair', 'pig' (Idaté only) |

- **'Navel'.** LexiRumah (Klamer 2002) has *usar* for both Lakalei and Idaté. The concept is outside the 152 in D1, so the atlases never saw it. `e62_idate_lakalei_sounds.csv` said at `535286a` that there is no Lakalei form; there is. Pull request 6 corrects it.
- **'Blow', the one \*p word against.** Lakalei *fuː* and Idaté *sapuː* keep a labial, like Kemak *puː* and Tokodede *pɔː* and unlike Tetun and Waima'a *huː*. The first version of this check missed it; the recount in pull request 6 found it. It may be sound-symbolic, so it is kept out of the table like the uncertain \*b words. With it, \*p is 6 of 7 (p = 0.13).
- **'Swim'.** Kemak and Tokodede have *nagi*. The automatic atlas kept only one Mambae form, *naːn*, so the word was scored as uninformative.
- **'Ten'.** Lakalei *sakulu* has the Central Timor k, Idaté *sanulu* has n. Lakalei *rua nulu* 'twenty' has n, which fits a borrowed 'ten'.
- **\*b.** Three more words, 'seed', 'wash' and 'wife', also side with Central Timor (0 of 8 and 0 of 9 with them). Their etymologies need a specialist's check, so they are kept out of the table.

**What this means.** The missed words strengthen both sides. Adding only the \*p and \*ŋ words would overstate the case for Timor-Babar. The \*b words are still weak evidence for descent from Central Timor: Galoli, a Timor-Babar language, has the same h, and Welaun, a Central Timor language, does not. The two-sided sign tests give p = 0.03 for \*p in both languages and for \*b in Idaté, and 0.06 for \*b in Lakalei. They are uncorrected, and the words were looked for after the pattern was known. Lakalei and Idaté also give the same answer for the same inherited words, so they are not two independent samples.

The reading stays as published: a lean towards Timor-Babar, not a settled answer.

## Idaté and Lakalei separately

D is Lakalei's lean towards Central Timor minus Idaté's. "Edit" compares the recorded sounds directly, without cognate detection.

| Similarity | Lists | D (95% interval) | Pair support |
|---|---|---|---|
| LexStat | Klamer Idaté | 0.078 (0.028 to 0.133) | 99.8% |
| LexStat | Dawson Idaté | 0.069 (-0.001 to 0.138) | 97.0% |
| SCA | Klamer Idaté | 0.039 (-0.014 to 0.093) | 97.9% |
| SCA | Dawson Idaté | -0.003 (-0.079 to 0.070) | 92.7% |
| Edit | Klamer Idaté | 0.027 (-0.003 to 0.056) | 100.0% |
| Edit | Dawson Idaté | 0.026 (-0.011 to 0.063) | 88.3% |
| LexStat | Klamer lists only | 0.111 (0.026 to 0.203) | 98.4% |
| SCA | Klamer lists only | 0.046 (-0.053 to 0.148) | 98.9% |
| Edit | Klamer lists only | 0.036 (-0.014 to 0.087) | 100.0% |

- **E60 holds.** A difference in affiliation is not established. Only LexStat with the Klamer Idaté list excludes 0.
- **E61 holds.** The pair misses the 95% rule with the Dawson list under SCA, and under the edit measure too. They are each other's closest list in every run.
- **A confound the study does not mention.** Klamer collected the Lakalei list and one Idaté list; Dawson collected the other Idaté list and the Habu and Midiki lists. In two of the three Dawson runs the pair's closest rival is Idaté with Habu, both Dawson's. Restricting the test to Klamer's lists removes this and leaves the pair above 95%, but Tetun is then the only eastern language.
