# Where do Idaté and Lakalei belong?

**A pre-registered lexical-phylogenetic test of two classifications of Timor's Austronesian languages**

Dennis Crowley, Phaistos Labs. Working paper, December 2026.

### **[Read the paper (PDF)](paper/liabut.pdf)** · [Supplement (PDF)](paper/liabut_supplement.pdf) · [Text on GitHub](paper/liabut.md) · [How to cite](#how-to-cite)

This repository, Liabut, holds the paper together with the data, code, protocol and results behind it.

## Abstract

Hull places Idaté and Lakalei with Mambae, Kemak and Tokodede; Grimes and Edwards (2026) place them in Timor-Babar, apart from Central Timor, on the evidence of \*p lenition. This study tests LexiRumah vocabulary using a protocol written before analysis, declared replications, and a second-round decision rule. The pre-registered lexical decision for C1 remains unresolved: lexical trees place Lakalei-Idate beside Central Timor, but support is sensitive to coding and taxon choice, Idaté alone splits support with neighboring Habu, and corrected topology tests do not reject either placement. A later, explicitly post-hoc comparative-phonological audit finds that Lakalei-Idate lacks two of the four Proto-Central-Timor innovations for which the Grimes and Edwards tables provide data (the other two are unclear), while its \*p and \*ŋ reflexes are compatible with the Timor-Babar pattern. This evidence leans towards Timor-Babar over Proto-Central-Timor membership, but remains provisional: only eleven words separate the two sides for \*p and \*ŋ, all the informative \*b words side with Central Timor, and some changes are not exclusive to Timor-Babar. A correction identifies false-positive Indonesian-loan flags on Idaté forms for 'white' and 'hot'; the exclusions remain, so principal lexical estimates are unchanged. Lakalei-Idate's exact position within Timor-Babar remains unresolved and requires specialist review and independent replication.

*C1 is the paper's main question: does Lakalei-Idate share a common ancestor with Central Timor, or with the other Timor-Babar languages?*

![Map of Timor and nearby islands showing the 24 languages in the tree analyses. Idaté and Lakalei lie between the Central Timor languages and the Eastern Timor languages.](paper/figures/map.png)

*Figure 1 of the paper. Lakalei-Idate (red) lies between Central Timor (blue) and the Eastern Timor languages of Grimes and Edwards (dark gray).*

## Main findings

| Evidence | Result | Status |
|---|---|---|
| Vocabulary, original decision rule | Unresolved | Pre-registered |
| Vocabulary, second-round decision rule | Unresolved: one of four conditions met | Rule declared before the analyses, after earlier results were known |
| Lexical trees | Lakalei-Idate beside Central Timor (posterior 0.91), but sensitive to coding and choice of languages | Exploratory |
| Sound changes, \*p and \*ŋ | Side with Timor-Babar in 10 of 11 informative words for Idaté and 9 of 11 for Lakalei | Post hoc |
| Sound changes, \*b | Side with Central Timor in all 9 informative words for Idaté and all 8 for Lakalei | Post hoc |
| Welaun | Consistent with Central Timor once easily borrowed words are set aside | Not settled by vocabulary |

Taken together, the evidence leans towards Timor-Babar and does not settle the question.

## Where the evidence for each part of the paper is

| Part of the paper | Files |
|---|---|
| Data | [`data/`](data), [`derived/`](derived/README.md), [data dictionary](DATA_DICTIONARY.md), [sources and permissions](PROVENANCE.md) |
| Design and declared rules | [Protocol and its dated addenda](PROTOCOL.md) |
| Every estimate in the main text, with its source file | [`results/principal_estimates.csv`](results/principal_estimates.csv) |
| Pre-registered tests | [Decision](results/decision.json), [results report](results/REPORT.md) |
| Primary analysis, root and robustness | [Record of every later analysis](results/LITERATURE.md), [`results/literature/`](results/literature) |
| Shared retentions and innovations | [The 47 decisive comparisons](derived/audit/decisive_comparisons.csv), [every exclusion](derived/audit/exclusions.csv) |
| Sound changes | [Reflexes of \*p](derived/audit/p_reflexes.csv), [`derived/reflex_atlas/`](derived/reflex_atlas), [`derived/sound_change_matrix/`](derived/sound_change_matrix) |
| Post-hoc sound-change audit | [Word-level counts](results/literature/e58_etymon_counts.csv), [reflexes by word](results/literature/e58_etyma_audit.csv) |
| Paper source and figures | [`paper/latex/liabut.tex`](paper/latex/liabut.tex), [`paper/make_figures.py`](paper/make_figures.py) |

The code is in [`src/`](src), numbered in the order it was written. Working documents that the paper does not rely on, including a technical overview and the plan for finding more word lists, are in [`notes/`](notes).

## Reproduce the paper

```bash
pip install -r requirements.txt
bash reproduce.sh principal   # main-text estimates, figures and PDFs, from the stored codings and trees
bash reproduce.sh full        # the whole pipeline from the upstream data (many hours)
```

[REPLICATION.md](REPLICATION.md) lists the software needed and what counts as agreement. [FULL_REPRODUCTION.md](FULL_REPRODUCTION.md) gives every command and marks the steps that need files obtained by hand. `bash paper/build.sh` rebuilds only the figures and PDFs.

## Checks, and what is still needed

- Automated checks run on every change; [`qa/`](qa/README.md) describes them and their limits.
- A [recount of the sound-change words with separate code](qa/independent_check_2026-12-24.md) is included. It is not an outside replication.
- The paper still needs a [review by a specialist in these languages](SPECIALIST_REVIEW.md) and a [replication by someone not involved in the study](REPLICATION.md). Both files say exactly what to do.

## How to cite

> Crowley, Dennis. 2026. Where do Idaté and Lakalei belong? A pre-registered lexical-phylogenetic test of two classifications of Timor's Austronesian languages. Working paper, Phaistos Labs. https://github.com/DenC-dev/liabut

[CITATION.cff](CITATION.cff) has the same reference in machine-readable form. If you use the data, please also cite the original sources listed in [PROVENANCE.md](PROVENANCE.md).

## Licences

The code is under the [MIT licence](LICENSE). Data keep the licences of their original sources, listed in [PROVENANCE.md](PROVENANCE.md).
