# Reading the wiki in different ways

Editorial review, 16 December 2026. The [earlier comparison](../research/literature/reading-2026-12-15/README.md) describes the earlier text. We have not repeated the comparison or tested comprehension with readers.

## Try a conversation

Read the opening, expand the fictional conversation and answer the question before opening the explanation. Each row links to the same situation in three languages. The conversations work in GitHub Markdown as well as on the website.

| What changes in the example? | English | Русский | Українська |
| --- | --- | --- | --- |
| Has the decision to move changed? | [EN](../wiki/start-here-en.md) | [RU](../wiki/start-here-ru.md) | [UK](../wiki/start-here-uk.md) |
| Who agreed to help? | [EN](../wiki/concepts/value-moral-compatibility-en.md) | [RU](../wiki/concepts/value-moral-compatibility-ru.md) | [UK](../wiki/concepts/value-moral-compatibility-uk.md) |
| How long are we staying? | [EN](../wiki/concepts/strategic-compatibility-en.md) | [RU](../wiki/concepts/strategic-compatibility-ru.md) | [UK](../wiki/concepts/strategic-compatibility-uk.md) |
| Who checks the quote before we accept? | [EN](../wiki/concepts/operational-compatibility-en.md) | [RU](../wiki/concepts/operational-compatibility-ru.md) | [UK](../wiki/concepts/operational-compatibility-uk.md) |
| Can we catch the last bus? | [EN](../wiki/concepts/tactical-compatibility-en.md) | [RU](../wiki/concepts/tactical-compatibility-ru.md) | [UK](../wiki/concepts/tactical-compatibility-uk.md) |
| Who is responsible for the budget? | [EN](../wiki/concepts/latent-process-en.md) | [RU](../wiki/concepts/latent-process-ru.md) | [UK](../wiki/concepts/latent-process-uk.md) |
| Whose goal is it? | [EN](../wiki/concepts/michelangelo-phenomenon-en.md) | [RU](../wiki/concepts/michelangelo-phenomenon-ru.md) | [UK](../wiki/concepts/michelangelo-phenomenon-uk.md) |
| Did both participants get faster? | [EN](../wiki/sources/guo-gong-yang-executive-social-hyperscanning-2026-en.md) | [RU](../wiki/sources/guo-gong-yang-executive-social-hyperscanning-2026-ru.md) | [UK](../wiki/sources/guo-gong-yang-executive-social-hyperscanning-2026-uk.md) |
| What does 45% describe? | [EN](../wiki/sources/joel-eastwick-finkel-machine-learning-relationships-2020-en.md) | [RU](../wiki/sources/joel-eastwick-finkel-machine-learning-relationships-2020-ru.md) | [UK](../wiki/sources/joel-eastwick-finkel-machine-learning-relationships-2020-uk.md) |
| Did asking questions help? | [EN](../wiki/sources/rossignac-milon-bolger-higgins-merged-minds-2021-en.md) | [RU](../wiki/sources/rossignac-milon-bolger-higgins-merged-minds-2021-ru.md) | [UK](../wiki/sources/rossignac-milon-bolger-higgins-merged-minds-2021-uk.md) |

## What changed across the wiki

The website now offers a question and three links in the contents of each of the 648 active pages. The links use local headings and shared section identifiers. In a source summary, for example, the reader can follow a claim to its evidence and limitations. We chose the links by hand for [62 groups](../scripts/wiki_reader.json). The other 154 use [shared section patterns](../scripts/wiki_reader.py). The archived group keeps its original text and has no suggested route.

Select **Listen** on the website to hear an article, a section or an available conversation. The browser needs a local voice for the page language. The reader starts playback and can pause or stop. Closed answers stay out of the reading. The player reads table values with their column labels, preserves inline terms and skips code blocks and web addresses. The page collects no answers.

The [editor](../.agents/roles/readability-editor.md) can choose among eight ways to explain a difficulty. A reader may use several formats in the same article. We assign no learning style to anyone.

## Checks on meaning

- In the [Michelangelo phenomenon paper](https://faculty.wcas.northwestern.edu/eli-finkel/documents/69_DrigotasRusbultWieselquistWhitton1999_JournalOfPersonalityAndSocialPsychology.pdf), the person's own ideal matters. BWB supplies the five questions. The example asks who chose the goal and whether declining is possible.
- In [Guo et al.](https://doi.org/10.1002/brb3.71214), the association in section 3.5 concerns changes at the pair level. The summary separates baseline measures and retains the multiple comparison qualification from section 3.4.2. The 40 ms and 20 ms figures in the exercise are invented for arithmetic.
- In [Joel et al., figure 2](https://sites.lsa.umich.edu/whirl/wp-content/uploads/sites/792/2020/08/Joel-et-al-2020-PNAS.pdf#page=5), the 45% refers to variation in initial satisfaction ratings. The summary explains how predictions were checked and why follow-up and sample composition matter.
- In [Rossignac-Milon et al., study 3](https://blogs.cuit.columbia.edu/mayarossignacmilon/files/2021/05/Rossignac-Milon.JPSP_.2021.pdf#page=9), participants rated their experience of interpreting images together. The conversation distinguishes that report from an observer's record of agreement. The contribution of clarifying questions remains open.
- [Level boundaries](../wiki/concepts/compatibility-level-boundaries-en.md) allows a dispute to involve several levels without assuming a frequency. [Project positioning](../wiki/concepts/project-positioning-en.md) identifies Cognitive Matchmaker as an earlier idea that may be developed later.

## Verification and limits

We edited 36 Markdown pages in 12 groups. Ten groups received conversations, four of those also received source corrections and two more received scope corrections. The original sources and archive were left intact.

- The Python suite passed 132 tests. Seven Node tests used a simulated speech service. All local references passed across 652 generated pages including the hub.
- The strict narrative check reported no errors. The 231 advisory findings across the wiki were all outside the 36 edited pages. The separate check of the unchanged source narrative reported three warnings.
- Chrome previews covered all three languages and widths from 320 to 1280 pixels. We checked the disclosures, links, small-screen layout and missing-voice message. A simulated local voice exercised playback controls and prevented the closed answer from being spoken. The test browser offered no matching voice for actual listening in the tested English and Russian pages. Voice quality remains unverified.

A useful follow-up would give new readers the original or the revised article and ask them to explain the main claim, apply it to a different situation and identify one unsupported conclusion. A shorter reading time alone would not establish better understanding.
