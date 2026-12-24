# Where do Idaté and Lakalei belong?

**A pre-registered lexical-phylogenetic test of two classifications of Timor's Austronesian languages**

Dennis Crowley, Phaistos Labs. Working paper, December 2026.

### **[Read the paper (PDF)](paper/liabut.pdf)** · [Supplement (PDF)](paper/liabut_supplement.pdf) · [Text on GitHub](paper/liabut.md) · [How to cite](#how-to-cite)

Liabut is computational linguistics research on Idaté and Lakalei, two Austronesian languages of central Timor-Leste. This repository holds the paper together with the data, code, protocol and results behind it.

## The question

Scholars disagree about where the two languages belong. Hull groups them with their neighbors Mambae, Kemak and Tokodede, in what is called Central Timor. Grimes and Edwards place them in Timor-Babar, with Tetun and the languages further east. The paper tests both proposals in two ways: with family trees built from basic vocabulary, and with a word-by-word comparison of sound changes.

**The answer so far:** the vocabulary does not settle it. The sound changes lean only weakly towards Timor-Babar: \*p points that way, \*b points to Central Timor, and once the words are weighed Lakalei is undecided. The question is still open.

## Abstract

Hull places Idaté and Lakalei with Mambae, Kemak and Tokodede; Grimes and Edwards (2026) place them in Timor-Babar, apart from Central Timor, on the evidence of \*p lenition. This study tests LexiRumah vocabulary using a protocol written before analysis, declared replications, and a second-round decision rule. The pre-registered lexical decision for C1 remains unresolved: lexical trees place Lakalei-Idate beside Central Timor, but support is sensitive to coding and taxon choice, Idaté alone splits support with neighboring Habu, and corrected topology tests do not reject either placement. A later, explicitly post-hoc comparative-phonological audit finds that Lakalei-Idate lacks \*ŋ > g/k, the main innovation that defines Central Timor for Grimes and Edwards, while its \*p and \*ŋ reflexes are compatible with the Timor-Babar pattern. This evidence leans only weakly towards Timor-Babar over Proto-Central-Timor membership: weighed by how regular each sound is within the two groups, the words do not decide for Lakalei, and for Idaté they lean to Timor-Babar only if \*ŋ is counted, which Edwards (2021) no longer accepts as evidence for that group. All the informative \*b words side with Central Timor. A correction identifies false-positive Indonesian-loan flags on Idaté forms for 'white' and 'hot'; the exclusions remain, so principal lexical estimates are unchanged. Lakalei-Idate's exact position within Timor-Babar remains unresolved and requires specialist review and independent replication.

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
| The same words, weighed by how regular each sound is in the two groups | Lakalei undecided. Idaté leans to Timor-Babar only if \*ŋ is counted, which Edwards (2021) no longer accepts as evidence for that group | Exploratory |
| Loans from Papuan languages or Tetun | No evidence that Papuan loans create the link to Central Timor, or that Tetun loans hide it | Exploratory |

### Newer results, not yet in the paper

These were added on 24 December 2026, under rules written before each test was run. None of them changes the findings above.

| Question | Result | Where |
|---|---|---|
| Do Idaté and Lakalei have different outside ties when tested separately? | Not established: a difference appears in one of four runs | [E60](results/literature/e60_e61_separate.json) |
| Are they each other's closest relatives? | They are the closest match in every run on the full word lists, but the pair misses the 95% rule in one of four | [E61](results/literature/e60_e61_separate.json) |
| Do new Idaté words from Ferreira's (2005) dictionary change the picture? | No: two new \*p words lean towards Timor-Babar, and the rule needed three | [E63](results/literature/e63_summary.json) |
| Does any sound change or point of grammar settle where they belong? | No: none of 15 candidates passes the rules, on either side. Five sources could not be reached | [E70](results/LITERATURE.md#seventeenth-round-what-would-settle-it-addendum-26) |
| Are the \*b words, which side with Central Timor, loans from a lost Austronesian language? | No for Idaté (20 of 20 words follow one pattern), and none of 13 Lakalei words breaks it once two later sources are added. The \*p words are too few to tell | [E71](results/LITERATURE.md#eighteenth-round-are-the-b-words-or-the-p-words-loans-addendum-28) |

## Where the evidence for each part of the paper is

| Part of the paper | Files |
|---|---|
| Data | [`data/`](data), [`derived/`](derived/README.md), [data dictionary](DATA_DICTIONARY.md), [sources and permissions](PROVENANCE.md) |
| Design and declared rules | [Protocol and its dated addenda](PROTOCOL.md) |
| Every estimate in the main text, with its source file | [`results/principal_estimates.csv`](results/principal_estimates.csv) |
| Pre-registered tests | [Decision](results/decision.json), [results report](results/REPORT.md) |
| Primary analysis, root and robustness | [Record of every later analysis](results/LITERATURE.md), [`results/literature/`](results/literature) |
| Shared retentions and innovations | [The 47 decisive comparisons](derived/audit/decisive_comparisons.csv), [every exclusion](derived/audit/exclusions.csv) |
| Welaun, the paper's secondary question | [Section in the paper's text](paper/liabut.md#welaun-c2) |
| Sound changes | [Reflexes of \*p](derived/audit/p_reflexes.csv), [`derived/reflex_atlas/`](derived/reflex_atlas), [`derived/sound_change_matrix/`](derived/sound_change_matrix) |
| Post-hoc sound-change audit | [Word-level counts](results/literature/e58_etymon_counts.csv), [reflexes by word](results/literature/e58_etyma_audit.csv) |
| Weighing the words, and the loan tests | [Weights](results/literature/e67_regularity.json), [Papuan sets](results/literature/e68_direction.json), [Tetun screen](results/literature/e69_tetun.json) |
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
- An [internal check with separate code](qa/independent_check_2026-12-24.md) rebuilt the word lists and cognate sets exactly and recounted the sound-change words. It did not rerun the trees, and it is not an outside replication.
- The paper still needs a [review by a specialist in these languages](SPECIALIST_REVIEW.md) and a [replication by someone not involved in the study](REPLICATION.md). Both files say exactly what to do.

## How to cite

> Crowley, Dennis. 2026. Where do Idaté and Lakalei belong? A pre-registered lexical-phylogenetic test of two classifications of Timor's Austronesian languages. Working paper, Phaistos Labs. https://github.com/DenC-dev/liabut

[CITATION.cff](CITATION.cff) has the same reference in machine-readable form. If you use the data, please also cite the original sources listed in [PROVENANCE.md](PROVENANCE.md).

## Licences

The code is under the [MIT licence](LICENSE). Data keep the licences of their original sources, listed in [PROVENANCE.md](PROVENANCE.md).
