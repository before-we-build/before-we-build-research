---
title: Readability editor for existing EN/RU/UK prose
type: agent-improvement-proposal
created: 2026-12-15
updated: 2026-12-15
status: applied
risk: moderate
target_entities:
  - kind: role
    id: readability-editor
    path: governance/agent-system/roles/readability-editor.yaml
  - kind: instruction
    id: readability-editor
    path: .agents/roles/readability-editor.md
  - kind: instruction
    id: master-orchestrator
    path: .agents/roles/master-orchestrator.md
affected_targets: [antigravity, claude-code, codex, opencode]
required_reviewers: [source-provenance-auditor, empirical-claims-caveats-reviewer]
sources: [.agent-learning/logs/2026-12-15-readability-editor.md, .agents/ORGANIZATION.md, .agents/skills/scientific-narrative/SKILL.md]
---

# Edit existing prose for its intended reader

## Need and evidence

The [user request](../logs/2026-12-15-readability-editor.md) calls for a
finished revision with a meaning check. Existing roles cover introductory
explanations, independent style findings and reader simulation. A single
editor can own a routine rewrite without changing the six-role collegium.

## Proposed change

Register one explanation-team writer reporting to master-orchestrator. Route
audits to a read-only pass, rewrites to returned text and explicit file edits
to the assigned owner. The wiki contributor remains the only wiki writer.

Teach plain language, information style, known-to-new transitions, everyday
examples, rhythm, visual organization and paraphrase testing. Check ease of
reading, comprehension, cohesion, engagement and naturalness separately.
Compare the result with the original in both directions. Keep unsupported
interpretations out of the revision. Never claim simulated feedback came
from readers.

## Risk and review

Simplification could erase uncertainty, misattribute evidence or lose safety
conditions. Preserve the original wherever equivalence remains uncertain.
Request provenance and empirical caveat reviews before adoption. Refer material
domain questions to their specialists under the review-routing policy. The
user explicitly requested the role. No new scientific findings, scoring
system, specialist authority or high-stakes advice are proposed.

## Implementation and acceptance

Use one instruction file for both generators. Update the registry, routing,
ownership and usage documentation. Keep the deployment lock reproducible on
Windows and Unix. Verify generated prompts and permissions, run drift checks
and project tests, and exercise the editor on dense and already clear prose.
Check numeric qualifiers, source placement, causal limits, the raw boundary
and handoff of a wiki triad. Record outcomes and limitations in the review.

The [review record](../reviews/2026-12-15-readability-editor.md) covers
the decision, changes made after review and behavior checks.

## Rollback

Remove this role, registrations, routing, documentation and associated
tests, then regenerate both sets of adapters. Keep decision history and
unrelated work intact.
