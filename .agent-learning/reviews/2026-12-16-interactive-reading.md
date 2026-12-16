---
title: Review of optional predictions and explanations
type: agent-improvement-review
created: 2026-12-16
updated: 2026-12-16
status: approved
---

# Scope and decision

The user requested implementation of the
[proposal](../proposals/2026-12-16-interactive-reading.md). The task owner
accepted the plan with two clarifications. The meeting example needs free
and explicit agreement before recording unanimous agreement. The article
must stand on its own, and a reader may open the exercise explanation
directly without answering.

The independent `empirical-claims-caveats-reviewer` approved this change.
Readers may skip an exercise and see the explanation without choosing an
answer. The role distinguishes agreement from silence and separates
evidence of learning from clicks and time spent.

## Stewardship checks

The [editor](../../.agents/roles/readability-editor.md) reuses a hypothetical
meeting. It keeps the original explanation beside the optional exercise.
An unanswered invitation gives readers a different case where the response
remains unknown. These examples offer no evidence about real participants.
The seven methods, five editorial checks, specialist reviews, wiki
ownership and questionnaire safeguards remain in place.

## Verification

Both generators ran. The drift check, adapter check, static agent lint and
all eleven tests in `tests/test_readability_editor.py` passed. The tests
cover the wording, the meeting example and distribution to four hosts.
Reader engagement, recall, comprehension and transfer remain untested.
