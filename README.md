# Liabut

**A study of how the languages of Timor and nearby islands are related.**

Dennis Crowley, Phaistos Labs.

## What is Liabut?

Liabut is a research project about the history of the languages spoken on Timor and nearby islands. It asks how these languages are related and, in particular, where two languages called **Idaté** and **Lakalei** fit.

Languages that share an older ancestor often keep words that came from the same original word. These are called *cognates*. For example, if two languages have similar words for the same thing, those words might come from a shared ancestor. By comparing many words and looking at how sounds changed over time, researchers can work out which languages are likely to be related.

This is a bit like building a family tree. The languages are the family members, and their shared older languages are their ancestors.

## What question does it investigate?

Researchers have proposed different ways of grouping Timor's Austronesian languages.

One classification places Idaté and Lakalei with languages such as Mambae, Kemak, and Tokodede in a group called **Central Timor**. Another places them in the wider **Timor-Babar** group instead.

Liabut tests these competing ideas. It also looks at a second question: whether **Welaun** is more closely related to Tetun or to the languages of Central Timor.

A useful published benchmark is Edwards (2018), which makes a more fine-grained distinction: it places Lakalei in an Eastern Timor subgroup within the broader Timor-Wetar-Babar group, while placing Idaté in the broader group but outside that narrower subgroup. It places Welaun with Kemak, Tokodede and Mambae in Central Timor. The paper attributes its Lakalei and Idaté comparison forms to Virginia Dawson (personal communication, 2014). Liabut treats these as external proposals to test, not as labels to assume. See the [Edwards (2018) benchmark audit](results/literature/edwards_2018_external_benchmark.md).

## How does the research work?

The project brings together word lists and information about sound changes from published linguistic research.

In simple terms, it:

1. **Collects words.** It gathers word lists from published sources and records where each word came from.
2. **Compares languages.** It looks for words that may come from the same older word.
3. **Checks for borrowing.** Similar words are not always evidence of shared ancestry. Languages can borrow words from their neighbours, so the project checks for that possibility.
4. **Builds family trees.** It uses statistical and computer-based methods to compare possible relationships between languages.
5. **Tests the results.** It changes assumptions, compares different methods, and checks whether the same patterns appear in different versions of the data.
6. **Shares the work.** It publishes the data, code, and results so that other researchers can inspect and repeat the analysis.

Computers help with the comparisons, calculations, and family trees. They do not decide the history of these languages on their own. The conclusions still depend on the quality of the source material and careful linguistic interpretation.

The project also includes a small computer model that tests whether similarities in the sounds of words can help predict which words experts have judged to share an origin. This is a separate test of the method. It does not determine the project's conclusions about language history.

## What has the research found?

The main result is that **the word evidence does not yet give a clear answer about where Idaté and Lakalei belong**.

The project began with two competing classifications and set rules for deciding between them before carrying out its main tests. Under those rules, the results for both major questions remain unresolved.

There is some evidence pointing in different directions:

- Some word comparisons place Lakalei and Idaté close to Central Timor languages.
- Other tests find that their shared words may be explained by borrowing or by contact with neighbouring languages.
- A later comparison of sound changes leans towards Timor-Babar rather than Proto-Central-Timor membership, but it rests on only a few words.
- That sound-change comparison was carried out after the original plan was set. It is useful additional evidence, but it does not replace the original result or settle the question.
- The evidence does not yet show exactly where Lakalei and Idaté would belong within Timor-Babar.

For Welaun, the results are more consistent with a relationship to Central Timor once words that could easily have been borrowed are taken into account. The project treats this finding cautiously too.

The project also recovers several smaller language groups that are supported by the comparisons. The full report explains which groups these are and how strong the evidence is.

**In short:** Liabut has brought together a large amount of language data and tested several explanations. It has narrowed down the questions, but it has not produced a final answer to every one of them. Reporting that uncertainty is part of the result.

## What data does it use?

The project combines word lists and sound-change information from several published sources. These include:

- **LexiRumah**, a collection of word lists from languages in the region.
- **The Austronesian Basic Vocabulary Database (ABVD)**, which includes word lists and expert judgments about words that share an origin.
- **Comparative tables published by Grimes and Edwards**, which provide information about how sounds developed in different languages.
- **Other published word lists and reference resources**, used for comparisons and checks.

The project has also converted some published information into computer-readable tables so it can be analyzed consistently. The data files include records of their sources and the changes made to them.

See [the data guide](derived/README.md), [the data dictionary](DATA_DICTIONARY.md), [the source and licence list](PROVENANCE.md), the [source expansion priorities](SOURCE_EXPANSION.md), and the [primary-source acquisition protocol](ACQUISITION_PROTOCOL.md) for details on current material and additional sources to acquire.

## How can I explore the project?

You do not need to run the code to read the research.

- **[Read the paper](paper/liabut.pdf)** for the full research question, methods, evidence, and conclusions.
- **[Read the supplementary report](paper/liabut_supplement.pdf)** for additional tests and analyses.
- **[Read the results report](results/REPORT.md)** for a detailed account of the findings.
- **[Read the technical overview](TECHNICAL_OVERVIEW.md)** for an explanation of how the computer-based analysis is organized.
- **[Read the worked example](TECHNICAL_WALKTHROUGH.md)** to follow one example from word forms through comparison and language trees.
- **[Read the cognate model report](qa/COGNATE_MODEL.md)** for the separate test of how well sound similarities predict expert judgments.
- **[Inspect the E58 sound-change audit](results/literature/e58_etyma_audit.csv)** to see the reflex evidence grouped by source atlas, lect, and etymon.
- **[Inspect the initial/medial *R reflex audit](results/literature/e58_r_reflex_audit.csv)** and its [reproducible extractor](src/46_addendum18_r_audit.py). This separates Lakalei and Idaté and records the position of every existing *R token.
- **[Inspect the source-table *R audit](results/literature/e58_r_source_audit.csv)** for the original forms and cognacy decisions behind the Lakalei and Idaté comparison.

## Can I repeat the analysis?

Yes. The code and data are organized so that other researchers can repeat the main analysis.

To rebuild the main results, install the required software and run:

```bash
bash reproduce.sh principal
```

To rerun the full set of analyses, run:

```bash
bash reproduce.sh full
```

The software requirements and comparison criteria are in [REPLICATION.md](REPLICATION.md); the full command sequence and steps requiring manual input are in [FULL_REPRODUCTION.md](FULL_REPRODUCTION.md). To rebuild the paper PDFs, run `bash paper/build.sh`.

The project also has automated checks that test whether the published results match the data and code. These checks help catch mistakes in the analysis, but they do not independently verify every transcription or linguistic judgment in the source material.

## Sources and licences

The project uses material from published linguistic databases and research. Each source has its own terms, and those terms are kept with the relevant data. The main sources include LexiRumah, ABVD, Glottolog, Concepticon, the Austronesian Comparative Dictionary, and published comparative work by Grimes and Edwards.

The code is released under the MIT licence. Data retain the licences of their original sources. Please cite the original sources when using them. The complete source list, versions, and licence information are in [PROVENANCE.md](PROVENANCE.md).
