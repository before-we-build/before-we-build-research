# Wiki readability review, 15 December 2026

The review covered **217 groups in English, Russian and Ukrainian**. All 216 active groups received edits. The three historical versions of `public-figure-typing-pipeline-run-2026-06-21-method-v2` were read and left intact.

| Area | Active groups | Edited files |
|---|---:|---:|
| Orientation, glossaries and naming audit | 5 | 15 |
| Concepts | 79 | 237 |
| Entities | 83 | 249 |
| Relations | 4 | 12 |
| Sources | 45 | 135 |
| **Total** | **216** | **648** |

## What the editors checked

The session did not expose the new role by name. Editors worked from the [full readability-editor instructions](../.agents/roles/readability-editor.md) on separate drafts. The wiki contributor integrated the revisions. Reviewers checked selected source attributions and empirical claims. This pass used editorial self-checks, with no reader study or six-role SNIL assessment.

- The opening of each type entry explains how to read its code. The entry distinguishes a proposed pattern from an observation or a prediction about someone.
- The [Psychosophy relations example](../wiki/relations/psychosophy-intertype-relations-ru.md) walks through the digits of `2134`. In the function descriptions, shared cautions about accentuations appear next to the table instead of recurring after each entry.
- The [infrastructure overview](../wiki/sources/deep-research-report-uk.md) explains jobs such as resuming interrupted work and restricting access before asking readers to compare software.
- A useful self-check for the savings study was whether a reader could tell what the researcher assigned at random and what she measured. A second check asked whether the absence of additional predictive value meant a predictor had no value on its own.

The comparison against `c1bd86a` covered all localized pages. It checked section order, code blocks, retained internal link targets and exceptions involving numbers and source links. The original questionnaires, scoring rules, and files in `raw/` remain unchanged.

## What the automated checks mean

The same repository checker ran on both versions of all 651 pages. These counts describe the text. They cannot measure what readers actually understood.

| Diagnostic | Before | After |
|---|---:|---:|
| Long sentence | 165 | 102 |
| Long paragraph | 128 | 132 |
| Multiple signs of difficulty in one paragraph | 57 | 46 |
| Missing curiosity hook | 119 | 42 |

All 132 long-paragraph warnings in the revision start at a table row (118) or a list item (14). The checker groups adjacent rows or items together. Splitting a comparison table or a sequence of test items just to lower that count could make it harder to use.

## Evidence and interpretation

Nine groups received a semantic revision across all three languages. Other groups kept their versions. These were the material decisions.

- [Joel et al., Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7431040/) distinguishes separate models from the improvement gained by adding predictors. At baseline, models using the respondent's individual differences, the partner's, or both accounted for 19%, 5% and 21% of the variance in satisfaction respectively. The respondent's relationship reports accounted for 45%. The authors report 2,413 baseline measures, mostly self-reports.
- [Guo et al.](https://pubmed.ncbi.nlm.nih.gov/41540803/) studied cooperative button presses. The source page and map now use DOI `10.1002/brb3.71214`. The old DOI identified a [different paper](https://doi.org/10.1002/brb3.70231). The task did not measure conversational repair.
- [Schaner](https://www.povertyactionlab.org/sites/default/files/research-paper/732%20Opposites%20Attract%20AEJ.pdf#page=15) randomized interest rates and measured preferences. The summary distinguishes interest forgone from claims about hiding money or overall household welfare.
- [Rossignac-Milon et al.](https://doi.org/10.1037/pspi0000266) studied perceived shared reality. A shared view can be mistaken. The proposed link to Socionics belongs to BWB. The [source map](../wiki/sources/resource-map-en.md) now reflects these four studies and their limits.
- The [Idealist review](../wiki/sources/community-socionics-idealist-ru.md) distinguishes the previous summary from the six archived captures. Four have identical content about exhibition stands. One is damaged. The 2003 title concerns science and business. The attribution of Socionics discussions remains unverified.
- The [brain and typology note](../wiki/sources/brain-typology-neuroscience-en.md) identifies [Benziger’s proposed associations](https://www.jungpage.org/learn/articles/analytical-psychology/29-the-physiology-of-psychological-type-part-ii?showall=1) and separates them from research on memory, valuation and individual differences. It links to the [earlier tables](https://github.com/before-we-build/before-we-build-research/blob/c1bd86afd157f8b281a90b379163cbb24053715a/wiki/sources/brain-typology-neuroscience-en.md) for historical detail. The cited reviews do not establish every region-to-trait pairing.
- The [mapping proposal](../wiki/concepts/cross-typology-mapping-framework-en.md) retains its diagram and flags its unexplained count of 81 alongside the project's 24 permutations. The [scope discussion](../wiki/concepts/psychology-of-everything-en.md) restores the operation of organizing information to the Socionics definition.

## Outstanding source differences

Some earlier versions differ in content. Automated checks of structure and links cannot establish full semantic equivalence.

- In `temporistics-future-technology-attitudes`, the English research section and its counterparts use different controls and criteria for revising the hypothesis. The research design needs a separate decision. In `temporal-aspects`, sensitivity to errors and avoidance of harm also need disambiguation.
- In `fitzsimons-finkel-vandellen-transactive-goal-dynamics-2015`, an older comparison row mentions relationship quality in English and values in Russian and Ukrainian.
- Some English overviews contain more examples or technical detail, notably `deep-research-report`, `fourth-physics-deep-research`, `psychosophy-detailed` and `psychosophy-quadras`. Some descriptions of safety and illustrative cases in the Psychosophy sources also differ. No new evidence was inferred from these differences.
- The source corrections above apply to the wiki. Earlier statements and obsolete references can still appear in immutable source notes. The review covered discrepancies encountered while editing. It did not replicate studies or systematically verify every citation.
