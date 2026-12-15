---
title: Multilingual Translation Policy
type: concept
tags: [policy, multilingual, translation, wiki, conventions]
created: 2026-04-26
updated: 2026-12-15
sources: []
lang: en
translation_group: multilingual-translation-policy
semantic_version: 2
reviewed_semantic_version: 2
document_status: active
page_role: research-appendix
claim_status: [project-definition, normative-rule]
claims:
  - id: equal-language-peers
    status: normative-rule
caveat_ids: [translation-does-not-strengthen-claims]
---

# Multilingual Translation Policy

English | [[multilingual-translation-policy-ru|Русский]] | [[multilingual-translation-policy-uk|Українська]]

<!-- section:purpose -->
## Purpose

Every active page in the Before We Build wiki has three equally authoritative versions in English, Russian, and Ukrainian. Keep the meaning, strength of evidence, caveats, examples, and sources the same in all three. A translation must never make a claim sound more certain.

<!-- section:file-naming -->
## File naming

Use symmetric paths:

- `page-en.md`
- `page-ru.md`
- `page-uk.md`

Every filename carries a language suffix. There is no master page without one. If a version is missing, never silently substitute a page in a different language.

<!-- section:metadata -->
## Shared metadata

The three peers share `translation_group`, `semantic_version`,
`document_status`, `page_role`, claim IDs and statuses, caveat IDs, source
IDs, and stable section IDs. Each file declares its own `lang`.

For an active page, `reviewed_semantic_version` must match `semantic_version` in all three files. If the meaning changes, update all three versions together. Until the review is complete, keep the entire group in `draft` and out of Start Here.

<!-- section:links -->
## Links

Internal links normally stay in the reader's language. Cross-language links
are allowed only when the text explicitly compares translations. Old paths
are recorded in `wiki/slug-migrations.json`; redirect stubs are not kept.

<!-- section:review -->
## Semantic review

Automated checks cover structure. A reviewer must compare the claims and their degree of certainty across all three versions. Check that no conclusion appears in only one language. Choose wording that sounds natural in each language, even when that means departing from a literal translation.

Suppose one version says discussing expenses may help two people reach agreement. If another says it will definitely help, the translation has turned a possibility into a promise. Even if all the sections match, that sentence needs a revision.

<!-- section:caveat -->
## Caveat

`translation-does-not-strengthen-claims`: a project hypothesis remains a
hypothesis in every language, even when one language has a more confident
everyday expression available.
