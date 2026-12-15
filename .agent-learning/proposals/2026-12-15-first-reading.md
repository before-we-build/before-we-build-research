---
title: Check first-reading comprehension in the readability editor
type: agent-improvement-proposal
created: 2026-12-15
updated: 2026-12-15
status: applied
risk: moderate
target_entities:
  - kind: instruction
    id: readability-editor
    path: .agents/roles/readability-editor.md
affected_targets: [antigravity, claude-code, codex, opencode]
required_reviewers: [empirical-claims-caveats-reviewer, statistical-validation-agent]
sources: [.agent-learning/logs/2026-12-15-first-reading.md, governance/agent-system/policies/review-routing.yaml]
---

# First-reading comprehension

## Target and opportunity

The [request](../logs/2026-12-15-first-reading.md) concerns the existing
`readability-editor`. Its comprehension check asked whether the reader
could restate the point and limits. That permits repeating the example
without understanding why it fits.

## Proposed change

Check the point, reasoning, retelling to a friend, new application, near
miss and uncertainty in each language. Fix the first missing link in the
prose. Keep examples separate from evidence and label editorial self-checks.

## Risk and review

Moderate risk. An editor could supply an unsupported mechanism or turn an
inconclusive result into a firm finding. Preserve the existing delegation and
review rules, all qualifications, canonical rows and instrument safeguards.
No scoring or high-stakes advice changes. Request review from
`empirical-claims-caveats-reviewer` for inference limits and
`statistical-validation-agent` for the illustrative comparison. The user
requested implementation. Record decisions in the
[review](../reviews/2026-12-15-first-reading.md).

## Patch sketch

- Expand the paraphrase method and comprehension question in the shared role.
- Illustrate how an inconclusive comparison can be misread.
- Test the instructions and regenerate the four projections.

## Acceptance criteria

The editor checks transfer without copying the supplied case, names the
decisive difference and preserves unknowns. It rechecks each affected
language after repairs and distinguishes its self-check from reader feedback.
The example must leave equality unproven. Generated instructions must match.

## Rollback

Revert this role change and its regression checks, then run both generators
and drift checks again. Retain the decision history.
