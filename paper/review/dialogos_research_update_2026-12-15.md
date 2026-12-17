# Diálogos revision research memo (15 December 2026)

**Purpose.** This memo records a source-based reassessment of the current Liabut repository for a possible submission to Diálogos (UNTL). It is a research and revision memo, not a replacement manuscript and not a claim that new source material has already been incorporated into the data.

## 1. Current evidence: keep the questions separate

The manuscript asks whether Lakalei-Idaté belongs with Central Timor (Hull's Ramelaic/Idalaka proposal) or within Timor-Babar (Edwards and Grimes & Edwards). The current repository contains three distinct evidentiary layers which must not be collapsed.

1. **Pre-registered lexical result.** The original decision rule and Addendum 12 leave C1 unresolved. The repository's second-round lexical work likewise says vocabulary does not adjudicate the competing placements. The paper must retain this status when describing the pre-registered/lexical result.
2. **Post-hoc comparative-phonological audit (Addendum 17, E58–E59).** This is a new and potentially important result, but it was written after prior results were seen. It must be labelled exploratory/post hoc, not retroactively treated as confirmatory.
3. **Historical classification.** A classification based on shared sound changes is not equivalent to a majority vote among lexical trees, nor to a combined matrix in which 1,353 lexical characters swamp a small number of phonological characters.

### E58: what the repository's actual files report

The machine-readable summary (results/literature/e58_summary.json) reports 15 Central Timor changes with data. Of the four changes classified by the repository as Proto-Central-Timor innovations, Lakalei-Idaté shares **zero**:

- *ŋ > g/k: not shared; the isolated Lakalei k-form is assessed as a probable Mambae loan.
- *R > ∅ in the *baqəRu/*duRi class: not shared; Lakalei-Idaté retains r in the listed forms where Central Timor loses it.
- *-uR# > o: not shared.
- *z > s: not shared.

The same audit identifies *p > h/∅ and *ŋ > n as Timor-Babar-type reflexes. The *p token test is the clearest numerical contrast in E58: the repository records 91:2 for Nuclear Central Timor, 4:43 for the other Timor-Babar lects, and 1:5 for Lakalei-Idaté after removing Tetun-like tokens (four distinct etyma). Fisher's test gives p = 1.73 × 10⁻⁶ against Nuclear Central Timor and p = 0.465 against the other Timor-Babar lects. For *ŋ, Lakalei-Idaté has 0:10 non-Tetun-like tokens, with p = 0.000162 against Nuclear Central Timor and p = 1.0 against the other Timor-Babar lects.

The updated analysis also writes `results/literature/e58_etyma_audit.csv`, a row-level audit grouped by atlas, lect and etymon. It records the reflexes and whether each etymon shows Central-Timor-type, Timor-Babar-type, mixed or other outcomes. This makes the source observations inspectable without treating multiple tokens from one etymon as independent replications. The table is descriptive and does not replace specialist review.

These results are consistent with the repository's stated comparative-method reading: the available reflexes favour Timor-Babar rather than Proto-Central-Timor membership. However, the counts are token counts, not independent language-level replications; the *ŋ > n change is also found in Sika; and the audit is post hoc. The paper must report the underlying etyma, environments, source rows and exclusions, not only the p-values. It should not call every Timor-Babar-like feature an exclusive shared innovation without checking exclusivity and possible diffusion.

Other results also need even-handed treatment. Lakalei-Idaté's *b > h and *k > ∅ are shared with Galoli and are explicitly classified as **not** Proto-Central-Timor innovations. *j > l is partial and based on few distinct etyma. *ma-p > b is shared with both Central and eastern languages and therefore does not discriminate between C1 alternatives.

### E59: correction to the *butin* exclusion

The E59 file reports that Idaté /butin/ 'white' continues *ma-putiq and that initial b- occurs across Central and eastern Timor, while Tetun has m-. It concludes that the Indonesian-loan flags on the Idaté 'white' and 'hot' forms are false positives caused by the [p] allophone of /b/ in the Dawson transcription. The exclusions were deliberately left in place, so the principal lexical estimates do not change. This is a correction to the interpretation of the source form, not a new independent subgroup diagnostic. The paper should disclose it and explain why the primary matrix remains unchanged.

## 2. What the earlier referee review still requires

The mock referee report identifies serious limitations that remain relevant to a humanities-facing submission:

- The lexical analyses are sensitive to cognate coding and do not consistently recover accepted sound-change-defined groups in the region.
- Lakalei and Idaté do not reliably form a clade when analysed separately; their proximity to different neighbours is compatible with contact and/or a dialect continuum.
- Several supposedly innovative lexical sets are retentions, compounds, coding splits or doubtful cognates. The decisive-comparisons table still has blank specialist-reconstruction and specialist-verdict fields.
- The triplet test does not by itself distinguish descent from contact, and the ABC model is poorly identified by its current statistics.
- Rooting and the placement of the Flores pair materially affect interpretation of lexical trees.
- Equal-weight concatenation of a very large lexical matrix and a small sound-change matrix cannot demonstrate independent agreement between the two evidence types.

The response-to-review-v2 and Supplement already address many of these points. The revision should use those materials rather than recreate old claims. In particular, the article should not revive “leans towards Central Timor” as its overall conclusion.

## 3. Defensible conclusion at the present stage

The strongest statement currently justified is:

> The pre-registered lexical analysis does not resolve whether Lakalei-Idaté belongs with Central Timor or Timor-Babar. A later, explicitly post-hoc comparison of the reflexes reported in Grimes and Edwards's comparative tables finds no Lakalei-Idaté sharing of the four Proto-Central-Timor innovations for which data are available, while its *p reflexes are consistent with the Timor-Babar pattern. This comparative-phonological evidence therefore favours the Timor-Babar placement. The result is provisional because the audit is post hoc, the relevant sound-change sample is limited, some changes are not exclusive to the proposed subgroup, and the underlying forms require independent specialist checking. The available evidence does not establish Lakalei-Idaté's exact internal position within Timor-Babar or exclude a history of contact and dialect continuity.

This is a definite directional result with explicit limits. It is more accurate than either (a) saying all evidence is unresolved, which hides E58, or (b) declaring Timor-Babar conclusively proven, which overstates a post-hoc audit.

## 4. Data expansion: ranked plan and admissibility rules

The main bottleneck is not the number of regional lects. D1 already contains 70 Timor-region lects and 10,555 forms over 152 concepts; the model-based matrix uses 24 lects. The bottleneck is source coverage and independent locality coverage for the two focal varieties.

### Highest-priority additions

1. **PARADISEC collection VD1, Idaté texts and wordlists (Dawson, Edwards et al. 2014).** Retrieve the catalogue records and assess access conditions. Determine whether the records are fuller versions of the Dawson list already represented in D1 before counting anything as new.
2. **Purwa et al. (1994), Struktur bahasa Idate.** Retrieve the 122-page grammar and extract only glossed forms with page-level provenance. Record whether examples are elicited, cited or paradigmatic.
3. **Ferreira (2005), Ma Ta Su'ar Idate.** The repository's source audit identifies a 39-page Laclubar dictionary. It is a distinct locality from D1's Cribas Idaté. Build a separate Laclubar concordance, preserve printed spellings and page numbers, and do not merge it into Cribas. Check permission before redistributing a transcription.
4. **Hull (1998), comparative wordlists.** Obtain through interlibrary loan. This is the key Lakalei lexical source beyond LexiRumah. Digitise only under applicable permissions and keep the original table and page references.
5. **Hull (2001b), comparative morphology.** Extract agreement prefixes and possession patterns for a separate morphological test. Morphological evidence should not be folded into lexical cognate counts.
6. **Grimes & Edwards (2026) underlying field lists.** Request the unpublished 494-item Idaté/Lakalei lists and associated metadata. The publicly available comparative tables are not a substitute for the full questionnaire data.
7. **Comparative controls.** Add independently sourced Mambae, Tokodede, Kemak, Galoli and Welaun material only where it improves locality or concept coverage and can be aligned without conflating dialects.

### Data schema for every new form

Each row should retain: source ID; bibliographic citation; page/table/line; collector; elicitation date; locality/suco; language variety; original orthography; IPA only where supplied or defensibly transcribed; original gloss; normalized concept ID; grammatical/morphological segmentation; source's own cognacy statement; proposed etymon; sound correspondence; loan/retention status; uncertainty; permission/licence; reviewer and review date.

Do not turn dictionary entries into new independent cognate judgements merely because they repeat an existing word. A second source for the same locality is source corroboration, not another speaker or another independent cognate set. Keep Laclubar and Cribas separate. Keep loans, uncertain semantic matches, compounds and morphological material visible in the audit, not silently dropped.

### Expansion must stop before false precision

No new wordlist should enter the phylogenetic matrix until it has a documented concept crosswalk, source-level provenance, locality identity, and a review of cognacy and loan status. Report raw form counts, aligned concept counts, and usable cognate counts separately. Publish only data that may legally be redistributed; otherwise publish a reproducible concordance and access instructions.

## 5. Proposed Diálogos framing

A suitable historical-humanities framing is:

**Language, Contact and the Historical Classification of Timor's Austronesian Languages: Idaté and Lakalei in Comparative Perspective**

The article should explain why the classification matters for reconstructing Timor's linguistic past, while being careful not to infer population migrations or political identities directly from a tree. The main text should prioritize the historical question, comparative method, local linguistic context, source criticism and interpretation. Computational procedures, full matrices, exclusion logs, code and sensitivity results belong in a substantial supplement.

Suggested article structure:

1. Timor's linguistic landscape and the classification problem.
2. The histories and localities represented by Idaté and Lakalei sources.
3. Data sources, provenance and the problem of uneven coverage.
4. What lexical phylogenetics can and cannot test.
5. Lexical results and sensitivity to cognate coding.
6. Comparative phonology: the original atlas evidence and the post-hoc E58 audit.
7. Contact, dialect continuity and competing historical interpretations.
8. Conclusion: lexical non-resolution; post-hoc phonological evidence favouring Timor-Babar; unresolved internal placement.

The manuscript should not claim that the extra dictionary/field data have already been added. It should state that the present analysis uses the existing data and present the new sources as a documented next-stage expansion unless they are actually acquired, transcribed, checked and rerun.

## 6. Concrete work before submission

- Have an Austronesian historical linguist independently audit every E58 etymon and the decisive cognate sets in derived/audit/decisive_comparisons.csv.
- Re-run E58 with all token-level exclusions and a sensitivity analysis that treats possible diffusion and shared changes explicitly. Report results by etymon and by locality, not only pooled tokens.
- Revisit the sound-change sample with an explicit distinction between exclusive innovations, shared innovations, retentions and parallel changes.
- Obtain and separately encode the Idaté and Lakalei primary sources listed above.
- Update the article abstract, main text, conclusion and supplement so the lexical and phonological findings are never conflated.
- Count the final manuscript using the journal's full word-count rule, including references and notes; prepare the English and Portuguese abstracts and keyword sets.
- Ask the Diálogos editors whether this comparative historical-linguistics study fits the 2027 dossier before final submission.

## Repository sources inspected

- PROTOCOL.md, especially Addenda 12, 16 and 17.
- paper/liabut.md, paper/supplement.md.
- paper/review/referee_report.md, paper/review/response_to_referee.md, paper/review/response_to_review_v2.md.
- results/literature/e58_summary.json, e58_ct_innovations.csv, e58_token_tests.csv, e59_ma_p.json, e59_ma_p.csv.
- results/literature/wordlist_sources_audit.md, ferreira2005_idate_dictionary_audit.md.
- DATA_DICTIONARY.md, PROVENANCE.md, derived/audit/decisive_comparisons.csv.

**Status:** research synthesis only. No new lexical observations were added, no statistical model was rerun, and no source was silently incorporated into the primary matrix.
