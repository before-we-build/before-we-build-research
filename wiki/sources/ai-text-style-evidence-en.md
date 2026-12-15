---
title: "AI text style: evidence and editorial limits"
type: source
tags: [agents, methodology, writing, source-summary]
created: 2026-09-06
updated: 2026-12-15
lang: en
translation_group: ai-text-style-evidence
semantic_version: 1
reviewed_semantic_version: 1
document_status: active
page_role: source-summary
claim_status: [source-attribution, project-definition]
claims:
  - id: ai-style-studies-have-specific-evaluation-conditions
    status: source-attribution
  - id: naturalness-review-targets-editorial-defects
    status: project-definition
caveat_ids: [style-is-not-authorship, no-detector-evasion, language-transfer-unvalidated, pilot-not-universal]
sources: [raw/general/2026-09-06-ai-text-style-source-register.md, https://aclanthology.org/2024.acl-long.674/, https://arxiv.org/abs/2304.02819, https://aclanthology.org/2026.lrec-1.142/, https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-4.pdf]
---

# AI text style: evidence and editorial limits

English · [[ai-text-style-evidence-ru|Русский]] · [[ai-text-style-evidence-uk|Українська]]

<!-- section:overview -->
## Overview

Does a formulaic passage tell us who wrote it? Repeated transitions, vague claims and examples that explain little can make prose feel formulaic. BWB looks at how each passage works in context. Suppose a paragraph begins with “therefore.” Does the conclusion actually follow from the previous paragraph? A missing step in the argument gives an editor something to fix. It tells us too little to identify the author.

<!-- section:source-claims -->
## What the sources claim

- [Dugan et al., RAID (2024)](https://aclanthology.org/2024.acl-long.674/) found that the twelve detectors they tested struggled when the model, generation settings or editing changed.
- [Liang et al. (2023), author version](https://arxiv.org/abs/2304.02819) report that detectors mistakenly flagged texts by participants who wrote in English as a second language.
- [Miletic and Falk (2026)](https://aclanthology.org/2026.lrec-1.142/) found that texts edited by a large language model (LLM) used more complex words and a narrower range of vocabulary. Yet in a pilot study, twenty experts rated the edited texts clearer and more interesting on average.
- [NIST AI 100-4 (November 2024)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-4.pdf), §§3.2.2.4, 4.2–4.2.2, warns that results may not generalize across settings or languages. Short texts also pose problems for detection. Tests must reflect the conditions of intended use.

<!-- section:source-evidence -->
## What evidence is provided

The source register lists the papers and report summarized above. BWB designed the editorial role described below. These publications did not test that approach.

<!-- section:source-limitations -->
## Limitations

RAID does not establish that every detector is always useless. Liang's reported rates must not be transferred to Russian or Ukrainian. Miletic and Falk's pilot does not establish universal reader preferences. NIST does not certify a universal detector.

<!-- section:bwb-accepts -->
## What BWB accepts

On BWB’s editorial panel, **naturalness-style-reviewer** is an automated agent. It points to specific passages where empty transitions recur, generalizations are vague, contrasts sound formulaic, translations feel too literal or examples fail to convince. It explains what makes the passage hard to read and suggests a specific edit.

Edits must preserve the facts, sources, uncertainty and essential terms. The English, Russian and Ukrainian versions must still mean the same thing. A smoother sentence must never turn a hypothesis into a fact.

BWB’s rule is that **an editorial defect does not establish AI authorship**.

<!-- section:bwb-contested -->
## What remains open

Whether the role improves BWB texts for actual readers remains to be checked. Reviews should compare specific passages and invite reader feedback. An agent's opinion is not a measurement of audience response.

<!-- section:bwb-rejected-or-historical -->
## What is rejected

The role does not assign an “AI percentage,” certify human authorship, or optimize text to evade detectors. It does not treat all AI-associated style as poor writing or add errors to imitate a person.

<!-- section:next-reading -->
## Next reading

Continue with [[scientific-narrative-intelligence-layer-en]] and [[epistemic-status-and-inference-limits-en]].
