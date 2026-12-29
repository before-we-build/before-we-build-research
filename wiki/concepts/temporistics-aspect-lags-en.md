---
title: Do changes in temporal motifs appear earlier in one field than another? 1526–2025
type: concept
tags: [temporistics, tetrads, history, document-analysis]
created: 2026-12-29
updated: 2026-12-29
lang: en
translation_group: temporistics-aspect-lags
semantic_version: 1
reviewed_semantic_version: 1
document_status: active
page_role: research-appendix
claim_status: [research-hypothesis, evidence-informed]
claims:
  - id: aspect-lags-sequence
    status: research-hypothesis
  - id: aspect-lags-coverage
    status: evidence-informed
  - id: aspect-lags-comparisons
    status: evidence-informed
  - id: aspect-lags-controls
    status: evidence-informed
  - id: aspect-lags-transfer
    status: evidence-informed
caveat_ids: [exploratory-analysis, purposive-document-sample, dependent-observations, no-person-typing, no-generational-inference, no-causal-inference]
sources:
  - research/studies/aspect-lags-1526-2025/protocol.md
  - research/studies/aspect-lags-1526-2025/README.md
  - research/studies/aspect-lags-1526-2025/check.py
  - research/studies/aspect-lags-1526-2025/controls.py
  - research/studies/aspect-lags-1526-2025/lags.csv
  - research/studies/aspect-periods-1526-2025/README.md
  - research/studies/aspect-periods-1526-2025/check.py
  - research/studies/tetrad-decades-1526-2025/README.md
  - research/studies/tetrad-decades-1526-2025/ratings.csv
  - research/studies/tetrad-decades-1526-2025/check.py
---

# Do changes in temporal motifs appear earlier in one field than another? 1526–2025

English · [[temporistics-aspect-lags-ru|Русский]] · [[temporistics-aspect-lags-uk|Українська]]

<!-- section:question -->
## What might come first?

<!-- claim:aspect-lags-sequence -->
When Past became more common in summaries of scientific work, did Future become more common later in philosophy or religion? We considered every pair of different motifs across philosophy, religion, art, science and technology. **We found no reliable sequence over the five centuries.**

<!-- section:shared-example -->
## What counted as a rise?

<!-- claim:aspect-lags-coverage -->
A language model read [[temporistics-tetrad-decades-en|1,250 Russian summaries]] twice. We kept the 589 for which it chose the same two motifs both times. For each of the four aspects of Temporistics we counted the share of summaries that included it. We needed at least two summaries per field and decade.

For example, the share with Past in science rose from 1616–1625 to 1626–1635. Eighty years later, the share with Future in religion rose from 1696–1705 to 1706–1715. How often did the second rise occur when the first share held steady or fell?

We compared adjacent decades and skipped gaps. Technology had just one usable pair of adjacent decades. We tried both directions at intervals of 10 to 100 years in ten-year steps. Of 2,400 comparisons, 1,227 had enough data. Each needed at least ten matched observations, with at least three rises and three cases of no rise on each side.

<!-- section:comparisons -->
## Which sequences stood out?

<!-- claim:aspect-lags-comparisons -->
The [[temporistics-aspect-periods-en|earlier study of periods]] suggested the first two pairs. For each we picked the interval with the strongest association, taking the number of observations into account. The last row gives the strongest result across all fields. Both fractions show how often the second motif rose.

| First motif | Second motif | Years later | First rose | First held steady or fell |
| --- | --- | ---: | ---: | ---: |
| Past in science | Future in philosophy | 30 | 2/4 | 2/15 |
| Past in science | Future in religion | 80 | 3/3 | 3/11 |
| Present in philosophy | Eternity in science | 100 | 5/7 | 0/10 |

The 80-year pattern also appeared in reverse. Past in science rose after 4 of 6 rises in Future in religion and in 1 of 9 other cases. Reversing the order changes which decades we can compare.

<!-- section:controls -->
## What if we rearrange the years?

<!-- claim:aspect-lags-controls -->
We shifted each field’s sequence of changes independently, moving the end back to the start. In a second check we shuffled 20-year blocks within each century in the same way for all fields. We repeated the search 1,999 times for each check.

How often did the strongest result match or exceed the original? We added one to the count and to the number of trials. For the full search the proportions were **78.75%** and **75.60%**. For the two pairs from the earlier study taken together, they were **37.05%** and **32.65%**. All exceeded the study threshold of 5%. Results this strong were common even after we rearranged the years.

<!-- section:transfer -->
## Did the early pattern hold up?

<!-- claim:aspect-lags-transfer -->
Of 468 eligible comparisons in 1526–1775, the strongest linked Past in art to Future in philosophy 20 years later. Future rose after all four rises in Past and in none of the other ten cases. Keeping the same interval for 1776–2025 gave **0 of 4 and 2 of 6**. Only two rises in Future remained, too few for a firm conclusion.

<!-- section:limits -->
## What can we conclude?

Both studies used the same summaries. Selection, wording, gaps and errors common to both readings may affect the results. Each summary contributes two motifs, so their frequencies depend on one another. The order of changes in these summaries cannot establish influence, prove a cycle or identify the type of a person or generation.

<!-- section:researcher-route -->
## How to check the results

See the [report, protocol, lag table and code](https://github.com/before-we-build/before-we-build-research/tree/main/research/studies/aspect-lags-1526-2025). With Python 3.11 or later and NumPy, run `python -B research/studies/aspect-lags-1526-2025/check.py` from the repository root.

We returned to [[temporistics-science-religion-en|Past in science and Future in religion]] with 300 new summaries and separate ratings for each motif.
