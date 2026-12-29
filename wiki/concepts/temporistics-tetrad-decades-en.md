---
title: Tetrad cycles and time lags across five fields by decade, 1526–2025
type: concept
tags: [temporistics, tetrads, history, document-analysis]
created: 2026-12-29
updated: 2026-12-29
lang: en
translation_group: temporistics-tetrad-decades
semantic_version: 1
reviewed_semantic_version: 1
document_status: active
page_role: research-appendix
claim_status: [research-hypothesis, evidence-informed]
claims:
  - id: tetrad-decades-order-and-lag
    status: research-hypothesis
  - id: tetrad-decades-coverage
    status: evidence-informed
  - id: tetrad-decades-steps
    status: evidence-informed
  - id: tetrad-decades-science-philosophy
    status: evidence-informed
  - id: tetrad-decades-search
    status: evidence-informed
caveat_ids: [exploratory-analysis, purposive-document-sample, dependent-observations, no-person-typing, no-generational-inference, no-causal-inference]
sources:
  - research/studies/tetrad-decades-1526-2025/README.md
  - research/studies/tetrad-decades-1526-2025/protocol.md
  - research/studies/tetrad-decades-1526-2025/ratings.csv
  - research/studies/tetrad-decades-1526-2025/check.py
  - raw/general/tetrad-decades-1526-2025/philosophy.csv
  - raw/general/tetrad-decades-1526-2025/religion.csv
  - raw/general/tetrad-decades-1526-2025/art.csv
  - raw/general/tetrad-decades-1526-2025/science.csv
  - raw/general/tetrad-decades-1526-2025/technology.csv
---

# Tetrad cycles and time lags across five fields by decade, 1526–2025

English · [[temporistics-tetrad-decades-ru|Русский]] · [[temporistics-tetrad-decades-uk|Українська]]

<!-- section:question -->
## Do changes in science recur in philosophy 70–90 years later?

<!-- claim:tetrad-decades-order-and-lag -->
**We found no consistent lag or common order of tetrads in these summaries.** The [[temporistics-tetrad-lags-en|earlier comparison by quarter century]] suggested that changes in philosophy might echo changes in science 70–90 years later. We specified this interval before coding the larger sample. The similarities were weak, positive at delays of 70 and 90 years and negative at 80 years.

<!-- section:method -->
## Which examples could we compare?

We took five examples per field in each of 50 decades from 1526–1535 to 2016–2025. We chose works and events in philosophy, religion, science and technology by hand. For art we used accession numbers in the Cleveland Museum of Art catalogue.

We used two prominent themes in each summary as a rough proxy for a tetrad. The Past pairs with the Present (1), Eternity (2) or the Future (6). The remaining pairs are Present and Eternity (3), Future and Eternity (4), and Present and Future (5).

<!-- claim:tetrad-decades-coverage -->
The same language model read the Russian summaries twice, in different orders, without titles, dates or sources. Both runs assigned the same definite number to **589 of 1,250 summaries**. We calculated the share of each number among these agreements whenever a field had at least two in a decade. That left **177 of 250** combinations of field and decade, forming 139 pairs of consecutive decades. We never crossed a gap.

<!-- section:example -->
## How much does a step count?

In art, one of five summaries in 1526–1535 received number 2. In 1536–1545, three of the four summaries with agreed numbers received 1. The step **2 → 1** thus carried a weight of **1/5 × 3/4 = 0.15**. Number 1 was the most frequent in both decades. Looking only at the leading number would hide that step.

<!-- section:order -->
## Did the proposed order hold?

<!-- claim:tetrad-decades-steps -->
Along **1 → 2 → 3 → 4 → 5 → 6 → 1**, forward steps totalled 12.60 by weight and reverse steps 10.02. We shuffled decades within each field, keeping gaps in place. In 76 of 1,999 shuffles the forward advantage was at least as large.

The advantage was fragile. Science contributed +2.097 of the total +2.580. Allowing decades with just one agreed number reversed the sign. In a separate check we counted a number as the leader if it appeared at least twice and more often than any other number in that decade. Of 66 adjacent pairs, 48 repeated the leader. Of the 18 changes, one went a single step forward and one a single step back.

The [[temporistics-tetrad-history-en|86-year calendar]] with a +23-year shift matched 88 of 589 numbers by date. Always choosing 3 matched 208 of 589.

<!-- section:lags -->
## How similar were the changes?

<!-- claim:tetrad-decades-science-philosophy -->
We compared changes in all six shares from one decade to the next. Positive cosine similarity indicates a tendency for changes to point the same way. Negative values indicate a tendency in opposite directions.

| Delay from science to philosophy | No delay | +70 years | +80 years | +90 years |
|---|---:|---:|---:|---:|
| Paired changes | 24 | 17 | 16 | 16 |
| Similarity | +0.011 | +0.195 | −0.222 | +0.104 |

The three delayed comparisons averaged **+0.026**. We rotated the two series of changes independently, moving gaps with them. In 706 of 2,401 alignments the mean was at least that high.

<!-- claim:tetrad-decades-search -->
We also checked each pair of fields in both directions, giving 20 directions in all. We varied the delay from 10 to 100 years in ten-year steps. We could calculate 120 of 200 similarities. In technology, only 33 of 250 summaries had agreed numbers, leaving one pair of consecutive decades. All 80 comparisons involving technology fell short of the ten paired changes required.

**Art followed by philosophy 80 years later** gave the highest similarity, +0.398 over 25 paired changes. In 483 of 1,999 trials with rotated series, the best result across the search was at least as high.

<!-- section:limits -->
## What can these comparisons tell us?

The controls give reference points for an exploratory study. Selection, wording and missing numbers can shape the results. The model could recognise a subject. The two runs are not independent judgements. Comparisons reuse examples. The results cannot establish influence between fields or assign types to people, generations or eras.

<!-- section:researcher-route -->
## How to check the counts

See the [report, protocol, ratings and code](https://github.com/before-we-build/before-we-build-research/tree/main/research/studies/tetrad-decades-1526-2025). From the repository root, run `python -B research/studies/tetrad-decades-1526-2025/check.py`. The example uses cards `AR001–AR010`.

[[temporistics-tetrad-periods-en|Does each field have its own tetrad cycle?]]
