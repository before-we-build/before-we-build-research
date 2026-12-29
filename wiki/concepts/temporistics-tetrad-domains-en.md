---
title: Testing the order of tetrads across five fields, 1526–2025
type: concept
tags: [temporistics, tetrads, history, document-analysis]
created: 2026-12-29
updated: 2026-12-29
lang: en
translation_group: temporistics-tetrad-domains
semantic_version: 1
reviewed_semantic_version: 1
document_status: active
page_role: research-appendix
claim_status: [source-attribution, research-hypothesis, evidence-informed]
claims:
  - id: tetrad-domains-era-source
    status: source-attribution
  - id: tetrad-domains-proposed-order
    status: research-hypothesis
  - id: tetrad-domains-comparison
    status: evidence-informed
caveat_ids: [purposive-document-sample, dependent-observations, no-person-typing, no-generational-inference, no-causal-inference]
sources:
  - raw/temporistics/2026-12-29-tetrad-eras.md
  - raw/general/tetrad-domains-1526-2025/philosophy.csv
  - raw/general/tetrad-domains-1526-2025/religion.csv
  - raw/general/tetrad-domains-1526-2025/art.csv
  - raw/general/tetrad-domains-1526-2025/science.csv
  - raw/general/tetrad-domains-1526-2025/technology.csv
  - research/studies/tetrad-domains-1526-2025/protocol.md
  - research/studies/tetrad-domains-1526-2025/ratings.csv
  - research/studies/tetrad-domains-1526-2025/check.py
  - research/studies/tetrad-domains-1526-2025/README.md
---

# Testing the order of tetrads across five fields, 1526–2025

English · [[temporistics-tetrad-domains-ru|Русский]] · [[temporistics-tetrad-domains-uk|Українська]]

<!-- section:question -->
## Do tetrads follow the same sequence across fields?

<!-- claim:tetrad-domains-proposed-order -->
**We found no common cycle in this sample.** Of 25 changes in number, seven followed one step around **1 → 2 → 3 → 4 → 5 → 6 → 1**. Six went one step in reverse and 12 skipped one or more numbers. No field showed a full uninterrupted turn.

<!-- claim:tetrad-domains-era-source -->
[[temporistics-overview-en|Temporistics]] groups six tetrads into three overlapping eras. The [school’s description](https://temporistics.space/types) gives no dates or durations. Our hypotheses about the sequence of themes and cycle length came from our [[temporistics-tetrad-history-en|earlier study of political documents]].

<!-- section:method -->
## What does the number on a card mean?

We handpicked one work or event per quarter century in each field, focusing on Europe and related North American traditions. The religion sample covers Western Christianity, and the art sample covers the visual arts.

In two separate sessions, the same language model received 100 Russian summaries in different orders. We withheld titles, dates, links, hypotheses and tetrad numbers. Details could still give away the subject. Both sessions used the same instructions, limiting the independence of the judgments.

In Temporistics, the aspects in the first and fourth positions determine the tetrad number. We used the two clearest themes in a summary as a rough proxy. The Past pairs with the Present (1), Eternity (2) and the Future (6). The other pairs are Present and Eternity (3), Future and Eternity (4), and Present and Future (5).

<!-- section:example -->
## Where does the sequence break?

Four consecutive philosophy cards (`PH04–PH07`) yielded **2 → 3 → 4 → 3**. Bacon discussed the sources of error (1620). Descartes argued for his own existence (1641). Hobbes proposed submitting to a common authority to secure peace (1651). The next step would be 5. The card on Spinoza’s account of joy and sadness (1677) returned to 3.

Two adjacent science cards shared neither theme. Halley used earlier observations to predict a comet’s return (`SC08`, 1705, number 6). Linnaeus proposed distinguishing groups of plants by the number and arrangement of stamens (`SC09`, 1735, number 3).

<!-- section:results -->
## How did the numbers change in each field?

<!-- claim:tetrad-domains-comparison -->
Both sessions assigned the same definite pair to 67 cards. Each character in a row represents a quarter century, starting with 1526–1550. Spaces separate groups of five. A `?` marks a gap due to uncertainty or disagreement.

| Field | Numbers in order | Coded cards | Adjacent pairs | Forward | Reverse |
|---|---|---:|---:|---:|---:|
| [Philosophy](https://github.com/before-we-build/before-we-build-research/blob/main/raw/general/tetrad-domains-1526-2025/philosophy.csv) | `??323 43333 43243 323?3` | 17 | 15 | 4 | 6 |
| [Religion](https://github.com/before-we-build/before-we-build-research/blob/main/raw/general/tetrad-domains-1526-2025/religion.csv) | `25?22 ?3455 55133 ?3??3` | 15 | 10 | 2 | 0 |
| [Art](https://github.com/before-we-build/before-we-build-research/blob/main/raw/general/tetrad-domains-1526-2025/art.csv) | `333?? ?53?? ????? ?1?1?` | 7 | 3 | 0 | 0 |
| [Science](https://github.com/before-we-build/before-we-build-research/blob/main/raw/general/tetrad-domains-1526-2025/science.csv) | `33333 ??633 33523 3?1??` | 15 | 12 | 1 | 0 |
| [Technology](https://github.com/before-we-build/before-we-build-research/blob/main/raw/general/tetrad-domains-1526-2025/technology.csv) | `1315? 555?5 ??5?? 553?5` | 13 | 7 | 0 | 0 |

We compared only adjacent cards within each field and never bridged a gap. Of 95 possible comparisons, 47 remained. The number repeated 22 times and changed 25 times. In art, 13 of 20 cards lacked a number, leaving just three adjacent pairs to compare.

There are 32 ways to visit all six numbers once and return to the start while retaining one aspect at each step, counting directions separately. Eight orders, including the proposed one, matched seven steps each. One matched more.

<!-- section:calendar -->
## Did patterns from political documents recur?

- Eight changes retained the Present. Four followed the arrows **1 → 5 → 3 → 1** and four went in reverse. There was no uninterrupted turn.
- An 86-year period with a shift of +23 years predicted the number from the date on 13 of 67 cards. Always choosing 3 gave 33 matches.
- Across fields in the same quarter century, numbers matched in 23 of 86 pairwise comparisons. Shuffling known numbers within each field while keeping gaps in place gives an expected 24.34 matches. A card can contribute to several comparisons.

<!-- section:limits -->
## What might have shaped the results?

A summary of a scientific work can easily pair an observation with a general law, suggesting 3 under our rules. Descriptions of technology often pair the way a device works with its intended use, suggesting 5. Selection and wording may have shaped the frequencies. These summaries cannot establish the causes of historical change or support assigning types to people, generations, eras or entire fields.

Which words on the card suggest the second theme? Would the pair hold if another reader independently summarized the same source?

<!-- section:researcher-route -->
## How to check the counts

The [report](https://github.com/before-we-build/before-we-build-research/tree/main/research/studies/tetrad-domains-1526-2025) includes the protocol, ratings and code. From the repository root, run `python -B research/studies/tetrad-domains-1526-2025/check.py`. Under `strict`, see `series` for the sequences and `synchrony` for comparisons across fields.

We also checked [[temporistics-tetrad-lags-en|whether a change in one field recurred later in another]].
