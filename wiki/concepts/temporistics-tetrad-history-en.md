---
title: Testing the order of tetrads in political documents, 1526–2025
type: concept
tags: [temporistics, tetrads, history, document-analysis]
created: 2026-12-29
updated: 2026-12-29
lang: en
translation_group: temporistics-tetrad-history
semantic_version: 1
reviewed_semantic_version: 1
document_status: active
page_role: research-appendix
claim_status: [source-attribution, research-hypothesis, evidence-informed]
claims:
  - id: tetrad-history-era-source
    status: source-attribution
  - id: tetrad-history-proposed-order
    status: research-hypothesis
  - id: tetrad-history-comparison
    status: evidence-informed
caveat_ids: [purposive-document-sample, dependent-observations, no-person-typing, no-generational-inference, no-causal-inference]
sources:
  - raw/temporistics/2026-12-29-tetrad-eras.md
  - raw/temporistics/types.md
  - raw/general/2026-12-29-tetrad-history-sources.md
  - research/studies/tetrad-history-1526-2025/README.md
  - research/studies/tetrad-history-1526-2025/observations.csv
  - research/studies/tetrad-history-1526-2025/check.py
---

# Testing the order of tetrads in political documents, 1526–2025

English · [[temporistics-tetrad-history-ru|Русский]] · [[temporistics-tetrad-history-uk|Українська]]

<!-- section:question -->
## Do the reasons for political decisions follow a pattern?

<!-- claim:tetrad-history-proposed-order -->
**The proposed order did not stand out in this sample.** The tetrad number changed 14 times. Only one change matched a step around the proposed cycle **1 → 2 → 3 → 4 → 5 → 6 → 1**. One matched a step in reverse.

<!-- claim:tetrad-history-era-source -->
[[temporistics-overview-en|Temporistics]] groups six tetrads into three overlapping eras. The [original sketch](https://temporistics.space/types) gives no historical timeline. We proposed testing whether the reasons given for political decisions follow this order.

<!-- section:method -->
## How we compared the documents

We deliberately selected two series covering 1526–2025. The first contains 20 documents from England and later Britain, one per quarter century. The second contains 10 European agreements, one per half century. The intervals between documents vary within each series.

In two separate runs, the same language model received 30 shuffled Russian summaries without years, titles or the proposed order. In Temporistics, the aspects in the first and fourth positions determine the tetrad number. For this test we used a pair of themes in the text as a proxy. We did not assign aspect positions to people.

<!-- section:example -->
## Three consecutive agreements in the sample

| Document | What the selected passage says | How we interpreted the themes |
|---|---|---|
| [Treaty of Osnabrück, 1648, Article V](https://germanhistorydocs.org/en/from-the-reformations-to-the-thirty-years-war-1500-1648/peace-treaties-of-westphalia-october-14-24-1648) | The distribution of church property on 1 January 1624 served as the basis for restitution. | Past and Present (1) |
| [Peace of Utrecht, 1713, act of renunciation](https://primarydocuments.ca/wp-content/uploads/2018/04/TreatyUtrecht1713.pdf#page=11) | The king of Spain renounced his and his descendants’ claims to the French throne to keep the crowns separate. | Present and Future (5) |
| [Treaty of Paris, 1763, Article IV](https://avalon.law.yale.edu/18th_century/paris763.asp) | France ceded Canada to Britain. Residents were guaranteed freedom of Catholic worship within the limits of British law. | Present and Eternity (3) |

All three passages concern what someone owns or has the right to do. We associated that theme with the Present. It persists across **1 → 5 → 3**, although neither step follows the proposed order.

<!-- section:results-and-limits -->
## What the comparison showed

<!-- claim:tetrad-history-comparison -->
Both runs assigned the same definite pair to 24 of 30 summaries. We compared only adjacent documents within each series and never bridged a gap. Of 28 possible comparisons, 17 remained. The number stayed the same in three and changed in 14.

In 11 of the 14 changes, one aspect carried over. The scheme makes such overlaps easy to find. Each tetrad shares an aspect with four of the other five. There are 32 ways to visit all six numbers once and return to the start while keeping one aspect at each step, counting each direction separately. **30 of the 32 orders**, including the proposed one, matched at least one observed change.

The Present appeared in 19 of 24 pairs. This may reflect the selection of legal texts dealing with rights and powers. Two runs of one model do not provide independent judgments. Adjacent comparisons can share a document. These data cannot establish why themes changed or how generations experienced events.

<!-- section:calendar -->
## What changes when we use the dates?

Can the earlier texts help us predict the numbers of the later ones? We split a hypothetical cycle into six equal phases. For each whole period from 80 to 90 years, plus 150 and 300 years, we fitted a common starting point for both series using dates through 1775. Each half contained 12 definite pairs.

The 80- and 81-year models tied for first place with seven matches each in the earlier half. After 1775 they matched once and zero times respectively. Always choosing 3, the most frequent early number, gave three later matches. An 86-year period gave five in each half. All the data were already visible when we designed this check, so singling out a successful period after the fact risks overfitting.

One further pattern emerged after counting. In nine changes both pairs included the Present. Seven followed the arrows **1 → 5 → 3 → 1** and two went in reverse. Neither series completed an uninterrupted turn. This idea needs testing on different texts.

<!-- section:researcher-route -->
## How to check the counts

The [report](https://github.com/before-we-build/before-we-build-research/tree/main/research/studies/tetrad-history-1526-2025) explains how we selected documents. The [table](https://github.com/before-we-build/before-we-build-research/blob/main/research/studies/tetrad-history-1526-2025/observations.csv) contains the summaries, links and both sets of codes. From the repository root, run `python research/studies/tetrad-history-1526-2025/check.py` and find the `strict` row for `UK+EU`.

See the [[temporistics-tetrad-domains-en|follow-up study in five fields]] for a test of these ideas on new material.
