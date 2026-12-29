---
title: Does each field have its own tetrad cycle? 1526–2025
type: concept
tags: [temporistics, tetrads, history, document-analysis]
created: 2026-12-29
updated: 2026-12-29
lang: en
translation_group: temporistics-tetrad-periods
semantic_version: 1
reviewed_semantic_version: 1
document_status: active
page_role: research-appendix
claim_status: [research-hypothesis, evidence-informed, source-attribution]
claims:
  - id: tetrad-periods-field-hypothesis
    status: research-hypothesis
  - id: tetrad-periods-era-description
    status: source-attribution
  - id: tetrad-periods-search
    status: evidence-informed
  - id: tetrad-periods-transfer
    status: evidence-informed
  - id: tetrad-periods-order
    status: evidence-informed
  - id: tetrad-periods-calendars
    status: evidence-informed
caveat_ids: [exploratory-analysis, purposive-document-sample, dependent-observations, no-person-typing, no-generational-inference, no-causal-inference]
sources:
  - raw/temporistics/2026-12-29-tetrad-eras.md
  - research/studies/tetrad-periods-1526-2025/protocol.md
  - research/studies/tetrad-periods-1526-2025/README.md
  - research/studies/tetrad-periods-1526-2025/check.py
  - research/studies/tetrad-periods-1526-2025/calendar_order.py
  - research/studies/tetrad-decades-1526-2025/README.md
  - research/studies/tetrad-decades-1526-2025/ratings.csv
  - research/studies/tetrad-decades-1526-2025/check.py
  - raw/general/tetrad-decades-1526-2025/philosophy.csv
  - raw/general/tetrad-decades-1526-2025/religion.csv
  - raw/general/tetrad-decades-1526-2025/art.csv
  - raw/general/tetrad-decades-1526-2025/science.csv
  - raw/general/tetrad-decades-1526-2025/technology.csv
---

# Does each field have its own tetrad cycle? 1526–2025

English · [[temporistics-tetrad-periods-ru|Русский]] · [[temporistics-tetrad-periods-uk|Українська]]

<!-- section:question -->
## What might repeat?

<!-- claim:tetrad-periods-field-hypothesis -->
**We found no reliable cycle of tetrad changes in any of the five samples.** In science, a wave of about 76 years merits another test. Its predictive value depended on how we modelled the long-term trend.

<!-- claim:tetrad-periods-era-description -->
The Temporistics description of eras gives no cycle length. We tested two project hypotheses separately. Do the proportions of six tetrad numbers recur? Do the numbers take the lead in a particular order?

<!-- section:periods -->
## Which periods fit best?

<!-- claim:tetrad-periods-search -->
We reused the [[temporistics-tetrad-decades-en|1,250 Russian summaries from the decade study]]. Each number represents a pair of themes, such as Present and Past (1) or Present and Eternity (3). Two readings by the same language model agreed on a number for 589 summaries. We used each of those summaries once, with its recorded year.

For each field we added a wave to a linear trend and tried every whole-year period from 40 to 160 years. We measured how much the wave reduced the sum of squared errors across all six numbers. We repeated the entire search after each of 1,999 shuffles of decades within centuries.

| Field | Agreements out of 250 | Best fit in years | Error reduction | Shuffles matching or exceeding it |
| --- | ---: | ---: | ---: | ---: |
| Philosophy | 186 | 49 | 2.75% | 934 |
| Religion | 146 | 61 | 4.79% | 183 |
| Art | 118 | 88 | 4.15% | 1,397 |
| Science | 106 | 77 | 5.91% | 447 |
| Technology | 33 | 56 | 14.21% | 1,844 |

The period covers a full wave. It does not specify how long one number leads. Technology had the largest drop in error, yet 1,844 shuffles matched or exceeded it.

<!-- section:transfer -->
## Did the periods help in other centuries?

<!-- claim:tetrad-periods-transfer -->
We left out each century in turn and fitted the models on the other four. The planned model combined a linear trend with a separate period for each field. **In all five fields, simply using the proportions from the four training centuries gave lower average error on the omitted data.**

We assessed technology separately because only 33 summaries qualified. Across the other four fields, mean error was **0.6062** for constant proportions, 0.6466 for a linear trend alone, 0.6635 for a trend with a shared period and 0.6515 for a trend with separate periods. Lower is better.

In science all five fits selected 75–77 years. Numbers 1 and 3 accounted for 88.2% of the drop in error on the full science sample. After seeing the results we tried a wave without a linear trend. Only science improved on constant proportions, with average error of 0.7224 versus 0.7598. The wave did better in four centuries and slightly worse in 1926–2025.

<!-- section:order -->
## Did the leaders complete a cycle?

<!-- claim:tetrad-periods-order -->
A decade’s leader had to appear at least twice and more often than any other number. Ties and missing leaders broke the sequence. No field had an uninterrupted run of six changes, so we could not observe a full **1 → 2 → 3 → 4 → 5 → 6 → 1**.

In religion the leaders in 1706–1765 were 5, 5, 5, 3, 1 and 5. Counting changes alone gives **5 → 3 → 1 → 5**. One return cannot establish regularity.

<!-- claim:tetrad-periods-calendars -->
We fitted calendars for both orders in both directions using 1526–1775, keeping only numbers 1, 5 and 3 for the shorter order. We then applied them unchanged to 1776–2025. All 20 calendars scored fewer hits than always choosing the most frequent eligible number from the first half.

<!-- section:limits -->
## What limits the conclusion?

The century tests can use later data to estimate earlier patterns. Selection, wording, gaps and shared errors across both readings can shape these results. Decade totals can hide brief changes in the lead. The comparisons cannot establish causation or assign types to people, generations or eras.

<!-- section:researcher-route -->
## How to check the results

See the [report, protocol and code](https://github.com/before-we-build/before-we-build-research/tree/main/research/studies/tetrad-periods-1526-2025). With Python 3.11 or later and NumPy, run `python -B research/studies/tetrad-periods-1526-2025/check.py` from the repository root.

Next, we [[temporistics-aspect-periods-en|checked each of the four motifs separately]].
