---
title: Historical reconstruction in science and Future in religion, 1526–2025
type: concept
tags: [temporistics, history, science, religion, document-analysis]
created: 2026-12-29
updated: 2026-12-29
lang: en
translation_group: temporistics-historical-past
semantic_version: 1
reviewed_semantic_version: 1
document_status: active
page_role: research-appendix
claim_status: [research-hypothesis, evidence-informed]
claims:
  - id: historical-past-order
    status: research-hypothesis
  - id: historical-past-readings
    status: evidence-informed
  - id: historical-past-sequences
    status: evidence-informed
  - id: historical-past-comparison
    status: evidence-informed
  - id: historical-past-sensitivity
    status: evidence-informed
caveat_ids: [purposive-document-sample, christian-only-new-sample, shared-model-errors, dependent-observations, sparse-rises, reused-sample, no-person-typing, no-generational-inference, no-causal-inference]
sources:
  - raw/general/science-religion-1526-2025/science.csv
  - raw/general/science-religion-1526-2025/religion.csv
  - raw/general/tetrad-decades-1526-2025/science.csv
  - raw/general/tetrad-decades-1526-2025/religion.csv
  - research/studies/science-religion-1526-2025/README.md
  - research/studies/science-religion-1526-2025/ratings.csv
  - research/studies/science-religion-1526-2025/check.py
  - research/studies/historical-past-1526-2025/protocol.md
  - research/studies/historical-past-1526-2025/README.md
  - research/studies/historical-past-1526-2025/readings.py
  - research/studies/historical-past-1526-2025/A.json
  - research/studies/historical-past-1526-2025/B.json
  - research/studies/historical-past-1526-2025/ratings.csv
  - research/studies/historical-past-1526-2025/decades.csv
  - research/studies/historical-past-1526-2025/lags.csv
  - research/studies/historical-past-1526-2025/check.py
  - research/studies/historical-past-1526-2025/paired.py
---

# Historical reconstruction in science and Future in religion, 1526–2025

English · [[temporistics-historical-past-ru|Русский]] · [[temporistics-historical-past-uk|Українська]]

<!-- section:question -->
## What remains of the five matches?

<!-- claim:historical-past-order -->
In the 300 summaries added for the [[temporistics-science-religion-en|previous study]], the share of science summaries featuring Past rose five times. Each time, the share of religion summaries featuring Future rose the following decade. Would we see the same sequence if we counted only historical reconstruction as Past?

**Two of the five matches remain, one of them disputed.** Across all 800 summaries, the association was stronger when the rise in religion came first. We could not establish a consistent order.

<!-- section:readings -->
## What counts as a reconstruction?

<!-- claim:historical-past-readings -->
A summary had to say both **what happened in the past and how researchers inferred it**. We marked inheritance, regeneration and continuity of earlier work separately. A summary could also count as a reconstruction if it gave evidence for a distinct historical inference.

One language model read all 400 science summaries twice in separate sessions. We shuffled the texts for each session. The model saw no dates from headings, sources, previous ratings or expected time lag. Both readings found reconstruction in 9 summaries and neither found it in 390. We counted the one disagreement as half a point. Every summary stayed in the denominator. We kept the original ratings for Future in religion, covering plans, goals and forecasts.

<!-- section:sequences -->
## Which cases still count?

<!-- claim:historical-past-sequences -->
In the group of 300, each decade had three summaries per field. The table gives the first year of each decade in the original five pairs.

| Science → religion | What the science summaries described | Reconstruction |
| --- | --- | --- |
| 1566 → 1576 | Authors expanded earlier works (NS013–014) | No. Continuity |
| 1736 → 1746 | Each half of a hydra grew into a whole animal (NS066) | No. Regeneration |
| 1826 → 1836 | Lyell proposed using present processes to explain past changes to Earth’s surface (NS092) | One reading out of two |
| 1856 → 1866 | Mendel traced traits across generations of peas (NS102) | No. Inheritance |
| 2006 → 2016 | Cells regained the ability to give rise to many cell types (NS145). A genome comparison suggested that some DNA segments came from Neanderthals (NS146) | Both readings counted NS146 for reconstruction and inheritance. NS145 showed regeneration only |

In the two remaining pairs, the religious summaries describe a plan to preach in remote settlements (NR095) and a call for joint prayer and mutual recognition of church ministries (NR150). Two rises in reconstruction fall short of the three required by the protocol.

<!-- section:comparisons -->
## Which rise came first across all 800 summaries?

<!-- claim:historical-past-comparison -->
We recalculated both shares using eight summaries per field per decade. We compared each share with the preceding decade’s share. For the same 48 pairs of consecutive changes, the fractions show how often the second share rose.

| Order | First share rose | First share held steady or fell | Correlation of rises (φ) |
| --- | ---: | ---: | ---: |
| Science → religion | 3/7 | 20/41 | −0.042 |
| Religion → science | 5/23 | 2/25 | +0.194 |

We subtracted the second correlation from the first. The difference D went from **0 under the broad definition to −0.236** for reconstruction alone. We resampled the same blocks of five consecutive comparisons for both definitions. The 95% bootstrap interval for the **change in D** ran from −0.586 to +0.133, including zero.

<!-- section:limits -->
## How much depends on the DNA example?

<!-- claim:historical-past-sensitivity -->
After reviewing NS146, we tried a stricter rule. Whenever either reading found inheritance, regeneration or continuity, we gave the summary a zero for reconstruction. Only the disputed Lyell case remained of the five. When we also required both readings to agree on reconstruction, the share never rose in that group, so D was undefined. Across all 800 summaries, D was −0.126 and −0.273 respectively.

We refined the definition after seeing the original results and tested it on the same archive. The choice of events, the wording of summaries and repeated errors by one model could affect the result. All 150 religion summaries in the added group concern Christianity. The timing of these motifs cannot establish influence between fields or identify the type of a person or generation.

<!-- section:researcher-route -->
## How to check the results

See the [report, protocol, ratings and code](https://github.com/before-we-build/before-we-build-research/tree/main/research/studies/historical-past-1526-2025). With Python 3.11 or later and NumPy, run `python -B research/studies/historical-past-1526-2025/check.py` from the repository root.
