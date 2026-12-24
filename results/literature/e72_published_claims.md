# E72: the published claims taken as true (Addendum 29)

## Rules (written 24 December 2026, before the searches and counts below were run)

Asked for by the author: assume what others have published is true, and see where it leads. Each result is therefore **conditional**: it says what follows *if* a published claim holds. It is not proof that the claim holds. Exploratory; the C1 decision stays unresolved whatever happens here.

**Not blind.** E1 to E71 were known. So were Grimes and Edwards's tables 04-01, 04-09 to 04-12, 04-17 and 05-04 to 05-18, read again just before writing, including Lakalei *lare*, Idaté *larek* 'earth' and Idaté *lurik* 'bone'. New here: the full search for \*R words, the search for possible donors, the base rate in T5, and the logic that combines them.

### The claims assumed

| | Claim | Source |
|---|---|---|
| G1 | Central Timor is Welaun, Kemak, Tokodede and Mambae, defined by \*ŋ > \*\*g | Grimes and Edwards 2026, ch. 5 |
| G2 | Proto-Central-Timor had already lost \*R in one set of words (those with no trace of \*R in any Central Timor language) and kept it in another | same, tables 05-05 and 05-06 |
| G3 | Timor-Babar is defined by \*p > \*\*h, through a labial fricative, and Central Timor keeps \*p | same, ch. 4 |
| G4 | Maubara Tokodede *v* and Welaun *f* are the outcomes of \*b in those languages | same, table 05-15 |
| E1 | \*ŋ > n is no evidence for Timor-Babar | Edwards 2021: 81 |
| H1 | Ramelaic (Mambae, Kemak, Tokodede, Idalaka) keeps \*p and has \*ŋ > g | Hull 1998, as reported by van Engelenhoven 2009: 427; not seen |
| H2 | Later: Tokodede, Kemak and Mambae are offshoots of Idalaka, itself Fabronic | Hull 2001, as reported by Greksáková 2018: 122; not seen |

General premise M: a merger or a complete loss is not undone by regular change. A word can get the old sound back only by borrowing.

### The positions (Addendum 26)

A, descends from Proto-Central-Timor. B, a sister of it, split off earlier. C, inside Timor-Babar.

### Tests

- **T1, position A under G1, G2 and M.** A predicts that Lakalei-Idate has no *n* in \*ŋ words where Central Timor has *g/k*, and no trace of \*R in words where Proto-Central-Timor had lost it.
  - A \*R word counts if at least three of the four Central Timor languages have a cognate, Mambae among them (it otherwise keeps \*R), and none shows \*R. A \*ŋ word counts if at least two of the four have *g/k*.
  - A trace of \*R must be a consonant that no other sound of the etymon explains.
  - A word is *not a loan* if no neighbor outside Lakalei-Idate has a form with the same diagnostic sound that could have been the source.
  - **A is refuted under the claims** if both sounds have at least two contradicting words that are not loans. One sound only: *weakened*. None: *stands*.
- **T2, Hull under H1.** H1 fails for Idalaka if most informative words contradict both criteria.
- **T3, what \*b > h can show, under G1 and G4.** For each placement of Lakalei-Idate, ask whether \*b can already have been *h* in the ancestor it shares with *h* languages. If not in any placement that survives T1, \*b > h is evidence for neither side.
- **T4, position C under G3.** Refuted if at least two secure native words keep \*p as *p* or *f*. The order of changes is also checked: if \*p passed through *h*, it must have been lost before \*b became *h*, or the two would have merged.
- **T5, position B.** B must explain \*p > zero as a second, separate change. Its rate is estimated from the languages outside Timor-Babar in Grimes and Edwards's tables: (a) by their subgroup, (b) by language within Central Timor. The likelihood ratio of C over B from \*p is one over that rate, using (hits + 1)/(units + 2). Classes as in Addendum 23: 3 leans, 10 supports.
- **T6, sensitivity.** Drop each premise in turn and say which results fall.

If more than one position survives, the answer is *not settled between them*, and that is what is reported.

## Results (24 December 2026)

**Corrected the same day.** The first version said that no language near Lakalei-Idate keeps \*R in 'earth' and 'bone'. That was wrong. Dadu'a, on the north coast of Timor about 22 km from the nearest Idaté point, has *rare* and *ruri*. Both words are now possible loans, and position A moves from *weakened* to *stands* by the declared rule. T2 to T5 are unchanged.

Words: `e72_words.csv`. Counts: `e72_claims.json`, from `src/54_addendum29_claims.py`. The words were matched by hand and no specialist has checked them.

| Position | Under the claims | Why |
|---|---|---|
| A, descends from Proto-Central-Timor | **Stands** by the declared rule, with one secure word against it. *Weakened* if Dadu'a can be excluded as a source | 'Ear' contradicts it. 'Earth' and 'bone' do too, unless they are loans |
| Hull's Ramelaic, by its reported criteria (H1) | **Fails for Idaté and Lakalei** | \*p: 6 of 7 words against, in both. \*ŋ: 3 of 4 against in Lakalei, 4 of 4 in Idaté |
| B, sister of Central Timor | **Survives** | \*p loss is common enough in the region to have happened twice |
| C, inside Timor-Babar | **Survives** | No secure word keeps \*p |

**The placement is not settled: A, B and C all survive.** What does follow is the next point.

### T3: \*b > *h* is no evidence for a sister relationship

The study has counted \*b as pointing to Central Timor (0 of 8 and 0 of 9 words on the other side). If Grimes and Edwards's own classification is right, that inference fails:

1. Welaun has *f* and Maubara Tokodede has *v*. Proto-Central-Timor therefore did not have *h*. Neither did Proto-Nuclear-Central-Timor or Proto-Tokodede.
2. Their classification accordingly lists \*b > *h* separately under Kemak, Liquiçá Tokodede and Mambae.
3. If Lakalei-Idate split off *before* Proto-Central-Timor (B), or belongs to Timor-Babar (C), its *h* cannot be inherited together with theirs. It arose separately or spread by contact.
4. It could be inherited only if Lakalei-Idate were inside Nuclear Central Timor, in a branch with Mambae or with Kemak. That is a case of A, and has 'ear' against it (T1). It would also need \*p to disappear without passing through *h*, because \*b was already *h* there and the two never merged. G3 has \*p pass through \*\*h.

So the likeness in \*b is real, but it decides between A and the rest, not between B and C. This is a deduction from G1, G3 and G4 plus the assumption that *h* does not turn back into *v* or *f*. It does not depend on how many \*b words there are. The facts about Welaun and Maubara were already noted in E58; what is new is the consequence for each position.

### T1: words that Proto-Central-Timor could not have passed on, unless they are loans

| Word | Central Timor | Lakalei | Idaté | Possible source nearby |
|---|---|---|---|---|
| 'ear' \*taliŋa | *lika-t, liga-r, teligi, tliga* | *tina* | *talina* | none for Idaté *talina*: Tetun *tilun*, Habu *hinan*, Galoli (Talur) *kinaron*, Dadu'a *kina* all lack *tal-* |
| 'earth' \*daRəq | *lai, rae, rae, rae* | *lare* | *larek* | Dadu'a *rare*. Not Tetun or Habu *rai*, nor Galoli *rea* |
| 'bone' \*duRi | *lui-t, rui-r, rui, rui* | *ruin* | *lurik* | Dadu'a *ruri*. Not Tetun, Habu or Galoli *ruin* |

- **By the declared rule, no sound reaches two secure words, so A *stands*.** 'Ear' is the only word against it with no possible source. 'Name', 'ten' and 'swim' also have *n*, but Tetun has the same forms.
- **It turns on Dadu'a.** Dadu'a belongs with the languages of Atauro and is also spoken on the north coast of Timor. That is believed to be due to a migration from Atauro, a belief Grimes and Edwards say needs investigation (ch. 4, citing Penn 2006: 4). No date is given. A loan would have to explain initial *l* in both words, and 'earth' in Lakalei too, about 55 km from Dadu'a. That makes it less likely but does not exclude it.
- **If Dadu'a is excluded,** \*R has two secure words and \*ŋ one. A is then *weakened*, one \*ŋ word short of *refuted*.
- **Lakalei alone** has 'ear' and 'earth'. Its *ruin* is the same as Tetun and may be a loan.
- **The losses of \*R do not match.** Central Timor lost it in 'earth' and 'bone', where Idaté keeps it. Mambae kept it in 'blood' (*lara*), where Lakalei and Idaté lost it. G2 treats loss *in the same words* as a mark of Central Timor.
- **Languages of Wetar and Atauro keep \*R in 'earth' and 'bone' too** (*rare, ruri*), like Dadu'a. Keeping a sound is not evidence of a shared branch.
- **Not counted, though they look similar:** 'egg' *telor* and 'tail' (vowel lowering shows \*R was still there in Proto-Nuclear-Central-Timor; *telor* could be Malay), 'dry in the sun' *awari*, and 'saliva' *ʔabar*.
- **One word fits A:** Lakalei *sakulu* 'ten', possibly a Mambae loan.

### T4: position C

'Blow' is the only word that keeps \*p, and it may be sound-symbolic. The order also works: \*p was lost before \*b became *h*, or the two would have merged. C predicts that order, but B allows it.

### T5: how much \*p tells between B and C

| Rate of \*p > *h* or zero | Hits | Likelihood ratio, C over B | Class |
|---|---|---|---|
| By subgroup outside Timor-Babar | 6 of 8 | 1.4 | does not decide |
| By language within Central Timor (Welaun) | 1 of 4 | 3.0 | on the line for *leans to Timor-Babar* |

The first line counts a subgroup if any member has the change, so it overstates how easily one language gets it. Neither line comes near 10. Grimes and Edwards call the change "exclusive to Timor-Babar" as a shared change of a whole subgroup, but they also describe weakening of \*p as an areal tendency.

### T6: what each result rests on

| Dropped | What falls |
|---|---|
| G1 (\*ŋ > \*\*g) | 'Ear' no longer counts against A; 'earth' and 'bone' still do if they are not loans. T3 stands |
| G2 (\*R) | 'Earth' and 'bone' no longer count against A, whatever their source. T3 stands |
| G3 (\*p) | T4 and T5 lose their basis. T3 loses its last argument, not its first three |
| G4 (Maubara *v*, Welaun *f*) | T3 falls |
| Welaun as a Central Timor language | T1 and T3 stand, through Maubara; T5 (b) loses its one hit |
| E1 (\*ŋ > n withdrawn) | Nothing above uses \*ŋ > n for Timor-Babar |
| M (no undoing of mergers or loss) | T1 and T3 fall |

### Hull's later view (H2)

As reported, it makes Mambae, Kemak and Tokodede offshoots of Idalaka. They keep \*p, which Lakalei and Idaté have lost, so they cannot come from the language as it is now, only from an earlier stage that still had \*p. That is close to position B. Calling Idalaka Fabronic as well points to C. The article has been requested and has not been read, so this goes no further.

### Seen afterwards, not declared

**Lakalei-Idate cannot come from Proto-Eastern-Timor either**, if that language had lost \*R as Grimes and Edwards define it. Idaté keeps *r* in *larek* 'earth', *lurik* 'bone', *senar* 'fry' and *noor* 'coconut', and no neighboring Eastern Timor language does. This agrees with their placing it on its own branch, and leaves open that the two groups share an earlier ancestor.

### What would decide between B and C

An innovation that Lakalei-Idate shares with all of Central Timor and no Timor-Babar language, or with Timor-Babar and no Central Timor language. E70 looked for these and found none that passes. Completing the case against A takes two things: one more \*ŋ word with *n* that no neighbor could have supplied, and grounds for excluding Dadu'a as the source of 'earth' and 'bone', or two other \*R words.
