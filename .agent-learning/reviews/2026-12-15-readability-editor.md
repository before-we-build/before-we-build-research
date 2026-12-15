---
title: Review of the readability editor
type: agent-improvement-review
created: 2026-12-15
updated: 2026-12-15
status: approved
---

# Review decision

The user requested implementation. The [proposal](../proposals/2026-12-15-readability-editor.md)
and draft of [the role](../../.agents/roles/readability-editor.md) received two
independent agent reviews before adoption. The scope was the instruction and
its treatment of evidence. No human reader study took place.

- `source-provenance-auditor` approved the treatment of quotations, attribution,
  citations and unavailable sources. The reviewer checked the practical guides
  from Saskatchewan, Главред, Duke and Ильяхов. The adopted text links directly
  to Harvard's structural guidance and identifies BWB's own editorial synthesis.
- `empirical-claims-caveats-reviewer` approved the distinction between associations
  and causes, evidence and hypotheses, and self-checks and reader feedback.
  The revision keeps the discussion context and avoids equating a lack of
  objections with silence. Proposed edits to instruments require psychometric
  review.

The stewardship review identified a distinct deliverable for an editor who
returns finished prose for the existing audience. The wiki contributor keeps
ownership of all three peers. No scoring, specialist overrides, changes to
scientific claims or changes to the six-role workflow were authorized.

## Behavior checks

The host's current roster predated this role. Two separate generic subagents
received the full instructions. These checks exercise the prompt. Discovery
by name in a fresh session and performance with human readers remain untested.

1. With the draft, the editor left a clear Ukrainian consent sentence intact.
   Its English audit covered all five qualities and flagged the assumption
   that data collection actually occurred. In a fictional Russian example,
   it paraphrased a count as frequency on second mention. The adopted prompt
   now explicitly preserves the measured quantity throughout.
2. With the regenerated Codex instructions, a fresh editor kept “число споров”
   on both mentions, preserved 7 of 24 pairs, two weeks, the placeholder [A]
   and a possible competing explanation. It drew no causal conclusion.
   It returned aligned suggestions for the `hypotheses` section of the
   `latent-process` triad, kept innateness uncertain, and flagged a possible
   difference between “unvalidated” and “непроверенные” for the wiki owner.
   It kept raw sources unchanged and referred item edits for review.

To repeat the regression exercise, ask for a plain Russian revision of this
fictional input. The reference is a placeholder, with no underlying study.

> По данным авторов, у 7 из 24 пар в течение двух недель наблюдалась связь
> между усталостью и числом споров [A]. Возможно, на оба показателя влияла
> нагрузка. Направление причинной связи установить не удалось.

The integration tests in `tests/test_readability_editor.py` check routing,
access, matching instructions on four hosts and portable lock entries.
