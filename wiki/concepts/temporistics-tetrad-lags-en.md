---
title: Do tetrads change at different times in five fields? 1526–2025
type: concept
tags: [temporistics, tetrads, history, document-analysis]
created: 2026-12-29
updated: 2026-12-29
lang: en
translation_group: temporistics-tetrad-lags
semantic_version: 1
reviewed_semantic_version: 1
document_status: active
page_role: research-appendix
claim_status: [research-hypothesis, evidence-informed]
claims:
  - id: tetrad-lags-recurrence
    status: research-hypothesis
  - id: tetrad-lags-exact
    status: evidence-informed
  - id: tetrad-lags-rotations
    status: evidence-informed
  - id: tetrad-lags-destination
    status: evidence-informed
caveat_ids: [exploratory-analysis, purposive-document-sample, dependent-observations, no-person-typing, no-generational-inference, no-causal-inference]
sources:
  - research/studies/tetrad-domains-1526-2025/README.md
  - research/studies/tetrad-domains-1526-2025/ratings.csv
  - research/studies/tetrad-domains-1526-2025/cards.md
  - research/studies/tetrad-lags-1526-2025/README.md
  - research/studies/tetrad-lags-1526-2025/check.py
---

# Do tetrads change at different times in five fields? 1526–2025

English · [[temporistics-tetrad-lags-ru|Русский]] · [[temporistics-tetrad-lags-uk|Українська]]

<!-- section:question -->
## Does one field consistently follow another?

<!-- claim:tetrad-lags-recurrence -->
**We found three exact matches in 84 comparisons.** Two involved a change from 3 to 4 in philosophy and religion. Philosophy came first in one case and religion in the other. We have too few examples to test whether the same pair of fields shows the same delay again.

After seeing the [[temporistics-tetrad-domains-en|results for five fields]], we asked a new question. Would the same change appear in another field one or more quarter centuries later? This is an exploratory analysis of the original data.

<!-- section:method -->
## What counts as a match?

We reused 100 handpicked examples from philosophy, religion, art, science and technology. Each field has one card for each of 20 periods of 25 years. A tetrad number stands for two prominent themes in a summary. For example, 3 pairs the Present with Eternity. In 4, the Future takes the place of the Present.

Two runs of the same language model agreed on a definite number for 67 cards. We left the rest blank. We compared adjacent cards within each field and stopped at gaps. We kept only comparisons where the number changed in both fields. An exact match requires the same starting and ending numbers.

<!-- claim:tetrad-lags-exact -->
| Delay in 25-year periods | 0 | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|---:|
| Exact matches / comparisons | 0/12 | 0/21 | 1/20 | 2/20 | 0/23 |

At zero delay we counted each pair of fields once. For each positive delay we checked both directions. Only delays of +1 to +4 contribute to the 84 comparisons.

<!-- section:example -->
## Which changes matched?

| Earlier cards | Later cards | Change | Delay in periods | Years between the second cards |
|---|---|---|---:|---:|
| Philosophy `PH05 → PH06` | Religion `RE07 → RE08` | 3 → 4 | +2 | 57 |
| Religion `RE07 → RE08` | Philosophy `PH10 → PH11` | 3 → 4 | +3 | 77 |
| Science `SC14 → SC15` | Philosophy `PH17 → PH18` | 2 → 3 | +3 | 76 |

The first two rows reuse the same religious examples. The baptism at Schwarzenau (1708) falls 57 years after Hobbes’s book (1651) and 77 years before Kant’s (1785). These dates tell us when the selected events took place or works appeared. They cannot tell us when a whole field changed.

<!-- section:reference -->
## How unusual are three matches?

Only four of the ten pairs of fields share any change in the same direction. Each shares just one such change, which occurs only once in at least one of the two fields. That leaves no way to observe a second exact match for the same pair at the same delay.

<!-- claim:tetrad-lags-rotations -->
Each field has 19 places where the number could change. We rotated these 19 positions independently for each field, moving gaps with them. We never formed a new transition from the last card to the first.

For each rotation we counted matches across all 80 combinations of 20 ordered pairs and four positive delays. **951,722 of 2,476,099 rotations (38.4%)** produced at least three matches. This gives a point of comparison for the exploratory search.

<!-- section:destination -->
## What if only the ending numbers have to match?

<!-- claim:tetrad-lags-destination -->
We compared science cards with philosophy cards three periods later. Both numbers changed in three comparisons. In each comparison, the two fields ended on matching numbers. Only the last also started at the same number.

| Science | Philosophy | Years apart |
|---|---|---:|
| Linnaeus (1735), 6 → 3 | Hegel (1807), 4 → 3 | 72 |
| Darwin (1859), 5 → 2 | de Beauvoir (1949), 3 → 2 | 90 |
| Röntgen (1895), 2 → 3 | Rawls (1971), 2 → 3 | 76 |

The two model runs give 3/4 (A) and 3/3 (B) when used separately. With the agreed numbers, we repeated the rotations. In **1,282,633 of 2,476,099 rotations (51.8%)**, at least one of the 80 combinations yielded three or more matching endings.

If we compare the numbers on individual cards regardless of any change, the result is **7/13** both with a shift of three periods and with no shift.

<!-- section:limits -->
## What would help test this lead?

The sample mainly covers European and North American traditions. Selection, wording and gaps can all affect which changes appear. Multiple comparisons reuse the same cards. These counts cannot establish influence between fields or assign a type to a person, generation, era or entire field.

Would the same delay recur with several independently selected works per period? A new study could specify the fields, direction, delay and matching rule before selecting the works.

<!-- section:researcher-route -->
## How to check the counts

The [study report and code](https://github.com/before-we-build/before-we-build-research/tree/main/research/studies/tetrad-lags-1526-2025) describe the comparisons. From the repository root, run `python -B research/studies/tetrad-lags-1526-2025/check.py --rotations`.

See the [[temporistics-tetrad-decades-en|follow-up with five examples per field per decade]].
