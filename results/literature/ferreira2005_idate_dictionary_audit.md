# Ferreira (2005) Idaté dictionary: source audit

**Status:** newly located primary lexical source; not yet incorporated into the phylogenetic matrix.

## Bibliographic record and access

Luísa Ferreira, *Ma Ta Su’ar Idate, Mai Ita Koalia Idate*. Timor Loro Sa’e-Nippon Culture Center, 25 October 2005, 39 numbered pages. Digitised OCR copy: https://vici.marianklamer.org/uploads/1/2/4/7/124768088/ferreira_2005_idate_dictionary-ocr.pdf

The book identifies Laclubar as its speech community and describes Idaté as a language used in daily life alongside Tetun. The author says some forms in the language were not fully known to her and invites comments and corrections. The volume contains a basic word list (pp. 1–12), grammar and example sentences (pp. 13–26), and an alphabetical Idaté–Tetun–English vocabulary (pp. 27–39). It marks some Portuguese-origin words with (P).

## Locality control: Laclubar is not the D1 Cribas locality

Ferreira's introduction identifies the speech community as Laclubar and lists six sucos: Batara, Fatumakerek, Funar, Manelima, Orlalan and Sananain. The D1 lect used in the main analysis is explicitly `idat1237-cribas`. Timor-Leste's administrative records list Cribas under Manatuto-Vila, separately from the Laclubar post, whose six sucos match Ferreira's list (Jornal da República, 13 June 2003; see https://www.mj.gov.tl/jornal/?q=node%2F5031). Thus Ferreira's source is not a second transcription of the same Cribas variety: it is a Laclubar locality sample.

This changes how the crosswalk should be interpreted:

- Exact matches such as `at`, `hitu` and `butin` are cross-locality corroborations.
- Differences such as `wer` vs `we`, `talinan` vs `talinar`, `nean` vs `near`, and `yibar` vs `ibar` may reflect locality-level variation, orthographic practice, or elicitation differences; they must not automatically be treated as errors or chronological change.
- Ferreira's forms should **not** be merged into the Cribas D1 lect. If a larger, standardized crosswalk can be assembled with permission, Laclubar should be treated as a separate candidate lect and tested against Cribas as an intra-Idaté comparison.

## Why this matters to Liabut

The repository's D1 Idaté lect (`idat1237-cribas`) currently has 149 form rows, all attributed to `dawson14`. Ferreira is an independently authored 2005 Laclubar source, predating Dawson's 2014 survey. It therefore provides a second published witness for Idaté lexical forms and a way to check whether some apparent forms or sound correspondences are collector-specific.

This is not yet a new phylogenetic result. The dictionary is not a standardized 152-item word list, uses its own orthography, contains compounds and phrases, and has no IPA or full phonological explanation. It also represents Laclubar rather than the Cribas D1 locality, so it must not be pooled into that lect. Its entries must be mapped by meaning and compared form-by-form; dictionary items must not be added as independent cognate judgements.

## Targeted cross-check against D1

The table below records high-value glosses in Ferreira and the corresponding current D1 form. Page numbers refer to the printed pagination visible in the scan.

| Concept / gloss | Ferreira (2005) | Current D1 Idaté | Initial assessment |
|---|---|---|---|
| four | `at` (p. 1) | `at` / `aːt` | Exact lexical match; Tetun equivalent is `hat`; useful independent check on *p loss in this inherited numeral |
| seven | `hitu` (p. 1) | `hitu` | Exact lexical match; PMP *pitu has initial `h`; confirms the other major *p reflex pattern |
| white | `butin` (p. 4), Tetun `mutin` | `butin` | Exact Idaté match; candidate *ma-p > b correspondence, but repository screens it as an Indonesian `putih` lookalike and a Tetun lookalike, so it remains ambiguous and excluded from the primary matrix |
| water | `wer` (p. 38) | `we` / `weː` | Shared root with a final rhotic discrepancy; check transcription and dialect/phonetic status |
| ear | `talinan` (p. 37) | `talinar` | Near-match; final nasal/rhotic difference needs source-level checking |
| tooth | `nean` (p. 35) | `near` | Near-match; final nasal/rhotic difference |
| mouth | `yibar` (p. 39) | `ibar` | Near-match; initial glide discrepancy |
| cry | `sero` (p. 37) | `nasero` | Shared lexical root appears possible; determine whether `na-` is morphology or part of the lexical form |
| laugh | `mali` (p. 34) | `malé` / `mali` | Close match; vowel/diacritic difference |
| fall | `manahu` (p. 34) | `manahu` | Exact form match |
| new | `morin` (p. 34) | `móri` / `mori` | Shared root with final nasal discrepancy |
| leaf | `rok` (p. 36) | `airo` | Lexical disagreement; investigate whether `rok` means leaf broadly or is a specific leaf/plant term |
| far | `arok` (p. 28) | `aro` | Near-match; final stop discrepancy |

The current D1 values above were read from `data/d1/forms.csv` for `idat1237-cribas`. The source pages are identifiable in the scan: four and seven p. 1; white p. 4; water p. 38; ear and leaf pp. 36–37; tooth p. 35; mouth p. 39; cry p. 37; laugh, fall and new p. 34; far p. 28.

## Consequences for the decisive tests

1. **Do not rerun the full tree with this dictionary immediately.** First build a source-audit layer that distinguishes exact matches, orthographic variants, morphology, semantic mismatch and genuine lexical replacement.
2. **Revisit the *p > h / loss diagnostic.** Ferreira's `at` ‘four’ and `hitu` ‘seven’ agree with the D1 Idaté forms and the expected PMP *əpat and *pitu reflexes. The dictionary directly contrasts Idaté `at` with Tetun `hat`, while both have `hitu` for seven. These are independent published attestations of the two distinct reflex outcomes, not new cognate sets.
3. **Treat `butin` ‘white’ cautiously.** Ferreira lists Idaté `butin` and Tetun `mutin` (p. 4), matching the D1 form. The repository's Indonesian-loan screen excludes the item from the primary matrix because it resembles Indonesian `putih`. A separate Tetun-lookalike sensitivity screen also flags it, but records the verdict as probably inherited (*ma-p > b in Idaté versus m in Tetun). These are distinct screens, and the competing assessments remain unresolved. It is a useful candidate for a dedicated borrowing-versus-inheritance audit, but should not be added to the primary matrix without adjudication.
4. **Revisit the decisive lexical sets.** `sero` ‘cry’, `mali` ‘laugh’, `manahu` ‘fall’, `rok` ‘leaf’, `nean` ‘tooth’, and `yibar` ‘mouth’ should be compared against the exact cognate-set and Grimes–Edwards table entries before any recoding.
5. **Do not treat agreement as independent confirmation of ancestry.** Ferreira and Dawson may represent different collectors and dates, but the forms can still reflect the same Laclubar speech community, contact history, and lexical tradition.
6. **Permissions:** the scanned volume bears © Timor Loro Sa’e-Nippon Culture Center. No open redistribution licence was located. Cite it and keep any transcription limited to research/audit needs unless permission for broader reproduction is obtained.

## Source limitations

The OCR is imperfect (including inconsistent spellings of the title and language name). The author explicitly notes uncertainty about some forms. The dictionary's English glosses and Tetun equivalents are useful metadata, but they do not substitute for elicitation, IPA transcription, cognacy judgements, or specialist review. The dictionary is an independently authored lexical witness, not a decisive classification test. Its numeral entries strengthen the existing *p reflex audit; its `butin` entry opens a separate, unresolved question about *ma-p > b and contact.

## Immediate next research step

Create a row-level Ferreira–D1 concordance for all dictionary entries that can be aligned to Concepticon/ABVD concepts. Keep the Ferreira spelling exactly as printed, record printed page, retain the Tetun and English glosses, and assign a transparent match class. Only after this audit should the team decide which entries are eligible for a separately labelled sensitivity analysis.
