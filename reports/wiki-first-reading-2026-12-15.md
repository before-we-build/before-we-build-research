# First reading of the wiki, 15 December 2026

The second editorial pass covered **216 active articles in three languages**. Editors revised all 648 English, Russian and Ukrainian pages. The three historical versions of `public-figure-typing-pipeline-run-2026-06-21-method-v2` were reviewed and left unchanged.

| Section | Articles | Pages edited |
|---|---:|---:|
| Orientation, glossaries and naming | 5 | 15 |
| Concepts | 79 | 237 |
| Entities | 83 | 249 |
| Relations | 4 | 12 |
| Sources | 45 | 135 |

## What should someone be able to explain after one reading?

The [readability editor](../.agents/roles/readability-editor.md#check-comprehension-after-one-reading) asks for the main point and the steps that support it, a retelling for a friend, a new example and the limits of the evidence. Change a key detail in the example. Can the reader explain why the conclusion might change?

The session did not offer the editor by name. Editors applied the updated instructions directly to working copies. The wiki contributor integrated the reviewed text. Additional reviewers checked selected passages for changes in meaning, statistical reasoning and source attribution.

These were **editorial self-checks**. No readers participated. This pass did not run the separate six-role scientific narrative review or independently verify every primary source.

## Examples of the checks

- [Moving house](../wiki/start-here-ru.md). A person has yet to look at housing listings. They may have changed their mind, or they may be waiting for an agreement on rent. A useful retelling keeps both possibilities open. An explicit statement about changing their mind would supply new evidence.
- [Checking understanding](../wiki/glossary-extended-ru.md). Imagine someone asking whether to meet a train at seven. The other person corrects the time to eight. Now replace that correction with a question about parking. Both versions have two turns. Only the first contains a correction. The edit names the number of turns so that readers cannot mistake it for speaking time.
- [Reading a code](../wiki/entities/psychosophy-type-eflv-en.md). A neighbor tries different table layouts with others and moves them when space feels tight. If organizing the seating was that neighbor’s assigned duty, the task itself may explain the action. The code gives the order of the positions. It cannot tell us what happened first.
- [Comparing two codes](../wiki/relations/psychosophy-intertype-relations-ru.md). In `LEVF → ELVF`, L is second in the other code, so the result starts with 2. Reversing this pair gives the same sequence. Generalizing that symmetry to all pairs would be a mistake.
- [Reading an experiment](../wiki/sources/guo-gong-yang-executive-social-hyperscanning-2026-ru.md). The article separates the recorded signals from how well participants performed the joint task. The reported comparison of performance left the size and even the presence of an effect uncertain.

## Four clarifications that changed the semantic version

The following changes apply across all three languages.

- [Technology and the Future](../wiki/concepts/temporistics-future-technology-attitudes-en.md) retains the earlier research proposal. The article now explains why a non-significant result alone cannot rule out an association. An even distribution of answers overall can also hide group differences. The proposed controls and decision rules still differ across languages. They do not constitute an agreed protocol.
- [Socionics overview](../wiki/sources/socionics-detailed-en.md) flags a conflict. The English Part II table gives ILE the fourth element Si. The Russian and Ukrainian appendices give Fi. The [project entry](../wiki/entities/ile-intuitive-logical-extrovert-en.md) uses Fi. The tables remain available for comparison. The local sources do not establish the cause of the conflict.
- [Function signs](../wiki/sources/socionics-function-dichotomies-en.md) now links to the [school-specific convention](../wiki/sources/socionics-plus-minus-signs-en.md). The older English text said there was no dedicated page. A documented rule and a source are still required before assigning a sign.
- [Psychosophy test descriptions](../wiki/sources/psychosophy-typing-methods-ru.md) flag stronger wording about authorship in the Russian table. Three versions of the [same account](../raw/general/psychosophy-typing-methods.md) cannot independently establish who wrote the 40-item test. Even confirmed authorship would leave its validity open.

## Verification and remaining limits

Comparison with `696cbe6` covered all 651 files. The edits preserved section identifiers and order, block quotations, code, external URLs, existing wiki link targets and table data. Six localized internal links were added. The English titles for Author, Guru and Critic now include the original name and a position code. These titles and the repeated item count in the authorship notes account for the differences in standalone numeric tokens. No source files in `raw/`, instrument items or scoring rules were changed.

In 48 Model A tables, six cells per row had only five headers. Each now labels the sixth column for alternative explanations. All 384 data rows stayed intact.

The same repository checker ran on both versions of all 651 pages. These counts describe warnings. They cannot tell us how much a reader learned.

| Diagnostic | Previous pass | This pass |
|---|---:|---:|
| Long sentence | 102 | 35 |
| Long paragraph | 132 | 132 |
| Multiple signs of difficulty in one paragraph | 46 | 33 |
| Missing curiosity hook | 42 | 31 |

All 132 long-paragraph warnings start at a table (118) or a list (14). The checker groups adjacent rows or items together. Some long-sentence warnings involve quoted material, publication titles or adjacent citations.

The [earlier review](wiki-readability-2026-12-15.md#outstanding-source-differences) lists differences that still need source work. For example, [temporal aspects](../wiki/concepts/temporal-aspects-en.md) uses error sensitivity in English and harm avoidance in Russian and Ukrainian. Some English source summaries contain more examples and detail. Equal section identifiers cannot establish that all translated passages mean exactly the same thing.

## Local checks

All 127 tests and the project checks passed. The site builder generated 652 HTML pages including the index. The generated reference check passed.

In a Chrome preview, long tables squeezed the first two headings and even the code Ne onto multiple lines. The table now wraps at word boundaries and scrolls inside the article when necessary. The Russian ILE page kept the two labels and Ne on one line at 320, 360, 768 and 1440 pixels. At each width the last column was reachable without making the page itself scroll horizontally. Spot checks also covered the English and Ukrainian EFLV pages and the Russian summary of the cooperation experiment.
