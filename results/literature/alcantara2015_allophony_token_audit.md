# Alcantara (2015) allophony audit: correction to E16 tokenization

**Finding:** the E16 token table contains one phonetic/phonological mismatch that must be corrected before its individual consonant token is interpreted.

## Primary evidence

Alcantara (2015), printed p. 142 (USP PDF pp. 67–68), identifies /b/ as the phoneme and [p] as a sociolinguistically conditioned allophone. She reports [p] in word-initial position and less often intervocalically, with variation associated with speaker age and education. She gives the variants [ˈputin] ~ [ˈbutin] ‘white’ but the phonological representation is /ˈbutin/. Ferreira (2005:4) independently lists Idaté `butin` ‘white’ alongside Tetun `mutin`, corroborating the lexical form and the underlying /b/ reading.

Source: https://teses.usp.br/teses/disponiveis/8/8139/tde-11052015-171431/publico/2015_MaressaXavierAlcantara_VCorr.pdf

## Repository issue

The original `src/27_alcantara.py` selected the first phonetic variant for every alignment. In the ‘white’ entry (Appendix 2, no. 74, p. 142), that selects [putin] and aligns the PMP morpheme *ma-p as `p`. This conflicts with the thesis's own phonological analysis: the underlying form is /butin/, with [p] as a surface variant of /b/.

The affected row in `derived/alcantara2015_idate/tokens.csv` was therefore incorrect:

| Field | Before | Corrected |
|---|---|---|
| PMP target | `ma-p` | `ma-p` |
| Form used | `putin` | `butin` |
| Reflex | `p` | `b` |
| Class | `p` | `labial stop` |

The script now uses the phonological transcription for the `ma-p` target and preserves the phonetic transcription for other targets, because the phonological transcription suppresses glottalization that is relevant to the separate *k > ʔ check. A cross-check of all 17 lexical entries represented in the 41-token E16 table found this to be the only first-phonetic-variant/phonological mismatch that changes an aligned PMP consonant target. Entries 5 and 170 also show [b]~[β]~[p] variation, but their first variant is [b], matching the underlying /b/. This is a narrowly scoped correction, not a general replacement of phonetic data with phonological data.

## Effect on results

This correction **does not change E16's existing 11-character binary coding**. The `ma-p` token is not the plain `p` target used for `p_lenited`, nor the `b` target used for `b_lenited`. E16's Idaté `p_lenited=1` remains based on two separate *p tokens that both have zero reflexes in the selected forms. The corrected row should not be cited as evidence that Idaté retains inherited *p.

The important methodological result is that surface [p] in Idaté cannot be treated as a direct inherited *p reflex without checking the phonological representation and the speaker-conditioned variation. The Ferreira dictionary provides an earlier independent attestation of the same /b/-initial lexical form. The Indonesian-loan screen excludes it from the primary matrix as resembling `putih`; a separate Tetun-lookalike sensitivity screen marks it as probably inherited (*ma-p > b versus Tetun m). The source of the form remains unresolved. The corrected token audit is recorded in `results/literature/e16_alcantara_idate.json`. Any future expansion of the Idaté dataset must preserve both phonetic variants and underlying phonological analysis.

## Scope and limitations

- This is one corrected aligned token among the 41 tokens in the Alcantara-derived table.
- It does not invalidate the separate E2 result for *p reflexes in the current Idaté and Lakalei comparative list.
- It does not establish a new sound change or settle the subgrouping.
- The full 800-word corpus and 420-sentence corpus described in the thesis are not reproduced in Appendix 2; the appendix lists 184 examples used in the thesis. The thesis's underlying recordings/corpus were not located as an openly downloadable dataset.
