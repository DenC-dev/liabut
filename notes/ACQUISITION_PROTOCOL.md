# Primary-source acquisition and import protocol

**Status: acquisition pending.** This document specifies exactly what to retrieve and how to turn it into auditable Liabut data. It does not claim that any archive files have been downloaded or transcribed.

## 1. Retrieval targets

### PARADISEC OE8: Welaun

Retrieve these three wordlist items separately:

| Item | Lect/locality | Expected materials | Intended use |
|---|---|---|---|
| [Welaun20171204_OeleuWordlist](https://catalog.paradisec.org.au/repository/OE8/Welaun20171204_OeleuWordlist) | Welaun, Oele'u (Bauhoo) | Original transcription, typed phonemic transcription, audio, incomplete TextGrid | Baseline 265-item list |
| [Welaun20180110_MaheinWordlist](https://catalog.paradisec.org.au/repository/OE8/Welaun20180110_MaheinWordlist) | Welaun, Mahein (Bauda'ok) | Original transcription, typed phonemic transcription, audio, incomplete TextGrid | Locality comparison; do not merge automatically with Oele'u |
| [Welaun20180111_OeleuLongWdlst](https://catalog.paradisec.org.au/repository/OE8/Welaun20180111_OeleuLongWdlst) | Welaun, Oele'u (Bauhoo) | Typed phonemic TSV, PDF, audio and TextGrid | Largest immediate lexical expansion (630 elicited items) |

Also retrieve the two Oele'u/Mahein story records if access and time permit. They are text sources, not extra wordlist sessions. The combined `BeluWordlists` TSV is a derivative merge of the 265-item survey lists; it is not an independent fourth list and should not be counted again.

**Important metadata caveat:** PARADISEC labels the Welaun items with the Kemak ISO code. Preserve Welaun as the language/lect in Liabut and retain the archive's code only as source metadata. For the 630-item session, five named informants participated in one elicitation event. This is one group-elicitation sample, not five independent speaker lists.

### PARADISEC VD1: Idaté

Retrieve [idt20140210_wordlist](https://catalog.paradisec.org.au/repository/VD1/idt20140210_wordlist), the 226-item Idaté wordlist recorded and transcribed by Virginia Dawson. Then retrieve the six Idaté story records listed in `wordlist_sources_audit.md` if lexical-text extraction is feasible.

The 226-item count is the source's elicitation size, not the number of new Liabut observations. The existing Cribas Idaté LexiRumah list contains 149 forms; overlap must be resolved item by item. Preserve the VD1 variety/locality metadata and do not merge it with the Laclubar Idaté material from Ferreira or Purwa.

### Lakalei

1. Obtain Hull (1998), “The basic lexical affinities of Timor's Austronesian languages: A preliminary investigation,” *Studies in Languages and Cultures of East Timor* 1. Glottolog identifies it as a comparative/wordlist source and explicitly indexes Lakalei and Idaté. Bibliographic databases disagree on the terminal page: Glottolog/ASJP report 97–174, while other bibliographies cite 97–202. Verify the physical or scanned copy before fixing pagination.
2. Obtain Edwards (2021), *Rote-Meto Comparative Dictionary*, and extract only the Lakalei and Idaté entries in the eastern-Timor comparison table (pp. 77–86). These are comparative attestations, not a new independent field list.
3. Obtain Collins et al. (2006), “Quantitative Ethnobotany of Two East Timorese Cultures,” *Economic Botany* 60(4): 347–361, DOI [10.1663/0013-0001(2006)60[347:QEOTET]2.0.CO;2. The accessible abstract confirms that the study compares Laklei and Idaté medicinal-plant traditions across 86 species, with 11 species used by both cultures and only six similar mentions. That establishes a potential source of language-attributed plant terminology, but does not itself expose a wordlist. Inspect the full article and tables for vernacular plant names. Only import a name if the article attributes it unambiguously to Lakalei or Idaté and provides enough context to identify the lexical item. See the [FAO AGRIS record](https://agris.fao.org/search/en/providers/122535/records/65df794fb766d82b1801ef3d) and [bibliography entry](https://andrewlkline.github.io/bibliography/).
4. Check Hull (2002), *The Languages of East Timor*, for a distinct Lakalei description or data source. Andrew Kline's separate language-resources page lists Hull (2002) under Lakalei, while the current bibliography page lists Collins et al. (2006) there. Do not treat a repeated citation to Hull (1998) as an additional dataset.

## 2. How to retrieve PARADISEC materials

PARADISEC's current workflow requires a user account. Sign up at the [catalogue](https://catalog.paradisec.org.au/), confirm the account, sign in, open each item above, and accept the applicable access conditions. “Open” still means subject to PARADISEC's access agreement. If the item page does not expose files after login, contact PARADISEC at admin@paradisec.org.au and ask for access to the specific collection/item identifiers listed above.

Official access instructions:
- [PARADISEC getting started](https://paradisec-archive.github.io/PARADISEC_workflows/02_getting-started.html)
- [PARADISEC deposit/access information](https://www.paradisec.org.au/deposit/)
- [Access conditions and permissions](https://www.paradisec.org.au/deposit/how-to-administer-your-account/)

Download all available text/annotation files and the audio. Keep the original filenames. Do not rely on a PDF alone if a TSV or TextGrid is available. Do not redistribute archive files or derived transcriptions outside their access terms.

## 3. Required staging layout

Keep raw files separate from processed data:

```text
data/raw/paradisec/OE8/
  Welaun20171204_OeleuWordlist/
  Welaun20180110_MaheinWordlist/
  Welaun20180111_OeleuLongWdlst/
data/raw/paradisec/VD1/
  idt20140210_wordlist/
  stories/
data/raw/hull1998/
data/raw/collins2006/
data/staging/source_transcriptions/
```

Add a source manifest beside each downloaded item containing:
- archive collection and item identifier;
- original filename, file size and SHA-256;
- retrieval date and access/licence statement;
- language and lect label as used by the source;
- locality, date, collector, transcriber and informants where supplied;
- file role (original transcription, normalized transcription, audio, annotation, scan).

Raw files must remain immutable. Any normalization belongs in a separate derived file with a script or documented transformation.

## 4. Canonical transcription table

Do not import directly into the analysis tables. First build a staging table with at least these columns:

| Field | Meaning |
|---|---|
| `source_id` | Stable source key, e.g. `paradisec_OE8_Welaun20180111_OeleuLongWdlst` |
| `item_id` | Elicitation item or source row identifier |
| `language` | Normalized language name (Welaun or Idaté) |
| `lect` | Local variety, not just macro-language |
| `locality` | Source locality verbatim |
| `date` | Recording/elicitation date |
| `gloss_original` | Prompt/gloss exactly as supplied |
| `form_original` | Original transcription exactly as supplied |
| `form_typed` | Archive's typed/phonemic form, if separate |
| `form_verified` | Form verified against audio; blank until checked |
| `speaker_or_group` | Informant(s), preserving group-session status |
| `transcriber` | Named transcriber, if supplied |
| `recording_offset` | Audio timestamp or TextGrid interval, if available |
| `page_or_row` | Page, table, row or item number |
| `notes` | Uncertainty, alternatives, editorial notes |

Never overwrite `form_original`. If the original and typed forms disagree, retain both and mark the discrepancy for audio review. The archive descriptions specifically warn about segment-presence differences, including glottal stops.

## 5. Deduplication and quality control

Run these checks before any form enters the analysis:

1. **Within-source duplicates:** repeated glosses, alternate responses, synonyms and repeated elicitation prompts.
2. **Across-source duplicates:** Oele'u 265 vs Oele'u 630; Oele'u vs Mahein; VD1 vs the existing 149-form Cribas Idaté list; all sources vs existing Liabut data.
3. **Prompt alignment:** map glosses to Concepticon concepts only after checking prompt meaning. Do not align by row number alone.
4. **Form normalization:** preserve source spelling; store a separately generated normalized form. Do not strip glottal stops, length, stress, or other contrasts as cosmetic cleanup.
5. **Audio audit:** prioritize every orthographic/transcription disagreement and every form used in a focal sound-correspondence argument.
6. **Cognacy:** do not infer cognacy from string similarity alone. Keep cognate judgments separate from transcription and concept alignment.
7. **Dependence:** record the source/session as the sampling unit. A group list, a derivative combined TSV, and multiple files from the same session do not create independent observations.

Produce a duplicate report with one row per candidate match, the compared source IDs, concept, original forms, match type, decision, and reviewer. No automatic deletion: every collision needs a traceable keep/merge/separate decision.

## 6. Analysis gate

No new observations should be added to the released corpus until:
- raw files and hashes are present;
- source permissions are recorded;
- all rows have source and locality metadata;
- duplicates have been reviewed;
- audio-critical discrepancies have been resolved or explicitly marked uncertain;
- the source-specific transcription and deduplication scripts pass QA.

After that, create a new versioned data release, rerun the full reproducibility workflow, and report results separately by lect/locality before any pooled analysis. The 630-item Welaun group session must not be treated as 630 independent speaker observations; it is 630 elicitation responses from one session.

## 7. Current retrieval status (16 December 2026)

No OE8, VD1 or Hull source files were successfully transferred in this session. Direct catalogue/API pages were inaccessible to the current browser tool, and the local runtime could not resolve the external hosts. A search result appeared to associate a University of Melbourne bitstream URL with Hull (1998), but opening that exact URL returned an unrelated Lisa Palmer paper. That URL is therefore **not a verified Hull download** and must not be used as one.

The next concrete action is account-based retrieval through PARADISEC, followed by a local file upload or shared folder. Until the actual files are available, Liabut has source leads and an import protocol, not additional lexical data.


### Dawson (2014) underlying lists: priority request

Edwards (2018: 86, fn. 21) explicitly cites Virginia Dawson, personal communication (2014), as the source for the Lakalei and Idaté forms in Table 29. This is now the highest-priority Lakalei data lead because it points to an actual underlying comparative list rather than another secondary classification. Request from Owen Edwards (and, if appropriate, Virginia Dawson) the exact list(s) used, their locality and informant metadata, original prompt sheet, transcription conventions, and permission terms. Ask specifically whether the Idaté forms are identical to the PARADISEC VD1 226-item wordlist and whether the Lakalei forms come from a separate list or a subset of another collection. Until that is answered, do not treat Dawson p.c. 2014, VD1, and Edwards's published table as independent sources.

The published benchmark is documented in [edwards_2018_external_benchmark.md](../results/literature/edwards_2018_external_benchmark.md). The University of Hawaiʻi repository provides the [official Edwards (2018) record](https://hdl.handle.net/10524/52421) and a direct [PDF file link](https://evols.library.manoa.hawaii.edu/bitstreams/09525319-6034-4e97-b77a-d11ad49d1751/download). The PDF link is verified from the repository's file listing, although it was not successfully transferred into this working environment.


## 8. Edwards (2018) initial-*R diagnostic: newly identified gap

Edwards's Table 29 (printed p. 87) has separate columns for initial PMP *R- and medial *-R-. The subgroup diagnostic is **initial *R- > Ø in Lakalei**, contrasted with **initial *R- > r in Idaté**. Both are shown with medial *-R- > w. Do not pool these environments.

Liabut's current token atlases were queried for every focal-lect token with target `R`. The extracted [e58_r_reflex_audit.csv](../results/literature/e58_r_reflex_audit.csv) contains 21 records: 12 from the expert atlas and 9 from the automatic atlas. All 12 expert records and 8 automatic records are medial; the remaining automatic record is final. There are no initial *R- records. The existing hand-coded E58 *baqəRu/*duRi comparison concerns medial *R and is not a test of Edwards's initial *R- criterion.

The reproducible extractor is [src/46_addendum18_r_audit.py](../src/46_addendum18_r_audit.py). The next acquisition should target initial-*R words in both Lakalei and Idaté, and should verify the medial *-R- > w control separately. This gap is missing evidence, not a negative result. The official [Edwards (2018) PDF](https://evols.library.manoa.hawaii.edu/bitstreams/09525319-6034-4e97-b77a-d11ad49d1751/download) provides the diagnostic in Table 29 and pp. 87–88.


The source-table extraction is available as [e58_r_source_audit.csv](../results/literature/e58_r_source_audit.csv). It contains 16 Table 04-10 entries for the focal lects. Six per lect are marked cognate and all are medial *-R-; the two non-cognate entries per lect include the only initial *R- candidate, *Rumaq ‘house’ (Lakalei `lehu`, Idaté `ada`). Both are explicitly marked `Cognate=False`. Do not promote them into the cognate corpus without an independent linguistic reassessment and transparent revision of the source coding.
