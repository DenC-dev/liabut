# Ferreira (2005) Idaté dictionary: source audit

**Status:** newly located primary lexical source; not yet incorporated into the phylogenetic matrix.

## Bibliographic record and access

Luísa Ferreira, *Ma Ta Su’ar Idate, Mai Ita Koalia Idate*. Timor Loro Sa’e-Nippon Culture Center, 25 October 2005, 39 numbered pages. Digitised OCR copy: https://vici.marianklamer.org/uploads/1/2/4/7/124768088/ferreira_2005_idate_dictionary-ocr.pdf

The book identifies Laclubar as its speech community and describes Idaté as a language used in daily life alongside Tetun. The author says some forms in the language were not fully known to her and invites comments and corrections. The volume contains a basic word list (pp. 1–12), grammar and example sentences (pp. 13–26), and an alphabetical Idaté–Tetun–English vocabulary (pp. 27–39). It marks some Portuguese-origin words with (P).

## Why this matters to Liabut

The repository's D1 Idaté lect (`idat1237-cribas`) currently has 149 form rows, all attributed to `dawson14`. Ferreira is an independently authored 2005 Laclubar source, predating Dawson's 2014 survey. It therefore provides a second published witness for Idaté lexical forms and a way to check whether some apparent forms or sound correspondences are collector-specific.

This is not yet a new phylogenetic result. The dictionary is not a standardized 152-item word list, uses its own orthography, contains compounds and phrases, and has no IPA or full phonological explanation. Its entries must be mapped by meaning and compared form-by-form; dictionary items must not be added as independent cognate judgements.

## Targeted cross-check against D1

The table below records high-value glosses in Ferreira and the corresponding current D1 form. Page numbers refer to the printed pagination visible in the scan.

| Concept / gloss | Ferreira (2005) | Current D1 Idaté | Initial assessment |
|---|---|---|---|
| four | `at` (p. 1) | `at` / `aːt` | Exact lexical match; useful independent check on the *p reflex in the inherited numeral |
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

The current D1 values above were read from `data/d1/forms.csv` for `idat1237-cribas`. The source pages are identifiable in the scan: four at p. 1; water p. 38; ear and leaf pp. 36–37; tooth p. 35; mouth p. 39; cry p. 37; laugh, fall and new p. 34; far p. 28.

## Consequences for the decisive tests

1. **Do not rerun the full tree with this dictionary immediately.** First build a source-audit layer that distinguishes exact matches, orthographic variants, morphology, semantic mismatch and genuine lexical replacement.
2. **Revisit the *p > h / loss diagnostic.** Ferreira's `at` ‘four’ agrees with the existing D1 `at` and the PMP comparison used in the paper. This is an independent published Idaté attestation, not a new independent sound-change environment: it is the same lexical item.
3. **Revisit the decisive lexical sets.** `sero` ‘cry’, `mali` ‘laugh’, `manahu` ‘fall’, `rok` ‘leaf’, `nean` ‘tooth’, and `yibar` ‘mouth’ should be compared against the exact cognate-set and Grimes–Edwards table entries before any recoding.
4. **Do not treat agreement as independent confirmation of ancestry.** Ferreira and Dawson may represent different collectors and dates, but the forms can still reflect the same Laclubar speech community, contact history, and lexical tradition.
5. **Permissions:** the scanned volume bears © Timor Loro Sa’e-Nippon Culture Center. No open redistribution licence was located. Cite it and keep any transcription limited to research/audit needs unless permission for broader reproduction is obtained.

## Source limitations

The OCR is imperfect (including inconsistent spellings of the title and language name). The author explicitly notes uncertainty about some forms. The dictionary's English glosses and Tetun equivalents are useful metadata, but they do not substitute for elicitation, IPA transcription, cognacy judgements, or specialist review. The dictionary is a source lead and independent lexical witness, not a decisive classification test.

## Immediate next research step

Create a row-level Ferreira–D1 concordance for all dictionary entries that can be aligned to Concepticon/ABVD concepts. Keep the Ferreira spelling exactly as printed, record printed page, retain the Tetun and English glosses, and assign a transparent match class. Only after this audit should the team decide which entries are eligible for a separately labelled sensitivity analysis.
