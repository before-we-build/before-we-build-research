---
title: Compatibility Measurement Methods
type: concept
tags: [measurement, psychometrics, research-appendix]
created: 2026-08-30
updated: 2026-12-15
lang: en
translation_group: compatibility-measurement-methods
semantic_version: 1
reviewed_semantic_version: 1
document_status: active
page_role: research-appendix
claim_status: [application-guidance, project-definition]
claims:
  - id: model-form-follows-outcome
    status: application-guidance
  - id: no-usable-bwb-measurement-model
    status: project-definition
caveat_ids: [abstract-methods-only, no-coefficients, validation-before-use]
sources: [AGENTS.md]
---

# Compatibility Measurement Methods

English · [[compatibility-measurement-methods-ru|Русский]] · [[compatibility-measurement-methods-uk|Українська]]

<!-- section:in-90-seconds -->
## In 90 seconds

Which model could answer a particular research question about compatibility? This appendix compares possible approaches. BWB has chosen no formula here and proposes no coefficients, weights, cut-offs or compatibility score for practical use.

<!-- section:definition-and-scope -->
## Model families

- **Descriptive profiles** show each outcome separately.
- **Gate models** set requirements. Good results elsewhere cannot make up for a failure to meet one.
- **Additive models** combine contributions only when there is a reason to allow one to offset another.
- **Interaction models** test whether the effect of one feature depends on another.
- **Longitudinal models** track change, feedback and the time until an event.

What do you want to measure, and what decision will depend on it? Let the answers guide your choice of model, even if another model is easier to use.

<!-- section:shared-example -->
## Shared example

A relocation study could measure factual accuracy and how evenly people share the burden on separate continuous scales. Free consent is a requirement. Giving it a small weight in a sum would let other results offset its absence. That would change the moral meaning of the model and is unacceptable.

<!-- section:observations -->
## Measurement pipeline

- **Define the construct.** Specify what to measure, write indicators and check how well they cover the construct (content validity).
- **Pilot the instrument.** Ask participants how they understood the tasks (a cognitive pilot). Estimate how consistent the results are (reliability). Check which items group together (factor structure) and whether they measure the same thing in the same way across groups (measurement invariance).
- **Validate and calibrate.** Compare results with external criteria. Use separate data to align the model’s predictions with observed outcomes (calibration).
- **Test and monitor.** Test on held-out and external samples. Keep checking for drift and harm.

<!-- section:hypotheses -->
## Statistical questions

Estimate measurement error, base rates, missingness, dependence within pairs, non-linearity, interactions, temporal stability, and calibration. Use cross-validation or preregistered hold-out data and report uncertainty intervals, not only discrimination.

<!-- section:alternatives -->
## Rejection and simplification

Reject or simplify a model when indicators are unreliable, factors are unstable, subgroup comparability fails, a simpler baseline performs similarly, calibration fails, replication fails, or use creates unacceptable harm.

<!-- section:non-inferences -->
## Prohibited shortcuts

- Do not assume precise distances between ordered categories without evidence.
- Do not claim weights are validated because they fit the development sample.
- Do not predict a pair’s outcome from two individual totals alone.
- Do not optimise engagement as a measure of relationship success.
- Never let an average hide a failure to meet a safety requirement.

<!-- section:conversation-questions -->
## Design review questions

- What decision would this model affect?
- Is aggregation meaningful for every included variable?
- Which groups bear false-positive and false-negative costs?
- Can a qualitative profile answer the question more honestly?

<!-- section:researcher-route -->
## Reporting contract

Report provenance, sample, exclusions, missingness, instrument version, reliability, validity, calibration, uncertainty, subgroup performance, replication status, intended use, prohibited use, and known harms.

<!-- section:next-reading -->
## Next reading

Return to [[compatibility-measurement-roadmap-en]] and [[validation-program-en]].
