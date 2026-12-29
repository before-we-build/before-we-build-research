---
title: Which motif becomes more common first, Past in science or Future in religion? 1526–2025
type: concept
tags: [temporistics, history, science, religion, document-analysis]
created: 2026-12-29
updated: 2026-12-29
lang: en
translation_group: temporistics-science-religion
semantic_version: 1
reviewed_semantic_version: 1
document_status: active
page_role: research-appendix
claim_status: [research-hypothesis, evidence-informed]
claims:
  - id: science-religion-order
    status: research-hypothesis
  - id: science-religion-readings
    status: evidence-informed
  - id: science-religion-comparisons
    status: evidence-informed
  - id: science-religion-stability
    status: evidence-informed
caveat_ids: [purposive-document-sample, christian-only-new-sample, shared-model-errors, dependent-observations, sparse-rises, no-person-typing, no-generational-inference, no-causal-inference]
sources:
  - research/studies/aspect-lags-1526-2025/README.md
  - raw/general/science-religion-1526-2025/README.md
  - raw/general/science-religion-1526-2025/science.csv
  - raw/general/science-religion-1526-2025/religion.csv
  - raw/general/tetrad-decades-1526-2025/science.csv
  - raw/general/tetrad-decades-1526-2025/religion.csv
  - research/studies/science-religion-1526-2025/protocol.md
  - research/studies/science-religion-1526-2025/README.md
  - research/studies/science-religion-1526-2025/blind.py
  - research/studies/science-religion-1526-2025/ratings.csv
  - research/studies/science-religion-1526-2025/decades.csv
  - research/studies/science-religion-1526-2025/lags.csv
  - research/studies/science-religion-1526-2025/check.py
  - research/studies/science-religion-1526-2025/controls.py
---

# Which motif becomes more common first, Past in science or Future in religion? 1526–2025

English · [[temporistics-science-religion-ru|Русский]] · [[temporistics-science-religion-uk|Українська]]

<!-- section:question -->
## What happened in the new sample?

<!-- claim:science-religion-order -->
Of the 300 new summaries, 150 covered science and 150 religion. The share of science summaries featuring Past rose five times. **All five times, Future became more common in religion the following decade.** With all 800 summaries, the correlations for the two directions were equal. We could not establish a consistent order.

The [[temporistics-aspect-lags-en|earlier search]] suggested this pair at an interval of 80 years. For the new study we chose **one decade** in advance and checked both directions on the same dates.

<!-- section:shared-example -->
## How did we recognise each motif?

<!-- claim:science-religion-readings -->
We counted reconstruction, restoration or continuity as Past. We counted concrete plans, goals or forecasts as Future.

For example, a geologist used processes observable today to explain earlier changes to Earth’s surface (NS092, 1830). Both readings marked Past. A summary about missionaries described their plan to preach in remote settlements (NR095, 1841). Both readings marked Future. These events fall in consecutive decades, 1826–1835 and 1836–1845.

One language model read the Russian summaries in four separate sessions, twice per motif. We shuffled the texts for each session. It saw no date labels, field names or other ratings. A summary could contain both motifs or neither. A split vote counted as half. The model could repeat a mistake across sessions. No independent human raters took part.

<!-- section:comparisons -->
## How often did the other motif become more common the next decade?

<!-- claim:science-religion-comparisons -->
For each field we compared the share of summaries featuring its motif with the previous decade’s share. Fifty decades gave 49 changes and 48 pairs of consecutive changes. Each fraction counts how often the second share rose.

| Summaries | Order | First share rose | First share held steady or fell | Correlation of rises (φ) |
| --- | --- | ---: | ---: | ---: |
| 300 new | Science → religion | 5/5 | 14/43 | +0.421 |
| 300 new | Religion → science | 1/18 | 4/30 | −0.123 |
| 500 earlier, rated again | Science → religion | 5/11 | 20/37 | −0.072 |
| 500 earlier, rated again | Religion → science | 6/25 | 5/23 | +0.027 |
| All 800 | Science → religion | 7/14 | 16/34 | +0.027 |
| All 800 | Religion → science | 7/23 | 7/25 | +0.027 |

We subtracted the second correlation in each pair of rows from the first before rounding. The difference D was **+0.545** for the new summaries, **−0.099** for the earlier ones and **exactly zero** when we recalculated the shares using all 800. When we took the size of changes into account, the difference for all 800 was +0.219.

The earlier summaries helped generate the hypothesis, so the combined sample reuses that evidence. In a follow-up check, just one of the five rises in Past in the new science summaries also appeared in the earlier sample, in 1566–1575.

<!-- section:controls -->
## Why are five cases too few?

<!-- claim:science-religion-stability -->
In the new sample both readings marked Past in just 6 of 150 science summaries. Its share rose twice in 1526–1775 and three times in 1776–2025. Our protocol required at least three rises in each half.

D stayed positive in both readings and when we left out each century in turn. Resampling blocks of five adjacent comparisons gave a 95% bootstrap interval of +0.150 to +0.845 for D. None of the 48 circular shifts of the religion series produced as large a difference in either direction. These checks describe the same short series.

<!-- section:limits -->
## What could affect the result?

All 150 new religion summaries concern Christianity. The choice of events and the wording of summaries can change which motifs appear. Their timing cannot show that one field influenced the other or identify the type of a person or generation.

<!-- section:researcher-route -->
## How to check the results

See the [report, protocol, ratings and code](https://github.com/before-we-build/before-we-build-research/tree/main/research/studies/science-religion-1526-2025). With Python 3.11 or later and NumPy, run `python -B research/studies/science-religion-1526-2025/check.py` from the repository root.

The [[temporistics-historical-past-en|follow-up analysis]] asks which of the five matches remain when only historical reconstruction counts as Past.
