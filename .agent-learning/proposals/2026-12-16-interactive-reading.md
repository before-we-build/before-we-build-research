---
title: Optional predictions and explanations in existing prose
type: agent-improvement-proposal
created: 2026-12-16
updated: 2026-12-16
status: applied
risk: moderate
target_entities:
  - kind: instruction
    id: readability-editor
    path: .agents/roles/readability-editor.md
affected_targets: [antigravity, claude-code, codex, opencode]
required_reviewers: [empirical-claims-caveats-reviewer]
sources:
  - .agent-learning/logs/2026-12-16-interactive-reading.md
  - .agent-learning/proposals/2026-12-16-multimodal-reading.md
  - governance/agent-system/policies/review-routing.yaml
---

# Give readers a chance to try an idea

## Target and opportunity

The [request](../logs/2026-12-16-interactive-reading.md) concerns
`readability-editor`. Its earlier suggestion to change one detail leaves
open what a reader could predict, how to explain a tempting mistake and
how a new case could help a reader check their understanding.

## Proposed instruction change

Offer a concrete question with a prompt answer and a visible qualification.
Follow one everyday situation through a change in the evidence. Let readers
predict, compare explanations, recall the point and try it elsewhere. Pick
only the moves that help, including none. Keep the article complete when
a reader skips every exercise. Preserve the five existing editorial checks.

## Risk and review

A choice could imply a false certainty or hide a caveat. An enjoyable
passage could be mistaken for evidence of learning. Keep the risk moderate
by explaining each option, preserving uncertainty and separating interest
from comprehension, recall and transfer. These are editorial choices.
No learning effect, scoring rule or high-stakes advice is proposed.

The user requested implementation. The task owner accepted the plan.
Request `empirical-claims-caveats-reviewer` review of the example and
inference limits. Record the [decision](../reviews/2026-12-16-interactive-reading.md).
Retain all existing specialist gates, permissions and wiki ownership.

## Patch sketch

- Add a short optional section after the multimodal guidance in the shared role.
- Reuse the hypothetical meeting to compare two possible records of a decision.
- Extend the role tests and regenerate all four adapters and their lock.

## Acceptance criteria

- A clear passage needs no exercise. A prediction in prose gets a nearby
  answer. Interactive explanations can be opened without submitting a choice.
- The example explains both options, changes one fact and checks the same
  distinction in a fresh case. Invite readers to retell the reasoning and its limit.
- Skipping leaves the article, sources and qualifications intact. Avoid
  pressure to continue. No activity count is treated as evidence of learning.
- The editor still sends aligned EN/RU/UK proposals to `wiki-contributor`.
  Role tests and both drift checks pass. They verify instructions and
  distribution only. Human learning remains untested.

## Rollback

Remove this section and the related tests. Run both generators and their
drift checks. Keep the earlier editorial methods and the decision records.
