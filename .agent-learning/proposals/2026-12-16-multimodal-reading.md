---
title: Optional ways to explain difficult wiki passages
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
  - .agent-learning/logs/2026-12-16-multimodal-reading.md
  - governance/agent-system/policies/review-routing.yaml
  - https://pubmed.ncbi.nlm.nih.gov/39055994/
---

# Multimodal reading in the wiki

## Target and opportunity

The [request](../logs/2026-12-16-multimodal-reading.md) concerns
`readability-editor`. Its seven methods and first-reading check leave open
how to choose between a diagram, dialogue and other ways of showing an idea.
A fixed set of extra sections would repeat material and could separate
qualifications from the claims they limit.

## Evidence and scope

[Clinton-Lisell and Litzinger (2024)](https://pubmed.ncbi.nlm.nih.gov/39055994/)
found an average benefit of matching instruction to a preferred modality.
The authors judged the benefits too small and infrequent for widespread use,
citing costs and low study quality. Their analysis did not test this editorial
standard. Choose by the difficulty in the passage. Never assign reader types
or promise a learning outcome.

## Proposed instruction change

Give the editor eight optional ways to make a point clearer. Use the fewest
that address the difficulty, including none. Keep the original reasoning and
uncertainty visible in every form. Reserve detailed or supporting material
for optional expansion only when the main explanation stands on its own.

## Risk and review

Moderate risk. A diagram could imply a causal link or a fictional line might
be mistaken for testimony. Keep invented cases explicitly hypothetical and
require an equivalent explanation in text. Retain all existing specialist
gates, source rules and wiki ownership. Advice, scoring and permissions
stay unchanged. The user requested implementation. Request review by
`empirical-claims-caveats-reviewer` for the limits of inference and record
the [decision](../reviews/2026-12-16-multimodal-reading.md) before adoption.

## Patch sketch

- Add one section before the first-reading check in the shared prompt.
- Extend the existing discussion example with a hypothetical exchange.
- Add regression checks and regenerate all four projections and their lock.

## Acceptance criteria

- A clear passage can stay unchanged. A difficult one can use a diagram,
  spoken line, small exercise, chain of reasoning, analogy, possible feeling,
  practical question or check on evidence without a template or reader labels.
- The example distinguishes a lack of objections from unanimous agreement.
  The distinction survives with the diagram removed or extra details closed.
- EN/RU/UK suggestions retain the same case, claims, sources, qualifications
  and section IDs. The wiki contributor keeps responsibility for all edits.
- The role tests and both drift checks pass. Static checks establish coverage
  of instructions and generation only. Human comprehension remains untested.

## Rollback

Revert the added section and its tests, then run both generators and drift
checks. Keep the earlier first-reading check and the decision records intact.
