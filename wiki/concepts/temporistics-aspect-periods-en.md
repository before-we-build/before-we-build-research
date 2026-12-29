---
title: Do the four temporal motifs recur at regular intervals? 1526–2025
type: concept
tags: [temporistics, tetrads, history, document-analysis]
created: 2026-12-29
updated: 2026-12-29
lang: en
translation_group: temporistics-aspect-periods
semantic_version: 1
reviewed_semantic_version: 1
document_status: active
page_role: research-appendix
claim_status: [research-hypothesis, evidence-informed]
claims:
  - id: aspect-periods-recurrence
    status: research-hypothesis
  - id: aspect-periods-pairs
    status: evidence-informed
  - id: aspect-periods-search
    status: evidence-informed
  - id: aspect-periods-transfer
    status: evidence-informed
  - id: aspect-periods-controls
    status: evidence-informed
caveat_ids: [exploratory-analysis, purposive-document-sample, dependent-observations, no-person-typing, no-generational-inference, no-causal-inference]
sources:
  - research/studies/aspect-periods-1526-2025/protocol.md
  - research/studies/aspect-periods-1526-2025/README.md
  - research/studies/aspect-periods-1526-2025/check.py
  - research/studies/aspect-periods-1526-2025/controls.py
  - research/studies/aspect-periods-1526-2025/periods.csv
  - research/studies/tetrad-periods-1526-2025/README.md
  - research/studies/tetrad-periods-1526-2025/check.py
  - research/studies/tetrad-decades-1526-2025/README.md
  - research/studies/tetrad-decades-1526-2025/ratings.csv
  - research/studies/tetrad-decades-1526-2025/check.py
  - raw/general/tetrad-decades-1526-2025/philosophy.csv
  - raw/general/tetrad-decades-1526-2025/religion.csv
  - raw/general/tetrad-decades-1526-2025/art.csv
  - raw/general/tetrad-decades-1526-2025/science.csv
  - raw/general/tetrad-decades-1526-2025/technology.csv
---

# Do the four temporal motifs recur at regular intervals? 1526–2025

English · [[temporistics-aspect-periods-ru|Русский]] · [[temporistics-aspect-periods-uk|Українська]]

<!-- section:question -->
## What might repeat?

<!-- claim:aspect-periods-recurrence -->
We asked how often each of the four aspects of Temporistics appeared among the two motifs selected for a summary. **None of the 20 combinations of field and aspect showed reliable evidence of a cycle.** The strongest candidate was a 77-year wave for Past in science.

<!-- section:shared-example -->
## How we counted the motifs

<!-- claim:aspect-periods-pairs -->
In the summary of Agricola’s 1530 dialogue (SC003), the speakers compare ancient accounts of minerals with miners’ experience. The model chose Past and Present. For the summary of a 1533 work on locating distant objects by triangulation (SC004), it chose Present and Eternity. Both summaries count towards Present. Only the first counts towards Past.

Two readings by the same language model picked the same pair for 589 of the [[temporistics-tetrad-decades-en|1,250 Russian summaries]]. We used only those 589. Each contributes exactly two motifs, so the four counts depend on one another.

<!-- section:periods -->
## Which periods fit best?

<!-- claim:aspect-periods-search -->
For each field and motif we tried waves lasting 40 to 160 years in one-year steps. The table shows the length in years that gave the smallest sum of squared errors on all available summaries.

| Field | Summaries | Past | Present | Future | Eternity |
| --- | ---: | ---: | ---: | ---: | ---: |
| Philosophy | 186 | 82 | 49 | 55 | 56 |
| Religion | 146 | 60 | 149 | 61 | 112 |
| Art | 118 | 89 | 42¹ | 87 | 127 |
| Science | 106 | 77 | 97 | 40 | 78 |
| Technology | 33 | 56¹ | — | 87 | 54¹ |

¹ These three estimates are descriptive only. Present was missing from just six art pairs. Only eight technology pairs included Past and two included Eternity. All 33 included Present, leaving no variation from which to estimate a period.

<!-- section:transfer -->
## Did the waves help in other centuries?

<!-- claim:aspect-periods-transfer -->
We left out each century in turn and fitted the wave again on the other four. The simpler model used the motif’s share in those four centuries as a constant. We compared both models on the summaries from the omitted century. Only four waves reduced the total squared error across all five tests.

| Field and motif | Reduction in error |
| --- | ---: |
| Science · Past | 9.91% |
| Religion · Future | 5.96% |
| Philosophy · Future | 2.89% |
| Religion · Eternity | 0.30% |

We then analysed each reading separately, using every pair it selected, including cases of disagreement. Both readings gave 55 years for Future in philosophy. For Future in religion the estimates were 62 and 46 years.

<!-- section:controls -->
## How strong is the case for 77 years?

<!-- claim:aspect-periods-controls -->
Past appeared in 37 of the 106 science pairs. The wave reduced error in every omitted century. Leaving out the earliest century gave 79 years. Each of the other four fits gave 77.

How often could we get as much improvement by rearranging the years? We shuffled decades within each century and repeated the search. In 29 of 1,999 shuffles the gain was at least as large. Shuffling 20-year blocks gave 18 such results in 1,999 trials.

We added one to each numerator and denominator. The larger of the two proportions was 0.015. After Holm’s correction for 20 comparisons, it rose to **0.30**, above the study threshold of 0.05.

<!-- section:limits -->
## What limits the conclusion?

The [[temporistics-tetrad-periods-en|earlier tetrad study]] on these same summaries suggested a 76–77-year wave in science. That result informed our choice of a wave without a linear trend. Independent confirmation would require new data. Selection, wording, gaps and errors common to both readings could affect the pattern. These results cannot establish a sequence of tetrads, explain historical change or assign types to people or generations.

<!-- section:researcher-route -->
## How to check the results

See the [report, protocol, period table and code](https://github.com/before-we-build/before-we-build-research/tree/main/research/studies/aspect-periods-1526-2025). With Python 3.11 or later and NumPy, run `python -B research/studies/aspect-periods-1526-2025/check.py` from the repository root.

In the next study we asked [[temporistics-aspect-lags-en|whether a rise in Past in science preceded a rise in Future in philosophy or religion]].
