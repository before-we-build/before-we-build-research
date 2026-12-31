# Log — Before We Build Wiki

Chronological record of wiki activity. Append-only.

## [2026-09-08] feat | Multi-harness universal agent architecture and governance compiler

- Implemented three-tier vendor-agnostic agent architecture decoupling canonical contracts from runtime projections (Google Antigravity, Anthropic Claude Code, OpenAI Codex, OpenCode).
- Added `governance/agent-system/architecture.md` defining capability intersection formula and distinct accountability/delegation/review gates.
- Added `governance/agent-system/schemas/role.schema.json` and canonical contracts for core roles (`agent-improvement-steward`, `source-provenance-auditor`, `empirical-claims-caveats-reviewer`).
- Added canonical governance policies (`epistemic.yaml`, `change-control.yaml`, `review-routing.yaml`).
- Created `scripts/agent_system.py` providing schema validation, projection compilation, CI drift detection, and capability compliance reporting.
- Generated deployment projections across `.agents/agents/`, `.claude/agents/`, `CLAUDE.md`, `.codex/agents/`, and synchronized `.opencode/agents/`.
- Added Codex personal consultant skill (`.agents/skills/codex-personal-consultant/SKILL.md`) and runner (`scripts/consult_codex_personal.py`).
- Updated `AGENTS.md`, `.agent-learning/README.md`, and proposal templates to target canonical entities.

## [2026-09-05] update | Latent Processes in Psychosophy: Operational Synthesis and Analysis Architecture

- **Epistemic & Theoretical Reconceptualization of Psychosophy:**
  - Grounded Psychosophy strictly on the **operational, everyday action scale** (real-time coordination, task execution, decision closing, emotional tone, and somatic conditions), distinguishing it clearly from Temporistics' existential meaning-making scale.
  - Formulated the dual-mode nature of all four aspects (Volition, Logic, Emotion, Physics): each aspect operates in both **Synthesis** (holistic closure, result, monolithic certainty) and **Analysis** (step-by-step verification, processuality, condition testing).
  - Modeled the 4 positions as brain resource allocation and energy budgeting:
    - *1st position:* Analysis is dampened to conserve energy $\to$ confident, monolithic synthesis.
    - *2nd position:* Balanced synthesis and analysis $\to$ flexible dialogic process and co-regulation.
    - *3rd position:* Confident synthesis is blocked $\to$ persistent, anxious micro-analysis (vulnerability to error).
    - *4th position:* Personal processing dampened $\to$ receptive acceptance of external synthesis (restful delegation).
  - Grounded asymmetry in an intentional creationist/design framework of mutual interdependence and co-working (со-работничество, Gen 2:18, 1 Cor 12).
- **Synchronized Triadic Concept & Relation Overhauls:**
  - `wiki/concepts/operational-compatibility-{en,ru,uk}.md`: Bumped to v3; updated latent construct, Kyiv/Lviv life scenarios, observable traces, and dyadic repair mechanisms.
  - `wiki/concepts/psychosophy-functions-{en,ru,uk}.md`: Bumped to v3; expanded from stub to full trilingual exposition of dual-mode aspect operations, position energy damping, creationist design complementarity, and preservation of Afanasyev's historical terminology («Молот», «Река», «Язва», «Пылинка») alongside BWB cognitive reinterpretation.
  - `wiki/concepts/afanasyev-model-{en,ru,uk}.md`: Bumped to v3; updated BWB interpretation to reflect operational synthesis/analysis dynamics and resource budgeting.
  - `wiki/relations/psychosophy-intertype-relations-{en,ru,uk}.md`: Bumped to v2; enriched position-contact principles with synthesis/analysis dynamics (1↔3 monolith vs micro-analysis, 2↔3 calm exploration of doubts, 1↔4 synthesis delivery/reception).
  - `wiki/sources/fitzsimons-finkel-vandellen-transactive-goal-dynamics-2015-{en,ru,uk}.md`: Bumped to v2; calibrated epistemic claims distinguishing TGD's scientific dyadic goal regulation from BWB's heuristic 4-aspect partition.
- **Verification & Quality Checks:**
  - Enhanced sentence-splitter in `scripts/check_scientific_narrative.py` to handle Markdown tables without false run-on sentence penalties.
  - Readability evaluation: `scripts/check_scientific_narrative.py` passed with 100/100 on RU and UK, 88.5/100 on EN; `scripts/check_markdown_readability.py` static checks passed with 8/10 on all modified concept/relation triads.
  - Regenerated `index.md` and `reports/wiki-migration-inventory.json`.
  - Strict CI verification: passed all 70 unit tests (`python3 -m unittest discover -s tests -v`), `validate_wiki.py --strict`, `check_wikilinks.py --strict`, `add_wiki_section_ids.py --check`, and `audit_claim_language.py --strict`.

## [2026-09-05] ingest | Scientific Narrative Intelligence Layer (SNIL) and Latent Process Exposition

- **Multi-Agent System & Methodology Ingestion:**
  - Preserved raw architecture specification at `raw/general/scientific-narrative-intelligence-layer.md`.
  - Preserved empirical popular science longread and audit log at `raw/general/latent-process-narrative-exposition.md`.
  - Added modular operational protocol at `protocols/scientific-narrative-intelligence-layer.md` and updated `protocols/index.md`.
  - Created permanent agent skill definition at `.agents/skills/scientific-narrative/SKILL.md`.
  - Added synchronized triadic source summaries: `wiki/sources/scientific-narrative-intelligence-layer-{en,ru,uk}.md`.
- **Cross-References and Concept Grounding:**
  - Connected `wiki/concepts/latent-process-{en,ru,uk}.md` via Next Reading to the SNIL source summary.
  - Documented dual-machine verification with OpenAI Codex CLI (`codex exec -s read-only`) and 5-persona reader drop-off simulation.
- **Verification & Catalog Regeneration:**
  - Regenerated `index.md` and `reports/wiki-migration-inventory.json`.
  - Strict CI validation: `validate_wiki.py --strict`, `check_wikilinks.py --strict`, `add_wiki_section_ids.py --check`, `audit_claim_language.py --strict`.

## [2026-09-04] ingest | Landmark Empirical Foundations for Multi-Level Co-Regulation

- **Ingestion of Four Landmark Academic Papers with Highest Evidential Strength:**
  - **Butler (2011, PSPR):**
    - Raw source preserved at `raw/general/butler-temporal-interpersonal-emotion-systems-2011.md`.
    - Added isomorphic triadic source summaries: `wiki/sources/butler-temporal-interpersonal-emotion-systems-2011-{en,ru,uk}.md`.
    - Grounded BWB's baseline dynamic paradigm in the Temporal Interpersonal Emotion Systems (TIES) framework, modeling emotional coupling across channels and establishing that synchrony does not inherently indicate health or compatibility.
  - **Rossignac-Milon et al. (2021, JPSP):**
    - Raw source preserved at `raw/general/rossignac-milon-bolger-higgins-merged-minds-2021.md`.
    - Added isomorphic triadic source summaries: `wiki/sources/rossignac-milon-bolger-higgins-merged-minds-2021-{en,ru,uk}.md`.
    - Grounded BWB Level 4 (Tactical Information Modeling / Reconstructed Socionics) in empirical generalized shared reality ("merged minds"), demonstrating that communicative coordination builds shared reality and triggers compensatory repair when threatened.
  - **Fitzsimons, Finkel, & vanDellen (2015, Psych Review):**
    - Raw source preserved at `raw/general/fitzsimons-finkel-vandellen-transactive-goal-dynamics-2015.md`.
    - Added isomorphic triadic source summaries: `wiki/sources/fitzsimons-finkel-vandellen-transactive-goal-dynamics-2015-{en,ru,uk}.md`.
    - Grounded BWB Level 3 (Operational Action Organization / Reconstructed Psychosophy) in Transactive Goal Dynamics (TGD), modeling couples as coupled self-regulating goal systems with interdependent volition, goal allocation, and coordination costs.
  - **Schaner (2015, AEJ: Applied Economics):**
    - Raw source preserved at `raw/general/schaner-intrahousehold-preference-heterogeneity-2015.md`.
    - Added isomorphic triadic source summaries: `wiki/sources/schaner-intrahousehold-preference-heterogeneity-2015-{en,ru,uk}.md`.
    - Grounded BWB Level 2 (Strategic Temporal Coordination / Reconstructed Temporistics) in field-experimental data from couples, proving that mismatch in spouses' intertemporal discount rates causes strategic mistrust, financial hiding, and systemic welfare loss.
- **Cross-References and Resource Map Update:**
  - Updated `wiki/sources/resource-map-{en,ru,uk}.md` Section 4 with entries for Butler (2011), Rossignac-Milon et al. (2021), Fitzsimons et al. (2015), and Schaner (2015).
  - Synchronized `See Also` links in `joel-eastwick-finkel-machine-learning-relationships-2020-{en,ru,uk}.md`.
- **Verification & Catalog Regeneration:**
  - Regenerated `index.md` (now 624 pages, 208 complete triads) and `reports/wiki-migration-inventory.json`.
  - Validated with strict linters (`validate_wiki.py`, `add_wiki_section_ids.py`, `check_wikilinks.py`, `audit_claim_language.py`) and full test suite (55 unit tests passed).

## [2026-09-04] ingest | Guo et al. (2026) and Joel et al. (2020) Empirical Compatibility Sources

- **Ingestion of Dual Landmark Empirical Compatibility Papers:**
  - **Guo et al. (Brain & Behavior, 2026):**
    - Raw source preserved at `raw/general/guo-gong-yang-executive-social-hyperscanning-2026.md`.
    - Added isomorphic triadic source summaries: `wiki/sources/guo-gong-yang-executive-social-hyperscanning-2026-{en,ru,uk}.md`.
    - Documented the *Executive–Social Function Coupling Hypothesis under Stress*, fNIRS hyperscanning evidence of prefrontal activation (dlPFC, IFG), and inter-brain synchrony (IBS) as a neuroimaging analogue for BWB's tactical co-regulation and conversational repair.
  - **Joel, Eastwick, Finkel et al. (PNAS, 2020):**
    - Raw source preserved at `raw/general/joel-eastwick-finkel-machine-learning-relationships-2020.md`.
    - Added isomorphic triadic source summaries: `wiki/sources/joel-eastwick-finkel-machine-learning-relationships-2020-{en,ru,uk}.md`.
    - Documented large-scale machine learning benchmark (43 longitudinal studies, 11,196 couples) proving that individual trait-matching explains ~0% of dyadic satisfaction variance, while relationship-specific dynamic processes explain up to 45%, providing empirical justification for BWB's total rejection of static compatibility scores.
- **Resource Map Synchronization:**
  - Updated `wiki/sources/resource-map-{en,ru,uk}.md` Section 4 with entries for Volkov et al. (2025), Guo et al. (2026), and Joel et al. (2020).
- **Verification & Catalog Regeneration:**
  - Regenerated `index.md` and `reports/wiki-migration-inventory.json`.
  - Validated with strict linters (`validate_wiki.py`, `add_wiki_section_ids.py`, `check_wikilinks.py`, `audit_claim_language.py`) and full test suite (55 unit tests passed).

## [2026-09-04] refactor | Architectural and Logical Repository Restructuring

- **Taxonomic Fundamentum Divisionis & Scope Boundary Enforcement:**
  - Migrated `biblical-compatibility/` into `applications/biblical-compatibility/`, strictly separating the universal BWB core (`wiki/`, `raw/`) from domain-specific and worldview applications. Added `applications/README.md` cataloging active and reserved application tracks (`cognitive-matchmaker`, `career-military`).
  - Updated `wiki/concepts/adequate-compromise-{en,ru,uk}.md` source links to `applications/biblical-compatibility/themes/boundaries-and-distance.md`.
- **Homogeneity and Decomposition of Working Documents (`docs/` and `instruments/`):**
  - Eliminated singleton root folder `instruments/` by migrating `instruments/pilot-question-bank.md` to `research/instruments/pilot-question-bank.md`.
  - Decomposed heterogeneous `docs/` folder into structured, typed directories:
    - `research/case-studies/`: Public-figure decontaminated case analyses (`detailed-typology-*.md`).
    - `research/outreach/`: Academic partnership and researcher outreach packages (`outreach-*.md`, `researcher-evidence-packet.md`, `researcher-outreach-readiness.md`).
    - `governance/`: Normative review gates and policy boundaries (`ethics-legal-typology-public-figures.md`, `governance/README.md`).
  - Updated internal relative links in case studies to point to `governance/ethics-legal-typology-public-figures.md`.
  - Updated `scripts/check_markdown_readability.py` benchmark document paths to `research/case-studies/`.
- **Disambiguation of Protocols vs Agent Skills:**
  - Renamed root `skills/` to `protocols/` to represent universal, platform-independent methodological protocols for researchers and reasoning agents.
  - Preserved `.opencode/skills/` as runtime-specific tool execution prompts for autonomous OpenCode agents.
  - Codified the distinction in `.agent-learning/skill-generation-policy.md` and updated `protocols/index.md`.
  - Updated `wiki/concepts/canonical-typology-registry-{en,ru,uk}.md` source links to `protocols/public-figure-typologist.md`.
- **Codification of Multi-Language Localization Policy in `AGENTS.md` and `README.md`:**
  - Established formal policy: `wiki/` remains strictly triadic (EN/RU/UK isomorphic peers), `raw/` preserves original provenance, `applications/` are culturally and community localized (e.g. Ukrainian for biblical compatibility), and `research/protocols/` use working context language.
- **CI & Verification Hardening:**
  - Updated `scripts/validate_wiki.py`, `scripts/check_wikilinks.py`, `scripts/audit_claim_language.py`, and `scripts/migrate_wiki_language_paths.py` with the new root directory paths.
  - Regenerated `index.md` and `reports/wiki-migration-inventory.json`.
  - Verified with full test suite: all 55 tests and strict checks passed with zero diagnostics.

## [2026-09-05] fix | Validate generated wiki navigation before deployment

- **Relative Navigation:** Fixed generated wikilinks and language-switcher URLs
  so pages nested under concepts, entities, relations, and sources resolve from
  the wiki root instead of from the current subdirectory.
- **Current Entrypoints:** Replaced three stale generated-site routes with the
  active four-level architecture, Temporistics model, and Psychosophy functions
  pages.
- **Deployment Guard:** Added a generated-HTML reference checker, unit coverage,
  and a blocking GitHub Actions step before the website repository is updated.
- **Local SNIL Skill:** Adapted the existing repository-local
  `scientific-narrative` skill to the available collaboration runtime through
  the governed log, proposal, request-changes review, and final approval. The
  skill now documents source provenance, intentional numerical-gate deviations,
  the five BWB inference levels, and optional adjacent protocols.

## [2026-09-05] docs | Rebuild the compatibility history with the SNIL reader route

- **Narrative Architecture:** Reordered the active EN/RU/UK history triad around
  one concrete eight-week relocation decision, six distinct problem families,
  and six parallel historical lines written as question, contribution, and
  boundary rather than a dense chronology table.
- **Plain-Language Bridge:** Explained target outcomes, stable allocation,
  homogamy, actor-partner models, the interpersonal circumplex, latent processes,
  and the four BWB levels only after giving each term an observable referent.
- **Epistemic Corrections:** Removed universal and frequency claims unsupported
  by the source ledger, separated the 2017 and 2020 machine-learning results,
  marked LLM conversation support as a proposed application, and stated that the
  BWB synthesis is a project hypothesis rather than a historical validation.
- **Safety Route:** Moved freely given consent and safety into the opening reader
  path, added a direct right-to-refuse question, and retained the warning that
  joint assessment may be unsafe under coercive control.
- **Multilingual Contract:** Raised the synchronized semantic and reviewed
  versions to 2 and added matching section IDs for all new EN/RU/UK subsections.
- **SNIL Collegium:** The final model-based review passed the reader journey and
  all four epistemic veto checks; clarity rose from 5.5 to 8.4, conceptual
  understanding from 6.5 to 9.0, momentum from 4.5 to 8.1, and cognitive-load
  management from 4.0 to 7.8. These are editorial model scores, not reader
  analytics.
- **Validation:** 74 unit tests passed; strict wiki schema, synchronized section
  IDs, wikilinks, claim-language audit, generated index and inventory freshness,
  static readability for all three languages, agent lint, the strict
  scientific-narrative gate, skill validation, and `git diff --check` all
  passed.

## [2026-09-05] feat | Add a History of Attempts to Solve Human Compatibility

- **New Active Triad (EN, RU, UK):** Added
  `wiki/concepts/human-compatibility-history-{en,ru,uk}.md`, a question-led
  chronology spanning customary, legal, ethical, classificatory, psychometric,
  dyadic, therapeutic, allocation, platform, machine-learning, and AI attempts.
- **Problem Separation:** Distinguished eligibility, description, selection,
  prediction, formation and repair, and governance and safety; kept introductions,
  attraction, persistence, satisfaction, performance, and safety as different
  outcomes.
- **Historical Guardrails:** Treated the record as non-linear and
  cross-culturally incomplete, described eugenics and coercive classification as
  rejected anti-models, and added a distinct 1979–present safety branch for
  violence, coercive control, and clinical response.
- **Evidence Ledger:** Added
  `raw/general/human-compatibility-history-source-ledger.md` with 45
  source-by-source entries, stated support boundaries, source-quality notes, and
  open research gaps.
- **BWB Integration:** Linked the history from the four-level architecture triad
  and preserved the exact latent-process mappings and universal-core versus
  application boundary.
- **Generated Artifacts:** Regenerated `index.md` and
  `reports/wiki-migration-inventory.json`.
- **Validation:** 55 unit tests passed; strict wiki schema, synchronized section
  IDs, wikilinks, claim-language audit, index/inventory freshness, agent lint,
  and `git diff --check` all passed cleanly.

## [2026-09-04] feat | Add Temporistics Future Positional Modes and Technology Attitudes Hypothesis

- **Techno-Enthusiasm & Techno-Skepticism across Future Positions:** Articulated a structured research hypothesis connecting the positional modes of the Future ($F$) aspect in Temporistics with baseline attitudes toward technological innovation, progress, and automation:
  - *Position 1 (1F / Captain):* **Projective techno-enthusiasm** (Novelty Seeking / BAS) — viewing technology as an active lever to actualize ambitious foresight, project will, and overcome environmental bottlenecks.
  - *Position 4 (4F / Passenger):* **Delegating techno-optimism** (Low Reactivity / External Frame) — trusting external automation and systemic technological inertia, relieving the cognitive burden of forward planning.
  - *Position 2 (2F / Steersman):* **Instrumental techno-skepticism** (Reward Dependence / Plasticity) — treating technology as situational, bounded tools requiring perpetual human calibration and adaptive course correction.
  - *Position 3 (3F / Stowaway):* **Existential techno-skepticism and risk auditing** (Harm Avoidance / BIS) — heightened vigilance regarding uncontained systemic failure modes, runaway dynamics, dehumanization, and displacement of human agency.
- **Epistemological Guardrails & Non-Inferences:** Explicitly established boundaries separating strategic temporal processing from foundational value-moral ethics, tactical information operations ($Te$), operational agency ($1V/3V$), and confounding variables (domain mastery, generational cohort, trait neuroticism).
- **New Triad (EN, RU, UK):**
  - `wiki/concepts/temporistics-future-technology-attitudes-{en,ru,uk}.md`: Created complete explanation pages conforming to the Central Page Contract.
- **Updated Triads (EN, RU, UK):**
  - `wiki/entities/captain-kapitan-{en,ru,uk}.md`: Added projective techno-enthusiasm note and wikilink.
  - `wiki/entities/stewersman-rulevoi-{en,ru,uk}.md`: Added instrumental techno-skepticism note and wikilink.
  - `wiki/entities/stowaway-bezbiletnik-{en,ru,uk}.md`: Added existential techno-skepticism and risk-auditing note and wikilink.
  - `wiki/entities/passenger-passazhir-{en,ru,uk}.md`: Added delegating techno-optimism note and wikilink.
  - `wiki/concepts/temporistics-cognitive-resource-routing-creation-model-{en,ru,uk}.md`: Added cross-reference to the new concept.
- **Validation:** 55 unit tests passed, strict wiki quality, section ID synchronizer, wikilink validator, claim audit, and updated index/inventory passed cleanly.

## [2026-09-03] feat | Integrate Cloninger TCI and Gray RST with Temporistics Positional Modes and Aspects

- **Positional Modes & Biopsychological Motivational Axes:** Integrated psychobiological models of temperament and motivation (Cloninger TCI, Gray/McNaughton RST) with the four-position architecture of Temporistics and Psychosophy:
  - *Position 1 (Target / Dominant):* Mapped to autonomous exploratory drive, initiative, and appetitive motivation (**Novelty Seeking [NS]** / **BAS**), where the aspect defines the domain of exploration (1N — immediate moment, 1F — future trajectories, 1P — origins and history, 1E — overarching meaning).
  - *Position 2 (Creative / Dialogical):* Mapped to social plasticity, process orientation, and collaboration (**Reward Dependence [RD]**).
  - *Position 3 (Vulnerable / Painful):* Mapped to hypervigilance toward errors, conflict monitoring, and behavioral inhibition (**Harm Avoidance [HA]** / **BIS**).
  - *Position 4 (Low-priority):* Mapped to resource conservation and low error sensitivity.
- **De-reification and Epistemological Safeguards:** Articulated the fundamental categorical distinction between dispositional temperament traits (continuous biological reactivities) and positional cognitive-existential modes (strategic resource allocation in time), strictly guarding against monoaminergic/neurochemical reductionism.
- **Updated Triads (EN, RU, UK):**
  - `wiki/concepts/temporistics-cognitive-resource-routing-creation-model-{en,ru,uk}.md`: Added `biopsychological-motivational-parallels` section with comparative matrix.
  - `wiki/sources/big-five-alternatives-{en,ru,uk}.md`: Expanded Cloninger TCI (NS, HA, RD, P; SD, C, ST) and documented positional relevance.
  - `wiki/entities/temporistics-overview-{en,ru,uk}.md`: Added positional motivational analogies to position structure.
  - `wiki/concepts/temporal-aspects-{en,ru,uk}.md`: Disambiguated cognitive aspect domains ($P, N, F, E$) from temperament traits.
  - `wiki/entities/host-khozyain-{en,ru,uk}.md`: Added verification questions distinguishing 1N from trait Novelty Seeking.
- **Validation:** 55 unit tests passed cleanly, strict wiki quality, section ID sync, wikilink check, claim audit, and index/inventory verification passed.

## [2026-09-02] feat | Add AGY-Powered Markdown Readability & Golden Profile Manifestation Evaluator

- **Readability & Life-Examples Evaluator:** Created `scripts/check_markdown_readability.py` and unit test suite `tests/test_markdown_readability.py` utilizing the Antigravity CLI (`agy`) and static structural analysis.
- **Git & CI Integration:** Added support for evaluating staged (`--git-staged`), modified (`--git-modified`), uncommitted (`--git-all`), or custom markdown files, returning actionable structured JSON or terminal reports.
- **Golden Profile Benchmark Registry:** Embedded ground-truth benchmark cases from `docs/detailed-typology-*.md` (Yury Dud, Alisher Morgenshtern, Valerii Zaluzhnyi, Svitlana Tarabarova, Volodymyr Zelenskyi, Composite DevOps SLI+ELVF+VPNB) to verify and suggest real-world behavioral manifestations of latent processes.
- **CLI Query Support:** Added `--show-golden [query]` for instant retrieval of real-life case manifestations by aspect, position, or person name.
- **Validation:** 55 unit tests passed cleanly, strict wiki quality and agent linter checks verified.

## [2026-09-02] feat | Ground Temporistics Cognitive Thinking Processes in Peer-Reviewed Academic Literature

- **Academic Grounding of Temporal Cognition:** Added authoritative peer-reviewed citations (with DOI and PubMed identifiers) for the four temporal thinking processes and trait time perspective:
  - **Past ($P$):** Causal modeling (*Pearl 2009*) and counterfactual simulation (*Byrne 2016*).
  - **Present ($N$):** Situation awareness (*Endsley 1995*) and situated actions (*Suchman 1987*).
  - **Future ($F$):** Episodic future thinking / memory prospection (*Schacter et al. 2012*) and navigational prospection (*Seligman et al. 2013*).
  - **Eternity ($E$):** Integrative meaning-making model (*Park 2010*), teleological cognition (*Kelemen 2012*), and narrative identity (*McAdams 2001*).
  - **Trait Time Perspective:** Multidimensional continuous metric (*Zimbardo & Boyd 1999 ZTPI*).
- **Updated Triads & Source Evidence:**
  - `wiki/concepts/temporal-aspects-{en,ru,uk}.md`: Added `academic-foundations` section with literature references.
  - `wiki/sources/neural-correlates-analysis-synthesis-2026-{en,ru,uk}.md`: Expanded Evidence Ledger with Situation Awareness, Meaning-Making / Teleology, and ZTPI rows.
- **Validation:** 41 unit tests, strict wiki validation, section ID sync, wikilink check, and index/inventory generation passed cleanly.

## [2026-09-02] refactor | Formalize Cognitive Thinking Processes in Temporistics & Past vs Eternity Distinction

- **Cognitive Thinking Processes Formalization:** Grounded all 4 Temporistics aspects in specific cognitive thinking processes:
  - **Past ($P$):** Causal reasoning / analysis (*причинно-следственное мышление*) — analyzing causes, chronology, origins, and lessons from precedents («Почему?»).
  - **Present ($N$):** Situational-experiential reasoning (*ситуативно-актуальное мышление*) — immediate contact with the moment, evaluating present resources and conditions («Что сейчас?»).
  - **Future ($F$):** Scenario-probabilistic reasoning (*сценарно-прогностическое мышление*) — modeling probabilistic trajectories and alternative paths («Куда?»).
  - **Eternity ($E$):** Meaning-making and sense-making processes (*процесс смыслообразования и осмысления*) — teleology, overarching value frames, enduring principles, and purpose («Зачем и ради чего?»).
- **Past vs Eternity Disambiguation:** Added dedicated comparative section explicitly separating retrospective causal reasoning ($P$) from teleological meaning-making ($E$) to eliminate historical conflations.
- **Updated Triads:**
  - `wiki/concepts/temporal-aspects-{en,ru,uk}.md`
  - `wiki/concepts/temporistics-model-{en,ru,uk}.md`
  - `wiki/concepts/temporistics-cognitive-resource-routing-creation-model-{en,ru,uk}.md`
  - `wiki/entities/temporistics-overview-{en,ru,uk}.md`
  - `wiki/concepts/typology-disambiguation-guide-{en,ru,uk}.md`
  - `wiki/glossary-core-{en,ru,uk}.md`

## [2026-09-02] refactor | Add смыслообразование / meaning-making construct to Temporistics Eternity

- **Eternity Aspect Conceptual Refinement:** Explicitly integrated the term **«смыслообразование»** (EN: *meaning-making*, UK: *смислотворення*) into the definition, operational construct, and wishes guidelines for the Eternity ($E$) aspect in Temporistics.
- **Updated Triads:**
  - `wiki/concepts/temporal-aspects-{en,ru,uk}.md`
  - `wiki/concepts/temporistics-model-{en,ru,uk}.md`
  - `wiki/entities/temporistics-overview-{en,ru,uk}.md`
  - `wiki/concepts/temporistics-test-specification-{en,ru,uk}.md`
- **Validation:** All 41 unit tests and strict wiki checks passed cleanly.

## [2026-09-02] refactor | Decouple Peirce epistemic inference modes from Psychosophy operational level

- **Operational vs Strategic Level Disambiguation:** Removed deduction, induction, and abduction labels from Psychosophy breakdowns in `docs/detailed-typology-dud.md` and `docs/detailed-typology-morgenshtern.md`, restoring clean theoretical boundaries:
  - *Strategic Level (Temporistics):* Retains Peirce epistemic inference modes (deduction, induction, abduction) for structuring temporal/existential experience.
  - *Operational Level (Psychosophy):* Restored to latent processes of analysis and synthesis in action organization (dominant monologue, adaptive dialogue, vulnerable hyper-process, delegated compliance).
- **Benchmark Sync:** Harmonized operational position properties across `auto-typologist-research/benchmarks/golden_profiles.json` and updated decontamination rules in `auto-typologist-research/README.md`.

## [2026-09-02] profile | Alisher Morgenshtern Multi-Level Research Profile

- **Public-Figure Research Record:** Created `docs/detailed-typology-morgenshtern.md` documenting multi-level research hypotheses for Alisher Morgenshtern under strict BWB decontamination and ethical standards:
  - *Level 1 (Value-Moral):* Individualistic autonomy, hedonism, social boundary transgression, public philanthropy.
  - *Level 2 (Temporistics):* **НВПБ** («Серый Кардинал», Лазутчики — 1N «Хозяин» [Deduction], 2E «Философ» [Abduction], 3P «Критик» [Induction], 4F «Пассажир» [Delegated Deduction]).
  - *Level 3 (Psychosophy):* **ФЭВЛ** («Дюма», 2nd sexta — 1F [Deduction], 2E [Abduction], 3V [Induction], 4L [Delegated Deduction]).
  - *Level 4 (Socionics):* **СЭЭ** («Наполеон» / «Политик», Gamma quadra — 1Se 4D, 2Fi 3D, 3Ne 2D, 4Ti 1D, 5Ni 1D, 6Te 2D, 7Si 3D, 8Fe 4D).
- **Ethics & Decontamination Protocol:** Decontaminated stage persona / shock-value marketing from cognitive baselines; isolated 3V status hypercompensation and verified falsification criteria.
- **Benchmark Sync:** Registered ground truth profile in `auto-typologist-research/benchmarks/golden_profiles.json`.

## [2026-09-02] profile | Yury Dud Multi-Level Research Profile & Transcript Ingestion

- **Public-Figure Research Record:** Created `docs/detailed-typology-dud.md` documenting multi-level research hypotheses for Yury Dud under strict BWB decontamination and ethical standards:
  - *Level 1 (Value-Moral):* Humanistic values, freedom of expression, personal accountability, anti-authoritarian stance, journalistic independence.
  - *Level 2 (Temporistics):* **НПБВ** («Звезда», Старожилы — 1N «Хозяин» [Deduction], 2P «Летописец» [Abduction], 3F «Безбилетник» [Induction], 4E «Ученик» [Delegated Deduction]).
  - *Level 3 (Psychosophy):* **ФВЛЭ** («Гёте», 1st sexta — 1F [Deduction], 2V [Abduction], 3L [Induction], 4E [Delegated Deduction]).
  - *Level 4 (Socionics):* **ЛИЭ** («Джек Лондон» / LIE, Gamma quadra — 1Te 4D, 2Ni 3D, 3Fe 2D, 4Si 1D, 5Fi 1D, 6Se 2D, 7Ti 3D, 8Ne 4D).
- **Ethics & Decontamination Protocol:** Integrated Goldwater-rule-style restraint, isolated journalistic interviewer role adaptation and team production from latent baseline traits, and documented falsification criteria.
- **Transcript Ingestion & Reorganization:** Relocated root transcript `morgenshtern_vdud_2026_transcript.md` into `raw/transcripts/morgenshtern_vdud_2026_transcript.md` and synced with `auto-typologist-research/benchmarks/transcripts/`.
- **Benchmark Sync:** Registered ground truth profile in `auto-typologist-research/benchmarks/golden_profiles.json`.

## [2026-09-02] research | Causal Reasoning, Counterfactual Simulation, and Past Aspect Integration

Integrated peer-reviewed cognitive neuroscience research on causal reasoning (Causal Cognition, Bayes Nets), counterfactual thinking, and episodic memory traces into the BWB knowledge base, explicitly mapping them to the strategic level and Temporistics Past ($P$) aspect:
- **Academic sources added:** Sloman & Lagnado (2015, *Annual Review of Psychology*), De Brigard (2014, *Synthese*), Schacter & Addis (2007).
- **Core neural dynamics:** Documented that causal inference emerges from dynamic interplay between the Frontoparietal Network (FPN: rule-based deduction, constraint checking) and Default Mode / Hippocampal Network (DMN/MTL: retrieving episodic memory traces, mental time travel, counterfactual simulation).
- **Temporistics Past ($P$) Aspect Refinement:** Explicitly articulated the role of the Past aspect in retrospective causal analysis (etiology, genesis, origin attribution, and precedent-based counterfactual evaluation).
- **Updated triads:**
  - `wiki/sources/neural-correlates-analysis-synthesis-2026-{en,ru,uk}.md`
  - `wiki/concepts/neural-correlates-analysis-synthesis-{en,ru,uk}.md`
  - `wiki/entities/temporistics-overview-{en,ru,uk}.md`
  - `wiki/concepts/strategic-compatibility-{en,ru,uk}.md`
- **Validation:** All 41 unit tests and strict wiki linters passed (`validate_wiki.py`, `add_wiki_section_ids.py`, `check_wikilinks.py`, `audit_claim_language.py`, `generate_wiki_index.py`, `generate_wiki_inventory.py`).

## [2026-08-27] profile | Svitlana Tarabarova & Valerii Zaluzhnyi Multi-Agent Decontamination

Refactored and decontaminated the public figure typological profiles in `docs/detailed-typology-tarabarova.md` and `docs/detailed-typology-zaluzhnyi.md`:
- **Audited & Fixed Socionics Model A:** Replaced flawed 4-line stacks with full canonical 8-function Model A (for IEE: Leading $Ne$, Creative $Fi$, Role $Se$, PoLR $Ti$, Suggestive $Si$, Mobilizing $Te$, Ignoring $Ni$, Demonstrative $Fe$; for SLE: Leading $Se$, Creative $Ti$, Role $Ne$, PoLR $Fi$, Suggestive $Ni$, Mobilizing $Fe$, Ignoring $Si$, Demonstrative $Te$).
- **Integrated Peirce Epistemic Matrix & Afanasyev Dichotomies:** Replaced erroneous socionic labels in Psychosophy and Temporistics with Deduction (1/4), Abduction (2), Induction (3) across ЭВФЛ («Пастернак»), ФВЛЭ («Гёте»), and БНПВ («Колонист»).
- **Eliminated Barnum Effect:** Grounded arguments in verifiable behavioral choices (real estate debt crisis in Dmytrivka for 3Ф, non-coercive leadership for 2В, 2014 war-anticipation songs for 1Б).
- **Passed SSOT Validation:** Verified adherence to canonical registry via `scripts/validate_typology_profile.py`.

## [2026-08-27] governance | Canonical Typology Registry & Pseudonym Hardening

Hardened the multi-agent typing pipeline against pseudonym drift and permutation hallucinations:
- **Observed issue:** Subagents and synthesizers misattributed canonical pseudonyms (e.g. `ФВЛЭ` as `«Эпикур»` instead of `«Гёте»`; `БНПВ` as `«Первопроходец» / «Пионер»` instead of `«Колонист»`).
- **Corrective implementation:**
  - Created single source of truth (SSOT): `wiki/concepts/canonical-typology-registry.md`.
  - Added deterministic Python validator: `scripts/validate_typology_profile.py`.
  - Updated `skills/public-figure-typologist.md` with full SSOT lookup tables for Psychosophy (24), Temporistics (24), and Socionics (16), strict nomenclature rules, and mandatory Adversarial Auditor cross-check steps.
  - Recorded governance loop artifacts in `.agent-learning/logs/`, `.agent-learning/proposals/`, and `.agent-learning/reviews/`.


## [2026-08-26] concept | Reconceptualization of Typologies (Переосмысление типологий)

Formally articulated and integrated the foundational project principle that Before We Build is a fundamental reconceptualization of Socionics, Psychosophy, and Temporistics:
- **Authors & Historical Roots:** Socionics (Aushra Augustinaviciute), Psychosophy (Alexander Afanasyev), Temporistics (Alexander Latyshev & Nika Sherman).
- **Core Reconceptualization Shifts:**
  - *Static labels to latent processes:* Moving away from deterministic badges and fatalistic personality labels toward heuristic structural models of latent processes (information modeling, action/resource synthesis-analysis, temporal/existential structuring).
  - *Intertype determinism to interaction dynamics:* Relational patterns reframed as maps of cognitive friction and synergy points rather than deterministic outcomes.
  - *Subordination to Value-Moral foundation:* Typologies explicitly stripped of moral-arbitration authority; they do not measure love, fidelity, safety, maturity, or spiritual repentance.
  - *Disambiguation of cross-system constructs:* Resolving false equivalences (e.g. Volition $\neq$ Se, Emotion $\neq$ Fe/Fi, Future $\neq$ Ni).
- **New & Updated Files:**
  - Created `wiki/concepts/typology-reconceptualization-ru.md`.
  - Updated `wiki/concepts/main-idea-ru.md`, `wiki/concepts/main-idea.md`, `wiki/concepts/main-idea-uk.md`.
  - Updated `README.md`, `AGENTS.md`, and `index.md`.

## [2026-08-26] architecture | Decommissioning and removal of agent-based social simulation

Purged all concepts, skills, source interpretations, and agent roles related to multi-agent interpersonal simulation and synthetic social dynamics:
- **Rationale:** Simulating human interpersonal dynamics and romantic/team compatibility through multi-agent LLM systems was recognized as unrealistic with current AI models and unsuitable for relationship discernment.
- **Removed files:**
  - Deleted simulation concepts and skills: `wiki/concepts/typed-society-simulator.md`, `wiki/concepts/agentic-skills-hang-the-dj.md`, `wiki/sources/hang-the-dj-simulation-compatibility.md`, `.opencode/agents/interaction-simulator.md`, `skills/simulation-runner.md`, `skills/persona-cloner.md`, `skills/global-workspace.md`, `skills/observer-agent.md`, `skills/choice-tracker.md`, `skills/reward-model.md`, `skills/compatibility-scorer.md`, `skills/adversarial-designer.md`, `skills/memory-persister.md`, `skills/persona-generator.md`, `skills/persona-validator.md`, `skills/explanation-generator.md`.
- **Updated core docs and index:**
  - `AGENTS.md`, `README.md`, `index.md`, `biblical-compatibility/repository-map.md`.
  - Rebuilt `skills/index.md` focusing strictly on research translation, academic outreach, and typological analysis.
  - Updated `wiki/concepts/cross-typology-mapping-framework.md`, `wiki/concepts/before-we-build-vs-big-five.md`, `wiki/concepts/temporistics-cognitive-resource-routing-creation-model-uk.md`, `wiki/concepts/project-positioning.md`, `wiki/concepts/psychology-of-everything.md`, `wiki/concepts/sociological-compatibility-analogues.md`, `wiki/concepts/neuroscience-compatibility-bridges.md`, `wiki/sources/volkov-voloskova-gladkikh-multilevel-compatibility-2025.md`, `wiki/sources/common-projects.md`, `wiki/sources/ai-experiment-participants.md`, `wiki/sources/llm-psychological-simulators-methodology.md`.
  - Updated agent definitions in `.opencode/ORGANIZATION.md`, `.opencode/agents/master-orchestrator.md`, `.opencode/agents/compatibility-calculator.md`, `.opencode/agents/sociology-researcher.md`, `.opencode/agents/type-explain.md`, `.opencode/agents/neuroscience-researcher.md`.
  - Updated outreach packets in `docs/researcher-evidence-packet.md`, `docs/researcher-outreach-readiness.md`, `docs/outreach-gregory-serapio-garcia.md`.
- **Refocused core:** The project exclusively focuses on its 4-level compatibility architecture (Value-Moral foundation, Strategic Temporistics, Operational Psychosophy, Tactical Socionics), human reflection and conversation mapping, and empirical questionnaire/survey validation against real human data.

## [2026-08-25] concept | Michelangelo Phenomenon (Феномен Микеланджело)

Added `wiki/concepts/michelangelo-phenomenon.md` and `wiki/concepts/michelangelo-phenomenon-ru.md` documenting the empirical social-psychological model of partner sculpting and ideal-self affirmation:
- **Academic references:** Grounded in Drigotas, Rusbult, Wieselquist, & Whitton (1999), Rusbult, Finkel, & Kumashiro (2009), and Higgins' Self-Discrepancy Theory (1987).
- **Core causal sequence:** Target's Ideal Self $\rightarrow$ Partner Perceptual Affirmation $\rightarrow$ Partner Behavioral Affirmation $\rightarrow$ Movement Toward Ideal Self $\rightarrow$ Relational & Individual Well-Being.
- **Differential typology:** Contrasts Michelangelo sculpting (sculpting toward the target's own ideal) with the Pygmalion phenomenon (imposing partner's preferences), partner disaffirmation (neglect/indifference), and counter-sculpting (degradation/sabotage); disambiguates from Swann's Self-Verification and naive Self-Enhancement.
- **Four-level framework integration:**
  - *Value-moral foundation:* Respect for the partner's unique calling, agency, and human dignity; rejection of Pygmalion manipulation.
  - *Strategic level (Temporistics):* Affirmation of Future aspect trajectories and long-term telos without temporal dissonance.
  - *Operational level (Psychosophy):* Nurturing and healing vulnerable 3rd functions through 2nd function process dialogue; restraining 1st function despotism.
  - *Tactical level (Socionics):* Cognitive complementation and metabolic relief on weak/unconscious functions to free energy for Ego-block mastery.
- **Cross-references & catalog:** Updated `wiki/concepts/sociological-compatibility-analogues.md` under the Interdependence / Rusbult section and registered both pages in `index.md`.

## [2026-08-21] relation | Cognitive Complexity and Intelligence-Level Relations

Added `wiki/relations/cognitive-complexity-relations.md` and `wiki/relations/cognitive-complexity-relations-ru.md` documenting relational dynamics emerging from matches and discrepancies in general intelligence ($g$-factor/IQ) and hierarchical cognitive complexity:
- **Academic references:** Grounded in Leta Hollingworth (1926, 1942) and Dean Keith Simonton's (1985, 1994) Communication Range Hypothesis, Elliott Jaques' (1989, 1996) Stratified Systems Theory (SST) & Time-Span of Discretion, Michael Commons' (1998, 2008) Model of Hierarchical Complexity (MHC), and Robert Kegan (1982, 1994) / Susanne Cook-Greuter (1999) Constructive-Developmental Theory.
- **Relational matrix:** Formulates 4 relation classes across cognitive gaps ($\Delta$): Peer Resonance ($\Delta \approx 0$), Developmental Scaffolding ($\Delta = 1$), Paternalistic Disconnect ($\Delta \ge 2$), and Redundant Parity Friction ($\Delta = 0$ in asymmetric command roles).
- **Asymmetric insight principle:** Formalizes top-down modeling vs bottom-up reductive interpretation ($\text{Insight}(A \rightarrow B) \neq \text{Insight}(B \rightarrow A)$).
- **Cross-typology interaction:** Analyzes how cognitive complexity gaps distort Socionics Duality, Psychosophy Logic/Volition dialogue (e.g., 2L vs 3L), and separates Temporistics Future aspect from Jaques' operational Time-Span of Discretion.
- **Construct boundaries:** Strict safeguards against moral worth or typological reduction inferences. Updated `index.md`.

## [2026-08-18] source | Academic multilevel compatibility research (Volkov, Voloskova, Gladkikh 2025)

Added academic source page `wiki/sources/volkov-voloskova-gladkikh-multilevel-compatibility-2025.md` analyzing the peer-reviewed publication:
- **Title:** «Влияние психологической совместимости членов профессиональной группы на социально-психологический климат коллектива» (Волков А. А., Волоскова Н. Н., Гладких М. А. // *Гуманизация образования*, 2025, № 4, с. 39–55, PDF с. 41).
- **Key claim:** «Согласно материалам исследования, психологическая совместимость — это многоуровневое явление».
- **Theoretical alignment:** Provides academic validation from social and organizational psychology for the foundational architectural premise of Before We Build — compatibility cannot be collapsed into a single metric and operates across distinct levels (socio-psychological/value-normative, action/operational, and psychophysiological/tactical) through similarity (similarity principle for values) and complementarity (complementarity principle for action and operational styles).
- **Integration:** Updated `raw/general/existing-validation-research.md`, `wiki/sources/resource-map-ru.md`, `wiki/sources/resource-map.md`, `wiki/concepts/four-level-compatibility-architecture.md`, `wiki/concepts/four-level-compatibility-architecture-ru.md`, and `index.md`. Verified wikilink integrity with `scripts/check_wikilinks.py`.


## [2026-08-04] community-research | Total Typology Community Research & Ingestion Infrastructure

Created the research and ingestion pipeline for online typology communities across Socionics, Psychosophy, and Temporistics:
- `scripts/discover_community_targets.py`: Catalog & CDX auditor for legacy/active community portals (`temporistics.ru`, `socionik.com`, `idealist.ru`, `24types.ru`, `socioforum.su`, `systema-socionicas.org`).
- `scripts/fetch_wayback_community.py`: Wayback Machine CDX snapshot extractor saving raw JSON metadata and extracted Markdown dumps into `raw/<typology>/community-sources/`.
- `scripts/parse_and_classify_insights.py`: Insight parser and epistemological provenance classifier mapping community findings to the 4-level compatibility model (`tactical`, `operational`, `strategic`, `value-moral`) and generating wiki source synthesis pages (`wiki/sources/community-socionics-idealist-ru.md`).
- Established proxy/VPN bypass strategy and verified link integrity via `scripts/check_wikilinks.py`.

## [2026-07-28] concept | Комбинаторика составных интертипных отношений

Added `wiki/concepts/composite-intertype-combinatorics-ru.md`, a Russian research-layer calculation separating 9 216 three-system composite profiles (`16 × 24 × 24`), 84 934 656 directed profile relations, and 42 471 936 undirected profile pairs including equal profiles. The page distinguishes type profiles from relation signatures and canonical labels, explains why unordered pairs are divided by two, records the 8 064 simplification when 14 Socionics canonical labels are used, and states strict limits: this is a combinatorial model space rather than a validated catalogue of compatibility outcomes. Updated `index.md`.

## [2026-07-27] market research | Mosaic competitor watch

Added `wiki/sources/competitor-mosaic-relationship-intelligence-ru.md` as a dated Russian competitor-watch card. It distinguishes MosaicChats as a potential AI relationship-intelligence competitor, Mosaic Cultural Compass for Couples as an adjacent conversation product, and Mosaic Personality Tasks as an adjacent psychometric product and naming conflict. The note records product overlap, key differences from Before We Build, privacy and non-user-consent questions around uploaded conversations, monitoring signals, and the decision not to use `Mosaic` as a primary marketing name without separate legal review. Linked the card from `wiki/sources/common-projects.md` and added it to `index.md`.

## [2026-08-18] maintenance | Wiki lint and cross-reference fix

Performed full repository linting across 630 markdown documents:
- Validated YAML frontmatter across all `wiki/` pages.
- Verified canonical question bank JSON structure in `instruments/pilot-question-bank.md`.
- Updated `index.md` linking `[[project-main-goal]]` instead of outdated `[[project-requirements]]`.
- Corrected concept references in `AGENTS.md` (`[[latent-process]]`).
- Removed leftover git conflict artifact in `log.md`.

## [2026-07-05] research | Сравнение христианских моделей духовной зрелости

Added `wiki/concepts/spiritual-maturity-models-comparison-ru.md`, a Russian research synthesis comparing biblical and Christian models of spiritual maturity with the current 4-position Before We Build spiritual-foundation scheme. The page covers Hebrews 5, 1 Corinthians 3, 1 John 2, Ephesians 4, Galatians 5, 2 Peter 1, Jim Putman / Discipleship.org's five stages of disciple growth, Dallas Willard's spiritual formation as heart/will transformation toward Christlike action and love, GotQuestions' popular evangelical maturity summary, the classic purgative/illuminative/unitive model, and Fowler's developmental faith stages as a non-normative psychological background. Updated `wiki/concepts/spiritual-foundation-levels-ru.md` with safer names (`вне общего основания`, `порог / внешняя форма`, `путь ученика`, `плодоносящая укоренённость`) and linked the comparison from `index.md`.

## [2026-07-05] concept | Spiritual foundation levels and pair dynamics

Added `wiki/concepts/spiritual-foundation-levels-ru.md`, a Russian research-layer hypothesis for the spiritual foundation before serious relationships and marriage. The page frames the layer as a check of foundation before Christ rather than a typological rank, defines four working positions (periphery/no shared foundation, threshold/external approach, path of discipleship, rooted maturity), four pair dynamics (shared direction, maturity asymmetry, unclear foundation, different foundation), Bible anchors, connections to the strategic/operational/tactical typology layers, and strict non-claims against spiritual ranking, marriage verdicts, or replacing Scripture, prayer, church, pastoral counsel, observation, and responsibility. Updated `index.md`.

## [2026-07-03] module | Biblical compatibility research layer and separated book repository

Added `biblical-compatibility/` as a biblical-hermeneutical research module for the Ukrainian book «Сумісність для одиноких християн». The module keeps research-only materials in this repository: `authority-model.md`, `methodology.md`, `repository-map.md`, `claims-register.md`, `pastoral-risk-register.md`, `hermeneutics/`, `themes/`, and `typology-integration/`. It classifies compatibility claims by authority level and limits typology to a supporting tool under Scripture, pastoral wisdom, observation, and character. The clean reader-facing manuscript was separated into the public GitHub repository `before-we-build/compatibility-for-single-christians`, while this research repository keeps the sources and verification layer.

## [2026-06-27] concept | Temporistics cognitive-resource routing creation model

Added `wiki/concepts/temporistics-cognitive-resource-routing-creation-model-uk.md`, a Ukrainian research-layer hypothesis that frames Temporistics as a creationist interpretation of distributed cognitive-resource routing across Present, Past, Future, and Eternity. The page keeps strict caveats against brain-type mapping and spiritual ranking, defines deductive, dialogical-integrative, painful inductive/abductive, and delegated temporal processing modes, adds a heuristic energy-budget formula, describes society/community as a distributed temporal system, and provides JSON-shaped simulation configuration examples for `typed-society-simulator`. Updated `index.md` and statistics.

## [2026-06-27] revision | Third temporistics aspect as painful induction

Expanded `wiki/concepts/temporistics-third-aspect-sin-patterns-ru.md` with new research hypotheses about the third temporistics aspect as a painful inductive mechanism: the attempt to build a complete inductive proof from limited wounded observations, false universalization, the impossibility of a closed proof across Past/Present/Future/Eternity, and a healthier movement from fact-gathering to limited faithful action. Updated `index.md` to reflect the new layer.

## [2026-06-21] methodology | Public figure evidence protocol and batch 1 dossiers

Added `wiki/concepts/public-figure-typing-evidence-protocol-ru.md`, a Russian evidence protocol for the next accuracy level in public-figure typing: source weights, quote/evidence rows, blind coding, inter-rater agreement, confidence model, differentiator checklists, and final report format. Added `wiki/concepts/public-figure-typing-evidence-dossiers-batch-1-ru.md` as the first starter dossier batch for Serhiy Sannikov, Mykola Romaniuk, and Ihor Bandura, with source sets, initial evidence rows, differentiator plans, current confidence scoring, and missing materials needed before confidence can be raised. Linked both pages from `baptist-audience-public-figure-typing-ru.md` and updated `index.md`.

## [2026-06-21] application | Public figure typing method-v2 pass

Applied the updated methodology audit to the full current list of popular Baptist / broader evangelical figures in `wiki/concepts/baptist-audience-public-figure-typing-ru.md`. Added `wiki/concepts/public-figure-typing-pipeline-run-2026-06-21-method-v2-ru.md` with method scout, source-quality gates, scale-before-type reasoning, role-overfit critique, arbitration, and JSON summary for Valeriy Antoniuk, Ihor Bandura, Serhiy Sannikov, Hennadii Mokhnenko, Volodymyr Kondor, Roman Vecherkivskyi, Vasyl Furta, Mykola Romaniuk, Volodymyr Omelchuk, Serhiy Syzonenko, and Volodymyr Shemchyshyn. Updated the main table: Furta's Psychosophy primary changed from VFLE to VLFE; Omelchuk changed from FVEL/NFPE to VFEL/FNPE; Antoniuk now lists LSI before ESI as a stronger Socionics alternative; Mokhnenko and Shemchyshyn confidence were downgraded to low under the stricter method gates. Updated `index.md`.

## [2026-06-21] methodology | Public figure typing methods audit

Added `wiki/concepts/public-figure-typing-methodology-audit-ru.md`, a Russian methodology audit checking whether the public-figure typing pipeline uses current and promising online typing methods. The audit reviews Wikisocion diagnosis guidance, Sociotype tests, AIM/Talanov-style inventory, Psychosophy/Afanasyev/Anette/AP-like axes, Temporistics aspect-position heatmap, and recent LLM/text-based automatic personality prediction research. Updated `wiki/concepts/public-figure-typing-agent-pipeline-ru.md` with method scout role, source/method strength matrix, scale-before-type requirements, text-analysis limits, system-specific warning rules, and stricter confidence gates. Updated `index.md` with the audit page.

## [2026-06-21] application | Public figure typing pipeline batch 1

Applied `wiki/concepts/public-figure-typing-agent-pipeline-ru.md` to the first high-priority batch of popular Ukrainian Baptist figures: Serhiy Sannikov, Mykola Romaniuk, Valeriy Antoniuk, and Ihor Bandura. Added `wiki/concepts/public-figure-typing-pipeline-run-2026-06-21-ru.md` with source dossier, observable traces, independent typology reasoning, role-overfit critique, safety review, arbitration, and JSON summary. Updated `wiki/concepts/baptist-audience-public-figure-typing-ru.md` so the summary table reflects the stricter confidence adjustments: Antoniuk downgraded to low due to chairman-role overfit, Bandura raised only to low-medium, Sannikov kept as low-medium exact code / medium direction, and Romaniuk kept with a strengthened LII alternative. Updated `index.md` with the new run page.

## [2026-06-21] concept | Public figure typing agent pipeline

Added `wiki/concepts/public-figure-typing-agent-pipeline-ru.md`, a Russian research-layer agent pipeline for improving public-figure typology hypotheses. The pipeline separates source collection, observable trace extraction, independent Socionics/Psychosophy/Temporistics hypotheses, role-overfit critique, theological-pastoral safety review, and final arbitration. It defines input YAML, output JSON, confidence levels, role prompts, and how to apply the process back to `baptist-audience-public-figure-typing-ru.md`. Linked the pipeline from the public-figure typing page and updated `index.md`.

## [2026-06-21] revision | Current Ukrainian Baptist leadership typing pass

Expanded `wiki/concepts/baptist-audience-public-figure-typing-ru.md` with a second research pass focused on current recognizable figures in the Ukrainian Baptist context through the official ВСЦ ЕХБ leadership page: Volodymyr Kondor, Roman Vecherkivskyi, Vasyl Furta, Mykola Romaniuk, Volodymyr Omelchuk, Serhiy Syzonenko, and Volodymyr Shemchyshyn. Each entry keeps the same cautious format: public biographical traces, Socionics/Psychosophy/Temporistics working hypotheses, alternatives, low confidence labels, and follow-up questions. Updated `index.md` to reflect the expanded page scope.

## [2026-06-21] concept | Baptist-audience public figure typing hypotheses

Added `wiki/concepts/baptist-audience-public-figure-typing-ru.md`, a Russian research-layer page with cautious working typology hypotheses for public figures significant to the Ukrainian Baptist / broader evangelical audience: Valeriy Antoniuk, Ihor Bandura, Serhiy Sannikov, and Hennadii Mokhnenko. The page explicitly frames all typings as low-to-medium confidence hypotheses from public biography rather than tests or verdicts, records source URLs and alternatives, separates Socionics, Psychosophy, and Temporistics, marks Mokhnenko as non-Baptist but broadly evangelical, and repeats limitations against using the material for spiritual authority, public labeling, marriage/church decisions, or moral evaluation. Updated `index.md` with the new concept reference.

## [2026-06-19] revision | Psychosophy first-quadra label

Rechecked web/community sources for the first Psychosophy quadra: Socionika.lv, 24types.ru, and Socioniks.org. Revised the P1 working label in `wiki/concepts/composite-quadra-tetrad-names-ru.md` from `Стража выживания` to `Выживание и очищение`, because the sources pair the survival task with exposing hidden/dark/socially suppressed problems and leading them toward cleansing or recovery. Updated all 24 composite rows that use P1 and expanded their description accordingly.

## [2026-06-19] revision | Composite quadra/tetrad descriptions

Clarified `wiki/concepts/composite-quadra-tetrad-names-ru.md` so each of the 144 composite quadra/tetrad rows is explicitly presented with an `Описание` column rather than only `Краткий смысл`. No composite rows were missing descriptions; the revision makes the catalogue easier to read as a list of names with descriptions.

## [2026-06-19] concept | Composite quadra/tetrad names

Added `wiki/concepts/composite-quadra-tetrad-names-ru.md`, a Russian research-layer naming page that combines 4 Socionics quadras, 6 Psychosophy quadras/sextas, and 6 Temporistics tetrads into 144 composite quadra/tetrad working names. The page records web/source provenance for the base groups, keeps the names as project navigation rather than validated psychology, and repeats caveats against treating composite names as compatibility verdicts, marriage forecasts, spiritual diagnoses, or full human types. Updated `index.md` with the new concept reference.

## [2026-06-07] concept | Afanasyev resource-distribution model

Added `wiki/concepts/afanasyev-resource-distribution-model-ru.md`, a Russian research-layer concept page that reconstructs Afanasyev's Psychosophy as a model of operational resource distribution across four aspects and four positions. The page frames 1st function as surplus/standard/result, 2nd as flexible cooperative help, 3rd as vulnerable over-attention and painful testing, and 4th as a low-priority delegated frame. It connects the model to Before We Build's operational level, pair dynamics, public-language translation, non-claims, and further research questions, while preserving caveats against psychometric, diagnostic, spiritual, moral, or marriage-verdict use. Updated `index.md` with the new reference.

## [2026-06-07] source | Psychosophy Volition, Logic, and Emotion 1–4 synthesis

Added full research-layer synthesis pages for the remaining Psychosophy aspects beyond Physics: `wiki/sources/psychosophy-volition-functions.md`, `psychosophy-logic-functions.md`, and `psychosophy-emotion-functions.md`, each with Russian and Ukrainian translations. The pages cover all four positions for each aspect (1V–4V, 1L–4L, 1E–4E), including core patterns, strengths, risks, examples, pair dynamics, Before We Build public-language translation questions, non-claims, and aspect-specific accentuation sections. The accentuation layer is explicitly marked as unofficial/community research, not core Afanasyev doctrine or validated psychometrics. Updated `index.md` and Psychosophy overview pages with links so all four Psychosophy aspects now have class-level synthesis pages parallel to the existing Physics page.

## [2026-06-07] source | Psychosophy Physics 1F–4F synthesis

Added `wiki/sources/psychosophy-physics-functions.md` plus Russian and Ukrainian translations (`psychosophy-physics-functions-ru.md`, `psychosophy-physics-functions-uk.md`) as a full research-layer synthesis of all four Psychosophy Physics positions: 1F, 2F, 3F, and 4F. The pages define Physics as the bodily-material operational aspect, describe each position with strengths, risks, examples, Physics-specific accentuations, pair dynamics, public-language translation questions, and explicit non-claims. The update corrects the previous imbalance where only 4F had a deep page, and it adds strong caveats that libido, sexual health, medical symptoms, self-neglect, abuse, trauma, and moral/spiritual responsibility must not be reduced to Physics position. Updated `index.md`, Psychosophy overview pages, and the 4F deep research page with links.

## [2026-05-29] concept | Typed society simulator

Added `wiki/concepts/typed-society-simulator.md`, a research-track concept page for an agent-based society simulator where each simulated person has a Temporistics strategic layer, Psychosophy operational layer, Socionics tactical layer, non-typological context, state, memory, and safety flags. The page defines the simulation loop, scenario families for relationships, church service, teams, and wider society, exploratory metrics, architecture components, Christian/pastoral boundaries, validation questions, and phased implementation. It explicitly keeps the simulator downstream from the current weak-AI conversation-map MVP and rejects oracle, diagnosis, marriage-prediction, and spiritual-authority claims. Updated `index.md` with the new concept reference.

## [2026-05-22] ingest | Adequate compromise concept

Added `raw/general/adekvatnyy-kompromiss-tipologii.md` as the received Russian source note and created `wiki/concepts/adequate-compromise-ru.md`, a Russian project reconstruction of adequate compromise as structurally bearable agreement across Socionics, Psychosophy, and Temporistics. The page keeps the concept non-canonical, ties it to the three compatibility levels, and frames compromise as a form where a person may yield in expression without sacrificing core structure. Updated `index.md` with the new concept reference.

## [2026-05-22] ingest | Adequate intertype relation formats

Added `wiki/concepts/adequate-intertype-formats-ru.md`, a Russian Socionics-level project hypothesis that intertype relations should be evaluated by viable format rather than a simple good/bad scale. The page frames relation adequacy as the right combination of distance, load, role, frequency, and closeness; classifies common Socionics relation families by possible formats; and keeps strong caveats against using Socionics as a deterministic verdict for marriage, friendship, projects, or spiritual status. Updated `index.md` with the new concept reference.

## [2026-05-20] revision | Correct mapping order for music styles and Psychosophy Emotion

Updated `wiki/concepts/music-styles-and-psychosophy-emotion-ru.md`, `wiki/concepts/music-styles-and-psychosophy-emotion.md`, and `wiki/concepts/music-styles-and-psychosophy-emotion-uk.md` with the correct method for using musical styles as weak Emotion-position clues. The revision states that mapping should start from the function of music for the person, then check the result/process and subjective/objective axes, and only afterward treat genre as a weak hint. It explicitly rejects deterministic “style = Emotion position” typing and keeps the heuristic in the form “style may be a weak marker if its function for the person is known.”

## [2026-05-13] positioning | Main project goal and launch audience

Added `wiki/concepts/project-main-goal.md` to state the main goal of Before We Build: help Christians examine the foundation before serious shared decisions, with the first practical doorway narrowed to lonely brothers and sisters discerning relationships and marriage while preserving broader future paths for family, church service, teams, common work, business partnership, and role/responsibility fit. The page translates the hidden three-level compatibility map into public Christian questions: Temporistics/strategic as “where are we going before God?”, Psychosophy/operational as “how do we decide and carry responsibility?”, and Socionics/tactical as “how do we talk, hear, and repair?” Updated `main-idea.md`, `project-positioning.md`, and `index.md` with the new goal reference.

## [2026-05-13] planning | Trusted-user test plan

Added `docs/trusted-user-test-plan.md`, a private first-round plan for 5–10 trusted users to evaluate the Start Alone experience. The plan measures clarity, spiritual safety, usefulness for wise conversation, caveat understanding, trust without over-trust, emotional tone, privacy confidence, and missing topics; it explicitly excludes compatibility prediction, readiness scoring, spouse/match promises, and discernment of God’s will. It includes consent/privacy language, session flow, feedback questions, observer notes, stop criteria, and cautious feedback-synthesis rules so results are summarized as early design feedback rather than proof that the tool works. Updated `docs/hermes-kanban-action-plan.md` with the completed artifact reference.

## [2026-05-13] review | Generated report review rubric

Added `docs/generated-report-review-rubric.md`, an internal rubric for reviewing generated Before We Build reports. The rubric defines pass, rewrite, pastor-check, and block decisions across clarity, spiritual safety, usefulness for concrete conversation topics, over-trust risk, language/localization, privacy/consent, and safety escalation; it hard-blocks verdicts, scores, promises, replacement of Scripture/prayer/church/counsel, hidden motive-reading, automatic disclosure, and unsafe handling of abuse, coercion, self-harm, or serious danger. Updated `docs/hermes-kanban-action-plan.md` with the completed artifact reference.

## [2026-05-13] planning | Technical MVP implementation path

Added `docs/technical-mvp-implementation-path.md`, an implementation-path inspection for the Start Alone MVP. The note identifies `before-we-build.github.io` as the target static GitHub Pages app, explains why `church-intro-bot` remains a separate church-mediated introduction repo, maps question flow, local persistence, normalization, `PersonalPreparationMap` report generation, UI copy, controlled export, exact implementation commands, and tests to add. Updated `docs/hermes-kanban-action-plan.md` with the completed artifact reference.

## [2026-05-13] planning | Personal preparation map template

Added `docs/personal-preparation-map-template.md`, the first `PersonalPreparationMap` report template for the Start Alone path. The template defines the report title options, required caveat placement, sections for what is clear, hopes and expectations, unclear areas, topics for prayer/Scripture/church/wise counsel, future conversation questions, optional safety caution, one wise next step, footer reminder, a JSON-like composer contract, Ukrainian/Russian wording directions, and reviewer/theological-safety flags. Updated `docs/hermes-kanban-action-plan.md` with the completed artifact reference.

## [2026-05-13] review | Start Alone question library spiritual safety

Added `docs/start-alone-question-library-spiritual-safety-review.md`, a conservative Scripture-first review of the 39-question Start Alone library and optional 8-question first set. The review gives approved/rewrite/rejected statuses, safer replacement wording for pressure-sensitive questions, pastor-check flags for doctrine-sensitive role/calling language, and implementation guardrails for privacy, counsel, abuse/self-harm escalation, and non-oracular AI summaries. Updated `docs/hermes-kanban-action-plan.md` with the completed artifact reference.

## [2026-05-13] planning | Answer normalization rules

Added `docs/answer-normalization-rules.md`, the internal implementation and review spec for converting raw Start Alone answers into cautious normalized answers, conversation themes, open questions, review flags, and wise next-step categories. The spec separates user-stated facts, self-descriptions, clear summaries, partial summaries, unclear areas, possible concerns, human-review flags, AI-proposed questions, and next steps; requires attribution and uncertainty labels for generated objects; defines sensitive tags and report visibility rules; and gives concrete safe/forbidden examples. Updated `docs/hermes-kanban-action-plan.md` with the completed artifact reference.

## [2026-05-13] planning | Start Alone question library v0

Added `docs/start-alone-question-library-v0.md`, a 39-question draft library for the Start Alone path. The library groups questions around faith, hopes, loneliness, character, repentance, church and counsel, marriage expectations, conflict, money, work, service, children, family patterns, boundaries, safety, and one wise next step; it also includes an optional 8-question first set, localization notes, coverage checklist, and reviewer/theological-safety flags. Updated `docs/hermes-kanban-action-plan.md` with the completed artifact reference.

## [2026-05-13] planning | MVP data entities

Added `docs/mvp-data-entities.md`, the internal entity spec for the Start Alone / weak-AI conversation-map MVP. The spec defines `UserSession`, `AudiencePath`, `QuestionSet`, `QuestionResponse`, `NormalizedAnswer`, `ConversationTheme`, `OpenQuestion`, `ConversationMap`, `ReviewFlag`, `WiseNextStep`, and `FeedbackNote`; separates raw answers from normalized summaries; requires uncertainty labels; names where each entity appears in the MVP flow; and explicitly excludes `DigitalTwin`, `CompatibilityScore`, and `AutomatedShortlist`. Updated `docs/hermes-kanban-action-plan.md` with the new artifact reference.

## [2026-05-13] ingest | Public language boundaries

Added `wiki/concepts/public-language-boundaries.md`, a public Russian/Ukrainian vocabulary boundary for Before We Build. The page gives preferred Scripture-first wording, rejected psychology/typology/product terms, localized Ukrainian and Russian phrase replacements, button wording, report caveats, Scripture-near anchors, and a reviewer checklist. Updated `index.md` and `docs/hermes-kanban-action-plan.md` with the new artifact reference.

## [2026-05-13] planning | Start Alone audience path spec

Added `docs/start-alone-audience-path-spec.md`, the internal spec for the first Before We Build audience path: a Christian single preparing before God for serious relationship decisions. The spec defines the audience clarity test, public-facing Ukrainian entry copy, one clear next action, Scripture-first posture, church/counsel boundaries, AI constraints, and the required `PersonalPreparationMap` output. Updated `docs/hermes-kanban-action-plan.md` so card 4 points to the spec artifact.

## [2026-05-13] ingest | Report caveat standard

Added `wiki/concepts/report-caveat-standard.md`, a reusable caveat block for generated Before We Build reports. The standard says reports are not verdicts, pastoral authority, or promises; redirects readers to Scripture, prayer, church, wise counsel, and personal responsibility; includes compact and footer variants; and provides Russian/Ukrainian localization direction for later public-facing versions. Updated `index.md` and `docs/consolidated-action-plan.md` with the new standard reference.

## [2026-05-12] ingest | Music styles heuristic EN/UK translations

Added English and Ukrainian translations, `wiki/concepts/music-styles-and-psychosophy-emotion.md` and `wiki/concepts/music-styles-and-psychosophy-emotion-uk.md`, alongside `wiki/concepts/music-styles-and-psychosophy-emotion-ru.md`. These pages present the music-style heuristic for Psychosophy Emotion in three languages, including the expressive-genre 1E/4E axis and the 2E/3E check for overplayed, process-heavy, vulnerable, or self-reflective emotional music. Updated `index.md` with the new English and Ukrainian concept references.

## [2026-05-12] ingest | Music styles and Psychosophy Emotion draft

Added `wiki/concepts/music-styles-and-psychosophy-emotion-ru.md`, a Russian draft heuristic that maps musical styles/functions to possible traces of 1Э, 2Э, 3Э, and 4Э. The page keeps the mapping weak and non-diagnostic: genre alone does not type a person; the key question is what music does for the person's emotional state, expression, shared atmosphere, or background regulation. It also records that expressive genres are first read through the resultative 1Э/4Э axis as ready emotional forms, while excessive, overplayed, self-reflective, or process-heavy expressive music should additionally be checked through the 2Э/3Э axis. It notes that 1Э and 4Э may overlap in taste for ready/resultative emotional forms, while 2Э and 3Э may overlap in taste for processive, vulnerable, or finely tuned emotional music; the distinction is the person's role in the music rather than the genre itself. Updated `index.md` with the new concept reference.

## [2026-05-12] revision | Realistic weak-AI product plan

Revised the development plan away from an autonomous AI dating concierge as the near MVP. Updated `wiki/concepts/plan.md`, `docs/consolidated-action-plan.md`, `docs/mvp-cost-estimation.md`, `wiki/project-requirements.md`, `README.md`, `index.md`, `AGENTS.md`, `wiki/concepts/project-positioning.md`, `wiki/concepts/main-idea.md`, `wiki/glossary-core.md`, and `wiki/scientific-contribution-statement.md` so the current product starts as a weak-AI Christian conversation map: personal preparation, shared conversation maps, and later church-mediated introduction support. Digital twins, simulations, compatibility scores, weekly shortlists, and autonomous concierge actions are now explicitly deferred research-track ideas, not MVP requirements.

## [2026-05-12] ingest | Temporistics third-aspect sin-pattern map

Added `wiki/concepts/temporistics-third-aspect-sin-patterns-ru.md`, a Russian Christian-facing research note derived from Dr. Radut's “Тайна третьего аспекта” and the 3rd-aspect Temporistics source pages. The page maps 3rd Past, 3rd Present, 3rd Future, and 3rd Eternity to possible spiritual temptations such as false guilt, flight from the present, fear/control, and earthly/cynical closure, with biblical grounding and explicit caveats that typology is not a verdict, excuse, diagnosis, or substitute for Scripture and pastoral discernment. Updated `index.md` with the new concept reference.

## [2026-05-12] ingest | Christian entity renaming audit

Added `wiki/christian-entity-renaming-audit.md` after scanning the wiki for high-risk public terms such as compatibility, score, test, profile, type, typology, model, persona, digital twin, simulation, prediction, validation, Socionics, Psychosophy, Temporistics, Eternity, diagnosis, and verdict. The audit assigns keep/rename/demote/hide/pastor-check decisions for Christian-facing copy, gives page-level recommendations for core research pages, and defines stable Christian-facing names such as “questions before a serious step,” “conversation map,” “one body, many members,” and “faithful service.” Updated `index.md` with the audit reference.

## [2026-05-12] ingest | Audience terminology map

Added `wiki/glossary-audience-translation.md` as a bridge between research entities and public language for Christian and general audiences. The page inventories the main entity families in the wiki, recommends Scripture-nearer replacements for Christian-facing copy, separates research-layer terms from public terms, and flags entities such as compatibility, test, profile, score, model, simulation, Digital Twin, and Eternity for renaming or demotion in Christian public pages. Updated `index.md` with the new glossary reference.

## [2026-05-07] ingest | Psychosophy relation naming source update

Added `raw/psychosophy/psychosophy-relation-naming-sources.md` to record source-status distinctions between classical Psychosophy Greek labels, the Typologies.ru / 4X_Pro 24-signature technical extension, Before We Build working labels, and Attitudinal Psyche branch relation names. Updated `wiki/relations/psychosophy-intertype-relations.md` with the Russian technical signature labels and Attitudinal Psyche comparison list, and updated `wiki/concepts/intertype-relation-naming-audit.md` so product-facing labels remain mechanism-first and source-labeled rather than romanticized or canonically overclaimed.

## [2026-04-30] ingest | Localized Temporistics archetypes

Added Russian and Ukrainian pages for the 16 Temporistics aspect-position archetypes, including a dedicated Ukrainian explanation of 3F / 3-е Майбутнє as `stowaway-bezbiletnik-uk.md`. Updated Temporistics overview links to localized archetype pages and corrected Ukrainian display names: `Безквитковий` → `Безквитник`, `Обиватель` → `Міщанин`, plus mixed-language aspect labels in the Ukrainian overview.

## [2026-04-30] ingest | Localized test-result type pages

Added Russian and Ukrainian wiki entity pages for all test-result type targets across Socionics, Psychosophy, and Temporistics: 16 Socionics TIM pages, 24 Psychosophy type pages, and 24 Temporistics type pages per localized suffix. Updated the site test-result links so type-description links use the active language (`.md`, `-ru.md`, or `-uk.md`) instead of sending RU/UK users to English fallback pages.

## [2026-04-30] ingest | Selected 41st IIS conference topics

Added `raw/socionics/iis-41-conference-program-metadata.md` and `wiki/sources/iis-41-conference-program-topics.md` as a rights-conscious metadata-only note for three selected 41st IIS conference topics: Socionics/MBTI/Big Five, improving typing accuracy, and AI hallucinations from a Socionics-model perspective. The source note stores only factual metadata, short Before We Build-authored summaries, links, and caveats; it does not mirror the full program, screenshots, or extended descriptions.

## [2026-04-30] ingest | Bukalov neural structures source note

Added `raw/socionics/bukalov-neural-structures-correlates.md` and `wiki/sources/bukalov-neural-structures-correlates.md` for A. V. Bukalov's short IIS article “Нейронные структуры как физические корреляты функций информационного метаболизма.” The wiki source page marks the article as a primary school publication and its neural-correlate claims as speculative neuroscience hypotheses, not independent validation of Socionics or Model A.

## [2026-04-30] ingest | Initial resource-map source lists

Expanded the multilingual internet resource map with initial curated source lists for Socionics, Psychosophy, Temporistics, and methodology/psychometrics. Entries include URL where known, source type, language, Before We Build use, and caveats; uncertain resources remain marked as URL уточнить / URL уточнити rather than fabricated.

## [2026-04-29] ingest | Multilingual internet resource map

Added `wiki/sources/resource-map.md` plus Russian and Ukrainian translations (`resource-map-ru.md`, `resource-map-uk.md`) as a provenance-aware map for internet resources. The pages define source-type, reliability, availability, and claim-use rules so future web links can be tracked without treating every listed URL as an endorsed authority. Updated `index.md` with the new multilingual entries.

## [2026-04-26] ingest | Reframing around Christian family foundation

Added a Christian family-formation front door for Before We Build / Cognitive Matchmaker: `wiki/concepts/christian-foundation-of-family.md`, `family-formation-principles.md`, `typologies-as-supporting-tools.md`, `limits-of-typological-inference.md`, `research-layer-vs-practical-guidance.md`, and `hypothesis-status-of-before-we-build.md`. Added `docs/homepage-christian-family-reframe.md` as a public website copy blueprint. Updated `README.md` and `index.md` so the primary practical frame is faith, shared values, fidelity, responsibility, forgiveness, and supportive community, while typologies remain secondary heuristic tools.

Added `wiki/concepts/biblical-grounding-policy.md` and strengthened summary-level biblical grounding across the new Christian family foundation pages so Christian normative claims have nearby Bible references.

Added Russian and Ukrainian versions of the new Christian family foundation pages and homepage blueprint, with localized Bible references per language: English pages use English Bible book names, Russian pages use Russian names, and Ukrainian pages use Ukrainian names.

2026-04-24 - Added Before We Build front-door orientation: root `README.md`, clearer `main-idea.md`, `project-positioning.md`, updated index introduction, and glossary framing to distinguish Before We Build from Cognitive Matchmaker.
2026-04-24 - Added `before-we-build-vs-big-five.md` to position Big Five as the validated descriptive baseline and Before We Build as a heuristic latent-process architecture for compatibility, role-fit, and AI simulation.
2026-04-24 - Reworked `temporistics-intertype-relations.md` as “Proposed Intertype Relations in Temporistics,” separating source-backed Temporistics structure from reconstructed relation classes, tetrad hypotheses, a 24×24 structural signature matrix, and validation requirements.
2026-04-24 - Reworked `psychosophy-intertype-relations.md` with a full 24×24 working relation matrix, compact relation-code legend, operational-level framing, and validation caveats.
2026-04-24 - Added `intertype-relation-naming-audit.md` to compare relation names across Socionics, Psychosophy, and Temporistics and define a naming policy based on mechanism transparency, level specificity, and epistemic status.
2026-04-24 - Applied relation-name audit findings to Psychosophy and Temporistics relation pages: replaced overclaiming labels such as “Therapy,” “Conflict Submission,” “Full Complement,” and “Therapeutic Exchange” with mechanism-first display names and clarified pressure-risk caveats.
2026-04-24 - Added three intertype-relation expert agents (`socionics-intertype-relations-expert`, `psychosophy-intertype-relations-expert`, `temporistics-intertype-relations-expert`) to audit why relation names are used, explain the underlying process, and propose mechanism-accurate Before We Build display names.
2026-04-24 - Finalized Psychosophy and Temporistics relation pages with expert-review changes: directional signature derivation algorithms, worked pair examples, stronger source-status caveats, safer Psychosophy relation display names, structural Temporistics signature descriptors, and validation hypotheses.
2026-04-25 - Added Eternity-oriented supportive wishes and example phrasings to Temporistics pages, with caveats against caste-like or rank-based interpretations of Eternity position.
2026-04-25 - Added `prophetic-visionary-cognition.md` to model the prophetic/visionary archetype as a 1st Eternity heuristic while separating it from direct neuroscience validation or pathological reduction.
2026-04-25 - Added `christian-theology-researcher` agent for Christian theological review of typology, neuroscience, prophecy/revelation language, discernment boundaries, and pastoral caveats.
2026-04-25 - Updated `prophetic-visionary-cognition.md` with a Christian Theology Note distinguishing prophetic archetype from the gift of prophecy, 1st Eternity from spiritual authority, and neural correlates from revelation.
2026-04-25 - Added `clinical-neurologist-expert` agent for clinical neurology review, neurological red flags, differential-boundary caveats, and medical-safety separation from typology/neuroscience claims.
2026-04-25 - Split the SLI + ELVF + EPNF profile into a neutral core composite page plus separate civilian and military applied profile pages to avoid mixing labor-market and wartime placement logic.
2026-04-25 - Ingested “psychology of everything” context as `wiki/concepts/psychology-of-everything.md` and `wiki/sources/psychology-of-everything-synthesis.md`, positioning unified psychology/metatheory as context for Before We Build rather than a claim to a completed universal psychology.
2026-04-25 - Expanded Socionics Model A coverage: rewrote `wiki/concepts/socionics-model-a.md` as a hub and added `socionics-function-positions.md`, `socionics-model-a-blocks.md`, and `socionics-information-elements.md` with Before We Build tactical-layer caveats.
2026-04-25 - Added source-backed coverage of the Kalinauskas steering wheel: raw source notes, `wiki/sources/kalinauskas-steering-wheel-source-notes.md`, and `wiki/concepts/kalinauskas-steering-wheel.md`, framed as a Socionics-school interpretive schema rather than canonical Model A.
2026-04-25 - Added `wiki/concepts/typology-test-design-protocol.md` and `.agent-learning/proposals/2026-04-25-typology-test-evaluation-protocol.md` to centralize psychometric test design standards without prematurely adding per-typology test agents.
2026-04-25 - Added `.opencode/agents/typology-test-evaluation-expert.md` as a single coordinating agent for typology test and item-bank evaluation across Socionics, Psychosophy, and Temporistics; per-typology test agents were intentionally not created.
2026-04-25 - Added first draft Before We Build test specifications for Socionics, Psychosophy, and Temporistics, each with construct frame, scales, seed item bank, scoring sketch, and validation caveats.
2026-04-26 - Added `wiki/concepts/mbti-socionics-terminology-mapping.md` to clarify MBTI vs Socionics naming, J/P vs rationality/irrationality, function-name caveats, and alias policy.

## [2026-04-26] ingest | Multilingual rollout policy and first RU/UK orientation pages

Added `wiki/concepts/multilingual-translation-policy.md` to define canonical English slugs, `-ru` / `-uk` suffixes, frontmatter language fields, and RU/UK wikilink fallback rules. Added Russian and Ukrainian translations for `main-idea.md` and `compatibility-level-boundaries.md`, and updated `index.md` with the new multilingual entries.

## [2026-04-26] ingest | Test result reading guide

Added concise English, Russian, and Ukrainian concept pages for reading typology test outputs as provisional hypotheses with clear Socionics/Psychosophy/Temporistics level separation, Top-3 and clarity guidance, and language fallback notes. Updated `index.md` with the new guide entries.

## [2026-04-26] ingest | RU and UK translations for system overview pages

Added Russian and Ukrainian translations for `socionics-overview.md`, `psychosophy-overview.md`, and `temporistics-overview.md`, including multilingual frontmatter, explicit level-boundary caveats, and translated orientation links where available. Updated `index.md` with the new multilingual entity entries.

## [2026-04-26] ingest | Psychosophy and Temporistics result-link type pages

Added 24 canonical English `psychosophy-type-<code>.md` entity pages and 24 canonical English `temporistics-type-<code>.md` entity pages as result-link targets for specific top type hypotheses, with explicit level-boundary caveats, code decomposition, and reading-guide links. Updated `index.md` with compact family notes; RU/UK were intentionally deferred to English fallback.

---

## [2026-04-17] research | Fourth Physics deep research

**Action:** Deep research on Fourth Physics (4Ф) using upgraded typology-researcher

**Sources researched (8):**
- bestsocionics.com — Accentuation variants
- psysofia.ru — Full profile, stress behavior
- 24types.ru — Political examples
- socionika.lv — Practical characteristics
- centercep.ru — Physical manifestations
- psilog.ru — Sex and relationships

**Key findings:**
- Core: Least important, no motivation for physical aspect
- Physical: Thin, refined, can work without noticing fatigue
- Later safety correction: melancholy, libido, self-harm, shutdown, or illness language must not be treated as typological proof; use clinical safety channels when relevant

**Created:**
- `raw/general/fourth-physics-deep-research.md` — Full research
- `wiki/sources/fourth-physics-deep-research.md` — Wiki source page
- Updated `index.md` and statistics

---

## [2026-04-17] research | Psychosophy typing methods

**Action:** Deep research on psychosophy typing methods, best practices, and tests

**Sources researched:**
- Тест Афанасьева (40 вопросов)
- Большой опросник Anette (200 вопросов)
- Типировочные анкеты SOCIOCLUB.ORG
- TYPTEST.RU тесты and методики

**Findings:**
- 3 дихотомии для определения типа
- Матричный метод (6 вопросов)
- Метод перечисления приоритетов (11/14 точность)
- Система акцентуаций (8 на каждую позицию)

**Created:**
- `raw/general/psychosophy-typing-methods.md` — Full research compilation
- `wiki/sources/psychosophy-typing-methods.md` — Wiki source page
- Updated `index.md`

---

## [2026-04-15] build | Repository cleanup and wiki migration

**Action:** Cleaned up old GitHub repos and migrated valuable content to wiki

**Migrated to wiki:**
- `wiki/relations/socionics-intertype-relations.md` — 16 Socionics relation types (EN/UK)
- `wiki/relations/temporistics-intertype-relations.md` — Temporistics temporal relations
- `wiki/relations/psychosophy-intertype-relations.md` — Psychosophy compatibility scores
- `wiki/concepts/afanasyev-model.md` — Afanasyev's Psychosophy theory

**Archived repos (to delete):**
- temporistics_matching_algorithm
- socionics_matching_algorithm
- socionics-typing-service
- temporistics-backend
- react-temporistics-test
- levels-of-communications

**Active repos created:**
- https://github.com/before-we-build/temporistics-core
- https://github.com/before-we-build/socionics-core
- https://github.com/before-we-build/psychosophy-core
- https://github.com/before-we-build/before-we-build-engine

---

## [2026-04-15] build | Created Variant C repository structure

**Action:** Repository cleanup and new structure creation

**Vendor repo analysis completed:**
| Repo | Use | Migrated To |
|------|-----|-------------|
| personanexus | Framework mapping | `before-we-build-engine/cross_mapping.py` |
| jpaf | Cognitive function weights | `temporistics-core/`, `socionics-core/` |
| oasis-sim | Social simulation | Archived (Phase 2) |
| oasis-platform | Interviews | Archived (Phase 3) |

**New repository structure (Variant C):**
```
temporistics-core/     # 24 types, temporal frame matching
├── temporistics/
│   ├── types.py      # TemporalType class, 24 types
│   └── compatibility.py
├── tests/
└── setup.py

socionics-core/        # 16 types, intertype relations
├── socionics/
│   ├── types.py      # SocionicsType, 8 IM elements
│   └── relations.py  # IntertypeRelation, Quadra
├── tests/
└── setup.py

psychosophy-core/     # 81 types, 4-aspect model
├── psychosophy/
│   ├── types.py      # PsycheType, 4 aspects
│   └── blocks.py     # FunctionBlock, Compatibility
├── tests/
└── setup.py

before-we-build-engine/ # Main orchestrator
├── cognitive_matchmaker/
│   ├── profile.py    # PersonProfile, MatchResult
│   ├── matcher.py    # Matchmaker class
│   └── cross_mapping.py  # Cross-typology mapper
├── tests/
└── setup.py
```

**Archived:** `vendor/` → `archived-vendor/`

---

## [2026-04-15] build | Updated consolidated plan with psychology research

**Action:** Updated `docs/consolidated-action-plan.md` with research from 6 psychology papers

**Key additions:**

1. **Persona Generation** — BFI-2 based method (from Huang et al.)
   - 300-500 word minimum (scaling law)
   - Include demographics
   - Use all 5 Big Five dimensions

2. **Persona Consistency Testing** — Pre/post assessment
   - Detect LLM drift (can be 20%+ without testing)
   - Regenerate if drift > 0.2

3. **Calibration** — AI inflates moral ratings
   - Compare to human baseline
   - Adjust scoring weights

4. **Validation Pipeline** — AI for hypothesis → humans for validation
   - Phase 1: AI simulation (cheap)
   - Phase 2: Human pilot (expensive)
   - Phase 3: Ongoing feedback

5. **Core Principle** — "Copilot, not Oracle" (from Psypilot)
   - Every output: "Hypothesis, verify in real life"
   - Human validates, AI suggests

**New skill added:**
- `persona-validator.md` — Pre/post consistency test

**Research sources integrated:**
- Nature Scientific Reports (2025)
- arXiv: LLM Psychological Simulators
- arXiv: Psychometric Approach
- Frontiers: Psypilot
- arXiv: S-Researcher
- Current Psychology

---

## [2026-04-15] ingest | Research: AI agents in psychology — 6 papers ingested

**Action:** Searched and ingested academic research on how psychologists use AI agents in research

**Sources ingested (6):**

| Source | Key Finding |
|--------|------------|
| Nature Scientific Reports | GPT-4 emulates personality with superior internal consistency, but more structured |
| arXiv:2506.16702 | LLM as psychological simulators: methodological guide, 300-500 words per persona |
| arXiv:2410.19238 | Psychometric approach using BFI-2 for AI agents |
| Frontiers in Psychology | AI as copilot for psychologists (Psypilot case study) |
| arXiv:2604.01520 | S-Researcher: 100K agents, human-in-the-loop |
| Current Psychology | Trained AI as experiment participants |

**Key insights:**
1. LLM can simulate personality at basic level with high fidelity
2. BFI-2 prompts > simple adjectives for persona
3. More detailed persona = better simulation (scaling law)
4. AI tends to inflate "moral" ratings
5. Position as copilot, not oracle
6. Use for hypothesis generation, validate with humans

**Updated:**
- index.md — Added "Research on AI in Psychology" section
- wiki/sources/ — 6 new source files

---

## [2026-04-15] build | Updated skills with research validation (CogniPair + Love First)

**Action:** Updated all skills based on real research implementations

**Key changes:**

1. **persona-cloner** — Added GNWT module weight initialization, real LLM params (gpt-4o, temp=0.9)
2. **memory-persister** — Rewrote as 4-layer architecture (Working → Semantic → Episodic → Identity)
3. **simulation-runner** — Added 3-phase pipeline (Love First), real model params (Mistral-Nemo, temp=0.6)
4. **global-workspace** ⭐ NEW — GNWT broadcast mechanism with 5 cognitive modules
5. **persona-generator** ⭐ NEW — 300-500 word narratives (Love First, Gemini 2.5 Flash Lite)
6. **observer-agent** ⭐ NEW — External LLM analysis (Love First LLM Observer)
7. **reward-model** ⭐ NEW — Compatibility as reward + Bradley-Terry (Love First + Pairadigm)
8. **index.md** — Updated with research citations, LLM parameters table

**Research sources:**
- CogniPair (ICLR 2026): GNWT-Agent, 72% correlation, 5 modules
- Love First, Know Later (NeurIPS 2025): 3-phase pipeline, reward modeling
- Pairadigm (2026): Bradley-Terry, CGCoT
- 2026 Memory Best Practices: 4-layer architecture

**Next:** Implement MVP (persona-generator + simulation-runner + choice-tracker)

---

## [2026-04-15] build | Created 8 agentic skills for Hang the DJ implementation

**Action:** Created modular skill files in `skills/` directory to implement simulation-based compatibility testing

**Skills created:**

| Skill | Purpose | Key Capability |
|-------|---------|----------------|
| `persona-cloner` | Create digital twins from user data | Cross-system type mapping |
| `type-mapper` | Translate between personality systems | Big Five ↔ MBTI ↔ Socionics |
| `adversarial-designer` | Create pressure scenarios | Measure rebellion_score |
| `simulation-runner` | Execute 1000+ scenarios | Parallel execution, memory injection |
| `choice-tracker` | Log decisions across runs | Repeated choice metric |
| `memory-persister` | Maintain cross-run memory | Episodic + Semantic + Identity |
| `compatibility-scorer` | Calculate 99.8% | Base + Adversarial + Consistency |
| `explanation-generator` | User-friendly output | "You keep finding each other" |

**Next:** Implement skills in code, start with MVP (2 personas, 100 scenarios)

---

## [2026-04-15] ingest | Hang the DJ simulation compatibility

**Action:** Ingested Black Mirror S03E04 "Hang the DJ" analysis as reference for simulation-based compatibility testing

**Source created:**
- wiki/sources/hang-the-dj-simulation-compatibility.md — Full digest with philosophical implications

**Key insights:**
1. The system tests DEEP compatibility: not "do you match?" but "would you choose each other under adversity?"
2. 99.8% = 998/1000 simulations where digital versions chose each other
3. The rebellion against the system IS the compatibility signal
4. Parallel to CogniPair: simulation reveals what questionnaires miss

**Questions raised:**
- Would Socionics "conflict" types have low simulation scores but high real-world scores?
- Should we test types in adversarial scenarios, not comfortable ones?
- Is there a difference between "we're compatible" and "we keep choosing each other"?

---

## [2026-04-15] ingest | CogniPair: GNWT-based digital twins for dating

**Action:** Researched CogniPair paper (ICLR 2026) — closest to our project concept

**Source:** arxiv.org/abs/2506.03543

**Key features:**
- GNWT-Agent: 5 cognitive modules (Emotion, Memory, Planning, SocialNorms, GoalTracking)
- Global Workspace Theory for consciousness simulation
- 551 agents, Columbia University Speed Dating dataset
- **72% correlation with human attraction patterns**
- **77.8% match prediction accuracy**
- Human validation: 5.6/7.0 behavioral accuracy

**Limitation:** Uses Big Five (OCEAN), not Socionics/Temporistics

**Our opportunity:** Replace Big Five with Socionics, test if prediction improves

---

## [2026-04-15] build | Cloned key vendor repos for typology automation

**Action:** Cloned production-ready open-source repos for typology validation pipeline

**Vendor repos cloned:**

| Repo | Purpose | Stars | Key Feature |
|------|---------|-------|-------------|
| `vendor/jpaf` | Jungian Personality Adaptation Framework | — | 100% MBTI alignment, triple mechanisms |
| `vendor/oasis-platform` | AI-powered survey interviews | — | Voice/text agents, multi-provider LLM, Docker |
| `vendor/oasis-sim` | Social media simulation | — | 1M agents, Twitter/Reddit, dynamic networks |
| `vendor/personanexus` | Personality definition | — | OCEAN↔DISC↔Jungian bidirectional mapping |

**Combined pipeline discovered:**

```
PersonaNexus (type mapping) → JPAF (agent simulation) → OASIS-sim (interaction testing)
                                                      ↓
                                       OASIS-platform (empirical validation)
```

**Key finding:** PersonaNexus has bidirectional mapping between OCEAN (Big Five), DISC, and Jungian 16-type. This bridges MBTI→Socionics→Psychosophy.

**Updated:**
- raw/general/typology-best-architecture.md — committed (cfd451e)

---

## [2026-04-15] research | Modern agentic research systems (don't reinvent wheel)

**Action:** Researched production-ready agentic research systems from arXiv 2026

**Raw sources created:**
- raw/general/modern-agentic-systems.md — Proven open-source systems ready to use

**Key systems found:**

**1. The Agentic Researcher** (ZIB-IOL, arXiv 2603.15914)
- 10 Commandments for AI research
- Sandbox container for autonomous sessions
- 20+ hours autonomous operation
- Works with Claude Code, Codex CLI, Gemini CLI

**2. Anthropic Multi-Agent Research System**
- Orchestrator-worker pattern
- 90% faster with parallel tool calling
- 8 principles for research agents

**3. InternAgent 1.5** (Shanghai AI Lab, 1,269 stars)
- End-to-end scientific discovery
- Generation + Verification + Evolution
- State-of-the-art on MLE-Bench

**4. MARS** (Modular Agent with Reflective Search)
- Cost-efficient: -28% tokens, -17% agent calls
- Training-free REDEREF controller

**5. Robin** (Multi-Agent Scientific Discovery)
- First fully automated scientific process
- Crow + Falcon + Finch agents
- Drug discovery pipeline

**6. SciDER** (Scientific Data-centric End-to-end Researcher)
- LangGraph-based
- Test-time memory
- Full research lifecycle

**Recommendation for typologies:**
- Use The Agentic Researcher for methodology
- Use Anthropic patterns for orchestration
- Use InternAgent/SciDER for execution
- Use Hybrid RAG for literature

---

## [2026-04-15] create | Optimal 2026 tech stack

**Action:** Researched and created optimal 2026 tech stack for automated typology research

**Raw sources created:**
- raw/general/optimal-2026-tech-stack.md — Complete implementation with CrewAI, Claude Sonnet 4.6, GPT Researcher

**Optimal stack comparison (2026):**

| Component | Best Choice | Why |
|-----------|-------------|-----|
| Orchestration | **CrewAI** | 48K stars, 2-8h to prototype, MCP native |
| LLM Core | **Claude Sonnet 4.6** | $3/M, 1M context, 78.3% retrieval @ 1M |
| Research | **GPT Researcher** | 26K stars, deep research, ~$0.10 |
| Code | **Claude Code** | 4% GitHub commits, multi-agent |
| Persistence | **LangGraph Checkpointing** | Durable execution |
| Deployment | **Railway/LangGraph Cloud** | Managed, 99.7% uptime |

**Key comparisons:**
- CrewAI vs LangGraph: 70x faster to prototype
- Claude Sonnet vs GPT-5.4: 10x cheaper, better retrieval
- 1M context without premium (no context rot)

**Results:**
- Time per study: 1 month → 1 week
- Cost per study: $500 → $20-50
- Papers/month: 0-1 → 2-4

---

## [2026-04-15] design | Automated research pipeline

**Action:** Created comprehensive plan for fully automated typology research agent

**Raw sources created:**
- raw/general/automated-research-plan.md — Typology Agent architecture, 6 automated agents

**Architecture:**

```
Literature Scout → Hypothesis Generator → Survey Builder
                                            ↓
Paper Writer ← Data Analyst ← Recruitment Bot
                   ↓
           DATA COLLECTION (Reddit, Telegram)
```

**6 Automated Agents:**
1. Literature Scout — ищет исследования (GPT Researcher)
2. Hypothesis Generator — формулирует гипотезы (Claude)
3. Survey Builder — создаёт опрос (Google Forms API)
4. Recruitment Bot — постит в Reddit/Telegram (PRAW)
5. Data Analyst — анализирует данные (Python + Claude)
6. Paper Writer — пишет статью (Claude)

**Automation levels:**
- Level 1: Semi-automatic (human approves final)
- Level 2: Automatic with oversight
- Level 3: Fully autonomous

**Implementation options:**
- No-code: Make.com + APIs ($50/month)
- Low-code: CrewAI ($20-50/month)
- Full-code: LangGraph ($100-500/month)

**Timeline:** 3 months to full automation
- Month 1: Prototype
- Month 2: Auto-recruitment
- Month 3: Full pipeline

---

## [2026-04-15] create | Participant recruitment guide

**Action:** Created practical guide for attracting participants to typology research

**Raw sources created:**
- raw/general/participant-recruitment.md — Reddit, Telegram, snowball sampling strategies

**Key methods:**
- Reddit (430M users, targeted subreddits)
- Telegram channels and chats
- VK and Discord communities
- Snowball sampling (friends → their friends)
- Social media posts (free)

**Target subreddits:**
- r/MBTI, r/Socionics, r/Jung ( типология)
- r/psychology (академическая)
- r/relationship_advice (целевая аудитория)

**Expected results:**
- 1 Reddit post: 5-20 participants
- 1 Telegram: 10-50 participants
- Snowball: 50-200 participants
- Paid ads ($50): 200-500 participants

---

## [2026-04-15] research | Agentic research pipelines

**Action:** Researched multi-agent research pipelines and workflow architectures

**Raw sources created:**
- raw/general/agentic-research-pipelines.md — Complete guide to agentic pipelines

**Key pipelines found:**

**Agent Laboratory (5465 stars, arXiv):**
- 3 phases: Literature Review → Experimentation → Report Writing
- 6+ specialized agents (PhD, Librarian, Planner, Coder, Writer, Reviewer)
- Cost: ~$7-13 per research
- Time: 4-8 hours

**The AI Scientist:**
- End-to-end: Idea → Code → Experiment → Article → Peer Review
- Generated paper passed peer review!

**Multi-Agent Research Lab:**
- 4 agents: Scientist, Librarian, Analyst, Writer
- Sequential collaboration

**For typologies (custom pipeline):**
1. GPT Researcher (5 min) → 2. Claude summary (5 min) → 3. Survey Builder (15 min) → 4. Code Interpreter (10 min) → 5. Writer (10 min)

**No-code options:**
- Make.com, Zapier, LangFlow
- CrewAI (low-code)

**Budget:** $0-13
**Time:** 5 min - 8 hours

---

## [2026-04-15] research | AI agents for typology research

**Action:** Researched AI agents that can accelerate typology validation research

**Raw sources created:**
- raw/general/ai-research-agents.md — AI agents for research with practical guide

**Key findings:**

**Speed comparison:**
- Without AI: ~1 month
- With AI: ~1 day
- Speed increase: ~700x

**Available tools:**
- GPT Researcher: deep research in 5 min, ~$0.10
- Perplexity AI: instant answers with sources
- ChatGPT Code Interpreter: data analysis
- The AI Scientist: full paper generation

**The AI Scientist (Nature 2026):**
- Generated novel research ideas
- Wrote and executed experiments
- Created paper that passed peer review!

**Workflow for typologies:**
1. Literature review: GPT Researcher (5 min)
2. Hypothesis generation: ChatGPT (5 min)
3. Survey creation: AI help
4. Data analysis: Code Interpreter (5 min)
5. Report writing: AI (10 min)

**Budget:** $0 (free tools)
**Time:** 1 day instead of 1 month

---

## [2026-04-15] create | Simple research guide for beginners

**Action:** Created beginner-friendly research guide

**Raw sources created:**
- raw/general/simple-research-guide.md — Simple step-by-step guide (no research experience needed)

**Content:**
1. Choose ONE simple hypothesis (e.g., "dual pairs are happier")
2. Collect data via Google Forms (50+ couples)
3. Analyze in Excel (t-test)
4. Write simple report
5. Replicate on new sample

**Budget:** $0 (uses free tools)

---

## [2026-04-15] research | Existing scientific validation studies

**Action:** Compiled existing peer-reviewed validation research for MBTI and Socionics

**Raw sources created:**
- raw/general/existing-validation-research.md — Summary of existing validation studies

**Key studies found:**

**MBTI (Well-validated):**
- Capraro (2002): Internal consistency 0.80-0.87
- Erford et al. (2025): 193 studies, n=57,170, consistency 0.845-0.921
- CFA: GFI=0.949, NFI=0.967

**Socionics (Emerging):**
- Pietrak (2018): Foundation review, Cognitive Systems Research (Elsevier)
- Kovalenko (2025): 95 couples, supports Bukalov/Filatova predictions
- Horwood & Maw (2012): Theater teams study, improved team cohesiveness
- Kovalenko (2020): EQ/SQ correlation confirmed

**Key researchers:** Pietrak, Kovalenko, Bukalov, Filatova, Gulenko

---

## [2026-04-15] design | Scientific validation plan

**Action:** Created comprehensive scientific validation plan for typological systems

**Raw sources created:**
- raw/general/scientific-validation-plan.md — Framework for scientifically proving typologies

**Key components:**

1. **Operationalization** — Define measurable proxies for abstract constructs
   - "Information metabolism" → reaction time,瞳pupil dilation, recall accuracy

2. **Reliability** — Test-retest, inter-rater, internal consistency
   - 80%+ type stability over 1 year
   - κ > 0.7 for inter-rater agreement

3. **Validity** — Face, content, construct, factorial
   - CFA: CFI > 0.95, RMSEA < 0.06

4. **Predictive validity** — Pre-registered hypotheses BEFORE data collection
   - Duality pairs: higher satisfaction (replicated 3x)
   - Type predicts behavior in controlled experiments

5. **Mechanism** — Process tracing, neuroimaging, physiology

**Critical requirements:**
- Pre-registration on OSF before data collection
- No HARKing (Hypothesizing After Results are Known)
- Effect sizes over p-values
- 3 independent replications

**Timeline:** 4 years, $800K

---

## [2026-04-15] research | Type distribution statistics

**Action:** Compiled reliable type distribution statistics from MBTI and Russian Socionics

**Raw sources created:**
- raw/general/type-distribution-statistics.md — Statistics from MBTI Manual, 16 Personalities, Terra Socionika

**Key findings:**

**MBTI global (most reliable):**
- ISFJ most common: 13.8%
- INFJ rarest: 1.5%
- Sensing dominates: 73.3% vs 26.7% Intuitive
- SJ types: 46% of population

**Russia (Terra Socionika, 5000+):**
- Don Quixote (ILE): 15.9% — most common
- Dostoevsky (EII): 1% — rarest
- Intuitive types more common than globally
- Beta+Gamma quadra: 59%

**Gender differences:**
- Women: more Feeling (59.8%)
- Men: more Thinking (40.2%)

---

## [2026-04-15] research | Typology in crisis and war

**Action:** Researched typology applications in war, crisis, military leadership contexts

**Raw sources created:**
- raw/general/typology-crisis-war.md — Stress resilience groups, military leadership types, crisis teams

**Key findings:**

**Stress resilience groups (Gulenko):**
- "Fragile" (Aristocrats) - quick reaction, hard recovery
- "Frame" (Rationals) - trainable under stress
- "Sticky" (Democrats) - slow accumulation
- "Flexible" (Left types) - natural management

**Best war types:**
- SLE (Zhukov) - born commander, iron control
- SEE (Napoleon) - willpower, innovation
- LIE - strategic organizer

**Worst for war:**
- Emotional ethics types in vulnerable position
- "People of peace, not war"

**Famous leaders typed:**
- Zhukov → SLE, Stalin → LSI, Churchill → EIE/LIE
- Zelenskyy → EIE, Rommel → LSI, Bismarck → SLE

**Research:**
- Russian military psychology uses socionics extensively
- PTSD correlates with temperament (sanguine/phlegmatic better)
- Ethnosocionics analyzes nations' integral types

---

## [2026-04-15] research | Christian perspectives on typologies

**Action:** Researched what Christians think about personality typologies

**Raw sources created:**
- raw/general/christian-perspectives.md — Orthodox, Protestant views on socionics/MBTI/temperaments

**Key findings:**

**Orthodox Church (Russia):**
- Pravmir.ru: Socionics is "doubtful science mixed with occultism"
- Calls it "sectarian method" to fit souls into types
- BUT: Temperaments accepted, just don't over-emphasize

**Protestant Views:**
- MBTI acceptable as tool, not gospel truth
- Don't let type define identity (identity is in Christ)
- Use to understand how God wired you

**Interesting:**
- Russian authors applied socionics TO Christianity
- Jesus typed as LIE (Jack)
- Russian Orthodox Church typed as LSI (Maxim Gorky)

---

## [2026-04-15] ingest | Psychosophy compatibility research

**Action:** Researched psychosophy compatibility theory and Synthax of Love

**Raw sources created:**
- raw/psychosophy/psychosophy-compatibility-research.md — Synthax of Love, 4 Greek models, function compatibility

**Key findings:**
1. **Afanasiev's Synthax of Love** (2001) - main theoretical framework
2. **4 Greek love types:** Eros, Philia, Pseudophilia, Agape
3. **Function compatibility:** 2nd↔2nd most compatible, 4th↔4th challenging
4. **Research gap:** No large-scale statistical studies unlike Socionics
5. **Combined analysis:** Socionics + Psychosophy integration for better predictions

**4 Models of Relations:**
- Eros (cross 1st-3rd): High intensity, dramatic
- Philia (equality 1st-3rd): Balanced, friendship
- Pseudophilia (cross 1st-2nd): Deceptive similarity
- Agape (cross 2nd-3rd): Most stable, nurturing

---

## [2026-04-15] ingest | Scientific validation studies

**Action:** Researched scientific studies on socionics intertype relations

**Raw sources created:**
- raw/socionics/empirical-validation-studies.md — Comprehensive summary of 6 scientific studies

**Key studies:**
1. **Bukalov et al. (1998)**: 119 couples - 45% duality, 64% intra-quadra
2. **Filatova (2000)**: 105 families, 299 people - children dual to mothers (25.7%)
3. **Gulenko (1996)**: Temperament compatibility matrix
4. **Boukalov & Boyko (1992)**: Quadra sexual compatibility
5. **Reinin dichotomies validation**: Dynamic Socionics Center
6. **Modern Socionist survey (2007)**: 49 respondents rate intertype relations 3.81/5

**Key findings:**
- Duality confirmed as most common in stable couples (45%)
- Conflict rare in married couples (5%)
- Children tend to be dual to mothers, identical to fathers
- Suggests genetic basis for socionics types

---

## [2026-04-15] ingest | Compatibility scoring research

**Action:** Researched numerical scoring systems for intertype relations

**Raw sources created:**
- raw/socionics/intertype-relations-ratings.md — Star ratings (0-5) from Type•volution
- raw/socionics/intertype-mapper-scoring.md — Rank-based scoring (1-16) from Neocities Mapper
- raw/socionics/socion-app.md — Dating app using Socionics + empirical validation
- raw/socionics/opteamyzer-compatibility.md — Intensity concept for group compatibility

**Key findings:**
- Type•volution: Star ratings with/without subtypes (Duality ★★★★★, Conflict 0)
- Intertype Mapper: Rank system 1-16 where 1=best
- Socion.app: Real dating app with empirical research goals
- Opteamyzer: "Intensity" concept replaces subtypes
- socionics-core npm package: Open source 16×16 relation matrix

---

## [2026-04-15] ingest | All 16 Socionics type pages

**Action:** Created entity pages for all 16 Socionics types across 4 quadras

**Wiki entity pages created:**

**Alpha Quadra (Idealistic):**
- wiki/entities/ile-intuitive-logical-extrovert.md — ILE (ENTp)
- wiki/entities/lii-logical-intuitive-introvert.md — LII (INTj)
- wiki/entities/ese-ethical-sensory-extrovert.md — ESE (ESFj)
- wiki/entities/sli-sensory-logical-introvert.md — SLI (ISTp)

**Beta Quadra (Normative):**
- wiki/entities/sle-sensory-logical-extrovert.md — SLE (ESTp)
- wiki/entities/lie-logical-intuitive-extrovert.md — LIE (ENTj)
- wiki/entities/eie-ethical-intuitive-extrovert.md — EIE (ENFj)
- wiki/entities/lsi-logical-sensory-introvert.md — LSI (ISTj)

**Gamma Quadra (Pragmatic):**
- wiki/entities/see-sensory-ethical-extrovert.md — SEE (ESFp)
- wiki/entities/ili-intuitive-logical-introvert.md — ILI (INTp)
- wiki/entities/esi-ethical-sensory-introvert.md — ESI (ISFj)
- wiki/entities/lse-logical-sensory-extrovert.md — LSE (ESTj)

**Delta Quadra (Humanitarian):**
- wiki/entities/iee-intuitive-ethical-extrovert.md — IEE (ENFp)
- wiki/entities/eii-ethical-intuitive-introvert.md — EII (INFj)
- wiki/entities/see-sensory-ethical-extrovert.md — SEE (ESFp)
- wiki/entities/lii-logical-intuitive-introvert.md — LII (INTj)

---

## [2026-04-15] ingest | Socionics research

**Action:** Deep research on Socionics from bestsocionics.com

**Raw sources created:**
- raw/socionics/what-is-socionics.md — Official definition and summary
- raw/socionics/model-a.md — Model A theory (8 functions with properties)
- raw/socionics/information-aspects.md — 8 information aspects (white/black variants)
- raw/socionics/intertype-relations.md — Types of information exchange
- raw/socionics/reinin-traits.md — Additional dichotomies beyond Jung
- raw/socionics/subtypes-dcnh.md — DCNH subtype theory

**Wiki entity pages created:**
- wiki/entities/socionics-overview.md — Complete overview of socionics

**Key findings:**
- Founded by Aušra Augustinavičiūtė based on Jung's work
- 8 IM elements: Ti, Te, Fi, Fe, Si, Se, Ni, Ne
- Model A has 8 functions with 7 properties each
- 16 types organized into 4 quadras (Alpha, Beta, Gamma, Delta)
- Intertype relations describe information exchange patterns
- DCNH subtypes can change under environmental influence

---

## [2025-04-15] ingest | Psychosophy accentuations

**Action:** Researched psychosophy subtype system from BestSocionics

**Raw sources created:**
- raw/psychosophy/psychosophy-accentuations.md — Subtype system (8 types of accentuations per function)

**Key findings:**
- Each function can be accentuated based on one of 3 dichotomies
- 3 dichotomies: Strong/Weak, Result/Process, Introverted/Extraverted
- Creates 4 possible accentuations per function position
- Total: 16 possible subtype variations (4 functions × 4 accentuations)
- Imperative Socionics labels: "strong function", "dominant", "accentuated", "suppressed"

---

## [2025-04-15] ingest | Psychosophy deep research

**Action:** Deep research on psychosophy from internet sources

**Sources researched:**
- psychosophy.ru (official website)
- sites.google.com/view/psychosophy (Psychosophy Library)
- Personality Database Wiki

**Raw sources created:**
- raw/psychosophy/what-is-psychosophy.md — Official definition and summary
- raw/psychosophy/aspects.md — The four aspects (Will, Emotion, Logic, Physics)
- raw/psychosophy/first-function.md — First function properties ("hammer")
- raw/psychosophy/second-function.md — Second function properties ("river")
- raw/psychosophy/third-function.md — Third function properties ("ulcer")
- raw/psychosophy/fourth-function.md — Fourth function properties ("trifle")

**Wiki entity pages created:**
- wiki/entities/psychosophy-overview.md — Complete overview of psychosophy

**Key findings:**
- Afanasyev self-typed as LVFE (1L, 2V, 3F, 4E)
- 25th theoretical type exists (2-2-2-2) — harmony type
- Will is the most important aspect, affecting all others

---

## [2026-04-15] ingest | Remaining articles

**Action:** Ingested remaining temporistics.ru articles

**Raw sources created:**
- raw/temporistics/comet-in-brain-birth-of-temporistics.md — History of Temporistics creation by Dr. Radut

**Already existed (verified complete):**
- raw/temporistics/mystery-of-third-aspect.md — Article on the third aspect
- raw/temporistics/how-to-distinguish-author-from-critic.md — Article on distinguishing Past types

**Cleanup:**
- Removed leftover guru-eternity.md (duplicate of guru.md)

---

## [2026-04-15] ingest | All 16 temporistics types

**Action:** Fetched all remaining types from temporistics.ru via web archive

**Raw sources created:**
- raw/temporistics/khozyain-host.md — Host (1 Present) type
- raw/temporistics/mestnyi-local.md — Local (2 Present) type
- raw/temporistics/izgnannik-exile.md — Exile (3 Present) type
- raw/temporistics/gost-guest.md — Guest (4 Present) type
- raw/temporistics/kapitan-captain.md — Captain (1 Future) type
- raw/temporistics/rulevoi-steversman.md — Steersman (2 Future) type
- raw/temporistics/bezbiletnik-stowaway.md — Stowaway (3 Future) type
- raw/temporistics/passazhir-passenger.md — Passenger (4 Future) type
- raw/temporistics/guru-eternity.md — Guru (1 Eternity) type
- raw/temporistics/filosof-philosopher.md — Philosopher (2 Eternity) type
- raw/temporistics/obyvatel-philistine.md — Philistine (3 Eternity) type
- raw/temporistics/uchenik-student.md — Student (4 Eternity) type
- raw/temporistics/letopisets-chronicler.md — Chronicler (2 Past) type
- raw/temporistics/chitatel-reader.md — Reader (4 Past) type

**Wiki entity pages created:**
- wiki/entities/host-khozyain.md
- wiki/entities/local-mestnyi.md
- wiki/entities/exile-izgnannik.md
- wiki/entities/guest-gost.md
- wiki/entities/captain-kapitan.md
- wiki/entities/stewersman-rulevoi.md
- wiki/entities/stowaway-bezbiletnik.md
- wiki/entities/passenger-passazhir.md
- wiki/entities/guru-eternity.md
- wiki/entities/philosopher-filosof.md
- wiki/entities/philistine-obyvatel.md
- wiki/entities/student-uchenik.md

**Updated:**
- index.md — Added all 20 entity pages
- log.md — This entry

---

## [2026-04-15] ingest | Temporistics.ru full site ingestion

**Action:** Fetched and saved content from temporistics.ru via web archive

**Raw sources created:**
- raw/temporistics/theory-description.md — Full theory (5 sections on aspects and types)
- raw/temporistics/types.md — Type matrix and 6 tetra classifications
- raw/temporistics/author.md — Author (1P) detailed description with Winnie-the-Pooh analysis
- raw/temporistics/critic.md — Critic (3P) detailed description with Kafka, Wells examples
- raw/temporistics/guru.md — Guru (1V) detailed description with Ashley Wilkes example

**Wiki entity pages created:**
- wiki/entities/temporistics-overview.md — Complete overview of all 24 types
- wiki/entities/avtor-author.md — Author type entity page
- wiki/entities/kritik-critic.md — Critic type entity page
- wiki/entities/guru.md — Guru type entity page

**Methods used:**
- Web archive (web.archive.org) for fetching temporistics.ru content
- rentry.co for English introduction reference
- typologies.ru for additional context

---

## [2026-04-15] restructure | LLM Wiki reorganization

**Action:** Restructured repository into LLM Wiki pattern

**Changes:**
- Created `raw/` directories (temporistics, psychosophy, socionics, general)
- Created `wiki/` directories (concepts, entities, relations, sources)
- Moved source files to `raw/`
- Moved derived docs to `wiki/sources/`
- Created AGENTS.md (schema)
- Created index.md (catalog)
- Created log.md (this file)

---

## [2026-04-15] ingest | Typology documentation

**Action:** Created comprehensive typology documentation with internet research

**Files created:**
- wiki/sources/temporistics-detailed.md — Strategic level analysis
- wiki/sources/psychosophy-detailed.md — Operational level analysis
- wiki/sources/socionics-detailed.md — Tactical level analysis

**Sources researched:**
- Personality Database Wiki
- Socionics forums (Personality Cafe, Typology Central)
- Reddit r/Psychosophy
- BestSocionics.com
- Official temporistics.ru and psychosophy.ru

---

## [2026-04-15] ingest | Weight calibration research plan

**Action:** Created weight-calibration.md with empirical research methodology

**Content:**
- 6 candidate formulas to test
- 5-phase methodology (literature → expert → simulation → A/B → sensitivity)
- Open questions on compensation vs. hard-floor effect

---

## [2026-04-15] lint | Glossary expansion

**Action:** Created comprehensive glossary with disambiguation

**Files created:**
- glossary-core.md — Core terminology definitions
- glossary-extended.md — Extended disambiguation (60+ terms)

**Key findings:**
- "model" has 4 meanings (formal, information, Model A, mathematical)
- "function" has 3 meanings (psychic, mathematical, software)

---

## [2026-04-14] ingest | Translation of temporistics article

**Action:** Translated "Тайна третьего аспекта" by Dr. Radut

**File:** raw/temporistics/mystery-of-third-aspect.md

---

## [2026-04-14] ingest | Core documentation

**Files created:**
- main-idea.md — Theoretical foundations
- latent-process.md — Latent processes framework
- plan.md — Product and technical plan
- research-program.md — Validation framework

---
2026-04-24 - Added `psychosophy-quadras.md` with six quadra clusters and descriptive themes; synced index and related psychosophy pages.
2026-04-24 - Ingested `ukraine-military-specialties-current.md` and `.opencode/data/military-roles-current.md`; linked military-specialty-advisor to the current Ukrainian role catalog.
2026-04-24 - Expanded the Ukrainian military catalog with branch-specific role families and updated military-specialty-advisor matching hints.
2026-04-24 - Added `esco-typology-mapping.md` describing the ESCO → work features → typology fit pipeline.
2026-04-24 - Added `composite-profile-sli-elvf-vpnb.md` with a user-specific composite profile and role recommendations.
2026-04-24 - Added `socionics-function-dichotomies.md` and linked it into the composite profile to support a deeper Model A breakdown.
2026-04-24 - Added `socionics-plus-minus-signs.md` to record the source-backed theory of plus/minus function signs before any type-specific assignment.
2026-04-24 - Added `socionics-reinin-dichotomies.md` and expanded the composite profile with system boundaries, school disagreements, and traceable applied conclusions.
2026-04-24 - Ran ingest sync pass: verified raw/wiki coverage, added missing `typology-best-architecture.md` catalog entry, and updated index statistics to current file counts.
2026-04-24 - Corrected the SLI Model A stack in `composite-profile-sli-elvf-vpnb.md` and updated dependent Socionics interpretations.
2026-04-24 - Added `civilian-career-advisor` and `.opencode/data/civilian-career-roles.md` for civilian profession recommendations analogous to the military specialty advisor.
2026-04-24 - Ingested `.opencode/data/civilian-career-roles.md` into `wiki/sources/civilian-career-role-families.md` and updated index statistics.
2026-04-24 - Added `emotion-vs-ethics-boundary.md` to separate Psychosophy Emotion from Socionics Ethics and linked it from latent-process and the composite profile.
2026-04-24 - Expanded `emotion-vs-ethics-boundary.md` with expert web research from Wikisocion, BestSocionics, and Afanasyev sources; clarified that ЧЭ is not inner emotion and 1E is not Fe strength.
2026-04-24 - Deepened `composite-profile-sli-elvf-vpnb.md` Temporistics section: clarified 1В as self-generated meaning/ideology, 2П as operational memory, 3Н as real-time chaos risk, and 4Б as externally framed future objectives.
2026-04-24 - Added Russian and Ukrainian versions of the composite profile: `composite-profile-sli-elvf-vpnb-ru.md` and `composite-profile-sli-elvf-vpnb-uk.md`; added language switch links.
2026-04-24 - Added `third-present-exile-latent-process.md` and updated composite profiles to treat 3Н as place/belonging/contact with the real present, not merely real-time chaos.
2026-04-24 - Added `typology-code-conventions.md` and separated English/Russian/Ukrainian abbreviations: ELVF/EPNF, ЭЛВФ/ВПНБ, ЕЛВФ/Вч-Ми-Тп-Мб.
2026-04-24 - Extended code conventions to Socionics localization: SLI/СЛИ/СЛІ, with ISTp legacy notation and ISTP as approximate MBTI-like analogue only.
2026-04-24 - Added explicit Temporistics tetra role explanation to composite profiles: Conductors/Проводники/Провідники as Future+Eternity mission-bearing direction.
2026-04-24 - Added explicit typological group-membership recommendation layer to composite profiles: Delta quadra, 1st Psychosophy quadra, and Conductors tetra.
2026-04-24 - Corrected Psychosophy group naming across wiki: replaced source-unsafe “Purification/Очищение” as a group name with “1st sexta / 1st quadra (unofficial grouping)” and added caveats that sextas/quadras are not original Afanasyev terminology.
2026-04-24 - Added `compatibility-level-boundaries.md` to define project boundaries between Strategic/Temporistics, Operational/Psychosophy, and Tactical/Socionics compatibility and prevent cross-typology construct collapse.
2026-04-24 - Added `sociology-researcher` agent and `sociological-compatibility-analogues.md` to map Strategic/Operational/Tactical compatibility to life course, role theory, household labor, symbolic interactionism, and conversation analysis as sociological bridges.
2026-04-24 - Added `neuroscience-researcher` agent and `neuroscience-compatibility-bridges.md` to map Strategic/Operational/Tactical compatibility to DMN/prospection, executive control/salience/regulation, and social cognition/conversation synchrony as neuroscience bridges.
2026-04-24 - Updated `plan.md` to align with current methodology: level-specific primary typologies, provisional scoring, sociology/neuroscience as secondary layers, typology code policy, and downstream advisor boundaries.
2026-07-23 - Added trilingual `music-style-catalog-and-psychosophy-emotion` pages (English, Russian, Ukrainian): framed a full music-style catalog as research material for a provisional two-family hypothesis — result-oriented musical functions (1E/4E) and process-oriented musical functions (2E/3E). The pages explicitly prohibit genre-to-type inference and set a context-first validation protocol.
2026-07-20 - Replaced Temporistics relation display labels with 24 trilingual archetypal names modeled on the narrative style of the source-backed tetrads; retained signatures and mechanism descriptors as the research layer and updated the naming audit and index.
2026-07-20 - Expanded `adequate-compromise-ru.md` with green/yellow/red decision zones and five explicit no-compromise boundaries: truth and fidelity, consent and safety, shared-life structure, reciprocity, and demonstrated capacity to keep and repair agreements.
2026-07-20 - Added `adequate-compromise-relations-all-typologies-ru.md`: classified all 14 Socionics relations and all 17 reciprocal Psychosophy/Temporistics signature families into A/B/C compromise zones, with mandatory reverse-direction checks and no-compromise gates.
2026-07-20 - Corrected Psychosophy relation-name mappings: `1324` is Processional Agape, `4321` is Full Agape, `2143` is Full Pseudophilia/Quasi-eros, and `1243`/`2134` are Upper/Lower Philia; regenerated matrix codes and synchronized the compromise page.
2026-07-20 - Clarified the ontology of intertype relations: a relation belongs to a pair of person types, while four-digit Psychosophy/Temporistics signatures are derived relationship codes rather than individual types; added pair examples and directional notation.
2026-07-20 - Simplified the Russian compromise overview: replaced signature-first explanations with a visual two-person support example, plain-language relation mechanisms, and researcher-only technical codes placed last.
2026-07-26 - Clarified `latent-process.md`: in the Before We Build hypothesis, analysis and synthesis are a general operational latent process expressed through all four Psychosophy aspects—Logic, Will, Emotion, and Physics—not only through formal logical reasoning; explicitly separated this project reconstruction from a validated Psychosophy discovery.
2026-07-26 - Added `operational-compatibility-ru.md` as the canonical Russian synthesis of the operational compatibility level: intention-to-action cycle, analysis/synthesis across Will, Logic, Emotion, and Physics, positional modes, pair contacts, criteria for an amendable joint-action system, observable markers, rival explanations, practical conversation questions, and strict non-verdict caveats. Linked it from the Russian main idea, level-boundary page, Afanasyev resource model, and index.
2026-07-26 - Added `neural-correlates-analysis-synthesis-ru.md` and its derived evidence ledger `neural-correlates-analysis-synthesis-2026.md`: a cautious, domain-specific map of neural correlates for reasoning, decisions, and emotion regulation. It explicitly rejects one-region/one-process and brain-type inferences, and records fMRI/PET measurement limits.
2026-07-26 - Extended `neural-correlates-analysis-synthesis-ru.md` with the Psychosophy Physics domain: separated multi-step logistics planning, spatial navigation, and interoception/bodily constraints; added source-led caveats that none is a neural marker of a typological aspect.
2026-07-26 - Extended `neural-correlates-analysis-synthesis-ru.md` with a strategic/Temporistics research bridge: kept formal deduction, induction, and abduction distinct from episodic past/future simulation; added a task matrix and recorded that a mature neural map of abduction was not found.
2026-07-26 - Added a three-level compatibility physiology hypothesis to `neural-correlates-analysis-synthesis-ru.md`: strategic temporal construction, operational resource/control regulation, tactical interactional coordination, plus stress and recovery as cross-level constraints. Explicitly rejected similarity/synchrony as a compatibility verdict and proposed consent-based behavioral task measures.
2026-07-26 - Adopted the four-level compatibility architecture: a primary spiritual-moral/foundational level plus three secondary typological research levels (strategic/Temporistics, operational/Psychosophy, tactical/Socionics). Added canonical English, Russian, and Ukrainian architecture pages; synchronized the main idea, level boundaries, project framing, test-result guides, compromise model, simulator wording, README, and index. Explicitly prohibited treating the foundational level as a fourth typology, automated score, spiritual rank, or inference about salvation and human worth.
2026-07-26 - Superseded the Christian-only core framing with a universal research architecture for any two people. Renamed the universal foundational level to value-moral / ценностно-нравственный / ціннісно-моральний; added trilingual canonical pages with domain contracts, evidence classes, compatible-difference categories, non-negotiable conflicts, and safety gates. Reclassified the Christian relationship/family model as the first developed worldview/domain application, updated AGENTS.md through the controlled `.agent-learning` governance loop, and synchronized README, index, positioning, main-goal, level-boundary, test-reading, compromise, simulator, and Christian-specialization pages.
2026-07-26 - Added a trilingual project-owner observation to the Psychosophy Physics pages: logistical tasks may be difficult for 4F and may become manageable through a concrete 1F demonstration. Recorded it as a testable hypothesis rather than an established fact and added rival explanations plus before/after observable markers.
2026-08-30 - Enhanced clarity and accessibility across core wiki pages: (1) Added intuitive ship expedition analogy and real-world scenario (pair planning a relocation / joint venture) to `four-level-compatibility-architecture-ru.md`; (2) Created `typology-disambiguation-guide-ru.md` explaining cross-system false cognates (Воля vs ЧС, Эмоция vs Этика, Будущее vs БИ) with paradoxical profiles (LII+1E, SLE+4V, ILI+4F) and diagnostic checks; (3) Added concrete behavioral breakdowns of adequate compromise (form concession without structural betrayal for dominant, processing, and vulnerable functions) to `adequate-compromise-ru.md`; (4) Synchronized `typology-reconceptualization-ru.md` and `index.md`.

---

## [2026-08-30] migration | Multilingual clarity and epistemic hardening

**Action:** Completed the repository-wide clarity migration approved by the project owner.

**Result:**
- Consolidated the audited baseline of 206 language groups into 199 active/historical groups and completed all 199 EN/RU/UK triads: 597 wiki pages, 0 missing locales, and 0 duplicate locales.
- Established one four-level architecture: value-moral foundation, strategic Temporistics, operational Psychosophy, and tactical Socionics; context remains cross-cutting and safety remains a mandatory constraint.
- Rebuilt the central reader route, evidence walkthrough, validation program, measurement roadmap, core/extended glossaries, and Christian application boundary.
- Removed the seven human-simulation track groups and retired Digital Twin/Simulation Engine terminology from active content.
- Removed operational compatibility percentages, weights, formulas, high/medium/low pair verdicts, and type-based career or military assignment; retained only qualitative conversation maps and prerequisites for possible future measurement research.
- Migrated every wiki page to `stable-slug-{en,ru,uk}.md`, updated repository links, and recorded 188 path mappings plus 7 removed paths in `wiki/slug-migrations.json`; no redirect stubs were created.
- Added mandatory multilingual frontmatter, synchronized section/claim/caveat/source IDs, source-summary assessment boundaries, a generated language-neutral index, and `reports/wiki-migration-inventory.json`.
- Added standard-library validation, link, claim-language, index, inventory, migration, and section-ID tooling with CI coverage and acceptance fixtures.
- Preserved existing files under `raw/` unchanged and added only `raw/README.md` to explain the boundary between archived sources and the current BWB position.
- Updated project skills and OpenCode agents through the controlled learning loop so future work cannot silently restore deterministic typing, one-language wiki pages, role assignment from type, human simulation, or premature scoring.

---

## [2026-08-30] terminology | Type as perception and experience organization

**Action:** Synchronized the owner-approved positive definition of a
typological type across the active repository.

**Result:**
- Defined a type in Before We Build as a model hypothesis about a pattern of
  perception and experience organization, not a personality type or kind of
  person.
- Kept `type pattern` and `latent-process hypothesis` as the technical layers
  and separated both from the whole personality and direct observations.
- Recorded a possible natural predisposition as a further unvalidated research
  hypothesis, not established biological innateness; learning, role, culture,
  state, stress, and context remain rival explanations.
- Preserved distinct mappings for Socionics information modeling,
  Psychosophy analysis/synthesis/action organization, and Temporistics
  abductive/inductive/deductive temporal-existential structuring.
- Updated the canonical, orientation, methodology, system-overview, and
  public-figure protocol triads; synchronized relevant OpenCode agents through
  the controlled `.agent-learning` loop.
- Added a strict claim-language regression rule and unit fixture, regenerated
  the index and migration inventory, and preserved all `raw/` sources without
  modification.

---

## [2026-08-30] ontology | Socionics as partial reality modeling

**Action:** Implemented the owner-approved reconstruction of Socionics aspects
as revisable content–operation hypotheses for partial models of one shared
reality.

**Result:**
- Added an Augustinavičiūtė provenance record and a trilingual source summary
  covering information metabolism, *On the Dual Nature of Man*, and
  Static/Dynamic without copying full protected texts.
- Recorded the static/dynamic conflict between the archived aspect table and
  the attributed founder-source layout; preserved the existing raw file.
- Added the canonical `socionics-reality-modeling` EN/RU/UK triad with the
  chain reality → selection → partial representation → inference/prediction →
  feedback → update and eight explicitly revisable BWB operation definitions.
- Separated aspect content, aspect operation, Model A position mode, and
  observable trace across the core, glossaries, Model A, relations, test
  methodology, historical notices, and applied SLI profile.
- Made `scripts/normalize_entity_triads.py` the canonical generator for all 16
  Socionics type groups; regenerated all 48 pages as eight-row operation ×
  position-mode process maps and corrected their stacks to the canonical table.
- Rebuilt the Socionics test specification around selection, compression,
  inference, updating, four parallel microtask families, separate operation
  and position evidence, and conditional Model A output.
- Added strict language rules against treating an aspect as an ability, brain
  module, innate essence, or established channel, plus regression tests for all
  16 stacks and three-language page generation.
- Updated `AGENTS.md` and the Socionics, relations, test, master, and research
  agents through the `.agent-learning` log → proposal → review workflow.

---

## [2026-08-31] documentation | Plain-language Socionics dimensionality example

**Action:** Expanded the active `socionics-function-positions` EN/RU/UK triad
with a plain-language bridge from dimensionality to latent reality modeling.

**Result:**
- Explained dimensionality through an internal-navigation metaphor as a
  research hypothesis about the breadth and stability of operation transfer,
  not intelligence, competence, or measured capacity.
- Added one synchronized shared-trip example using the proposed `Te` operation
  across all eight Model A positions.
- Paired every illustrative trace with a question that tests repetition,
  transfer, support, pressure, or a rival explanation.
- Raised the synchronized semantic and reviewed versions to `3` and added the
  `dimensionality-may-describe-operation-transfer-breadth` research claim.


---

## [2026-09-06] documentation | Reader-focused wiki editing and site rendering

**Action:** Convened the scientific-narrative editorial roles at the user's
request and revised eight complete EN/RU/UK groups (24 pages): start-here,
main-idea, four-level-compatibility-architecture, latent-process, and all four
compatibility levels.

**Result:**
- Introduced concepts through concrete situations, explained specialist terms,
  and preserved the shared section IDs, examples, claims, and caveats.
- Corrected categorical operational-process language to research hypotheses
  and explicitly separated the Christian interpretation from the universal
  core; raised that triad's semantic version after review.
- Fixed site-wide paragraph wrapping, list rendering, localized link labels,
  navigation paths, duplicate article titles, and the cramped reading column.
- Added HTML regression coverage and built all 627 pages locally. External
  publication was not performed.
- Recorded the editorial findings and scope in
  `reports/readability-collegium-2026-09-06.md`. Readability lint is treated as
  an auxiliary check, not evidence from a real reader study.


---

## [2026-09-06] agents | Research-grounded naturalness and style reviewer

**Action:** At the user's explicit request, studied primary research abstracts
and relevant NIST report sections before adding `naturalness-style-reviewer`.

**Result:**
- Recorded four sources and access limits in a dated raw intake register;
  added the synchronized `ai-text-style-evidence` EN/RU/UK source summary.
- Added a read-only explanation-team agent for concrete editorial defects,
  preserving scientific meaning and declining unsupported authorship scores.
- Integrated the sixth role into SNIL after editing and before the final
  epistemic and reader-panel passes; updated master and organization routing.
- Completed the controlled observation → proposal → independent source/caveat
  review → patch loop and a separate four-passage behavior exercise.
- The exercise preserved effective prose and necessary caveats; it is not an
  empirical reader study. OpenCode CLI is not installed in this environment;
  runtime discovery there is unverified. Manifest validation and delegated
  instruction execution are checked separately.


## [2026-09-06] integration | Prepare readability changes for GitHub

Integrated the readability and naturalness-review work with upstream
`1d0c8b5` before pushing. Preserved the compatibility-history triad, the updated
SNIL runtime/reference, and generated-link deployment checks. Kept the upstream
wiki-root URL API while adding readable labels and paragraph rendering.
All 79 tests, wiki validations and skill validation passed after integration;
the existing untracked reports/archive material is outside this commit.


## [2026-09-06] automation | Audit readability across the public wiki

Changed the readability check's default corpus to the same wiki page loader
used by the site builder. Empty default discovery now fails; published pages
are not excluded by generic filenames. Explicit source-file checks remain
supported, and CI retains the original source narrative check.
Both quality CI and the deployment workflow now run the strict public-wiki
check and upload a JSON report, including on failure. Publication stops when
the readability gate fails. Checker and deployment workflow changes also
trigger the deployment workflow.
Fixed false positives for bold sentence openings and the caution "Avoid claims
about"; split two long English sentences without changing their claims.
Added five regression tests for corpus coverage, empty discovery, explicit
source checks, formatting, and caution versus assertion.
Validation: all 84 tests and all mandatory wiki checks passed. The complete
633-page audit passed with a minimum SNS of 78.5, zero errors, and 443 editorial
warnings. These are heuristic checks, not measured reader comprehension.
Changes were validated locally; no remote workflow or publication was run.


## [2026-09-06] maintenance | Agent organization cleanup

- Audited 53 project agents; explicit modes, synchronized reporting structure and generated complete roster.
- Removed contradictory coordinator instructions and undocumented scheduling claims; clarified deliverable owners and on-demand lifecycle.
- Added organizational regression checks to the existing agent linter and tests; permission enforcement remains runtime-unverified.
- Evidence: reports/agent-organization-audit-2026-09-06.md and matching .agent-learning log/proposal/review.

## [2026-09-06] maintenance | Shared agent core and runtime adapters

- Extracted 53 canonical roles and neutral registry under .agents; generated OpenCode V1 and Codex standalone-agent adapters from one source.
- Preserved role content, OpenCode model choices and governance; Codex inherits session models and uses the main session as entrypoint.
- Added deterministic generation, drift checks, native TOML tests and conservative output ownership checks; updated active authoring pointers and wiki source scanning.
- Evidence: reports/agent-core-adapters-2026-09-06.md and matching .agent-learning records.

## [2026-09-06] review | Agent architecture pre-commit verification

- Compared the shared core and adapters with primary Anthropic, OpenAI and OpenCode guidance; recorded scope and runtime/evaluation limits.
- Independent adapter_review identified read-role persistence mismatches; fixed owner-write handoffs and parser validation, then passed re-review.
- All 110 tests and required local quality checks passed. GitHub Actions is the configured CI; no GitLab remote or pipeline is present.
- Evidence: reports/agent-best-practices-review-2026-09-06.md.


## [2026-09-06] research | First compatibility research catalog

- Added a catalog hub and three source collections in synchronized EN/RU/UK: 24 distinct peer-reviewed publications on close relationships, friendship/teamwork, prediction, and relationship interventions.
- Each card includes a publication link, question, design/sample information where verified, accessible findings, access depth, limits, and explicitly proposed BWB research uses. Negative results and conflicting similarity findings remain visible.
- Connected all history-language peers to the catalog; preserved the initial bibliography in a new raw source ledger and recorded searches/access in research/compatibility-catalog/. This is a selected historical seed set, not an exhaustive systematic review or typology validation.
- Bounded independent provenance review checked three primary abstracts and sampled translation/inference boundaries; clarified the Dyrenforth denominator and Hawkins effect-size wording. See reports/compatibility-catalog-review-2026-09-06.md for limits.
- Regenerated the index and migration inventory. Validation: 110 tests passed; required strict wiki, section, link, claim, index, inventory, adapter, linter, readability, and whitespace checks passed locally. Publication was not performed.

## [2026-09-06] review | Research architecture assessment

- Assessed the available knowledge, empirical, measurement, agent, and publication architecture with three bounded AI specialist reviews and primary methodological sources.
- Recorded implemented strengths, gaps between specifications and evidence, instrument/status inconsistencies, and a proposed route to one reproducible study. Recommendations remain proposals.
- Baseline verification: 110 tests and all executed strict wiki, section, link, claim, index, inventory, adapter, linter, readability, and whitespace checks passed locally.
- Evidence: reports/research-architecture-assessment-2026-09-06-ru.md. Existing wiki, research instruments, agent instructions, and workflows were not changed by this assessment.

## 2026-09-07 — Explicit six-child SNIL execution

Updated the scientific-narrative skill and architecture reference to require six distinct completed child reviews in full mode, explicit dispatch, waves and an execution ledger. Verified six actual role-specific returns on an immutable short fixture; 110 tests and all blocking repository checks passed. Bundled skill validator was unavailable because PyYAML is missing. See `reports/snil-independent-launches-2026-09-07.md` and the matching agent-learning proposal/review.

## [2026-10-01] research | Migraine, forecasting and first Future

- Preserved the user's apparent association as an unquantified hypothesis in a new dated raw source register; no participant identities or health records collected.
- Added a reviewed EN/RU/UK source-summary group with six external references, mixed/null interoception findings, source access limits, and distinctions between external forecasting, future orientation, physiological prediction and own-attack warnings.
- Added a proposed research route with separate H1/H2/H3 tests, independent/blinded measures, comparison groups, rival explanations and consent boundaries. Connected all Captain peers and regenerated the catalog/inventory.
- Bounded AI clinical and Temporistics reviews informed ingestion; root reviewed triad equivalence. See reports/migraine-forecasting-ingest-review-2026-10-01.md. Full unittest baseline: 105/110 passed, five pre-existing Windows migration-path errors; strict content checks passed.

## [2026-10-01] maintenance | Cross-platform quality checks

- Fixed Windows migration failures by separating POSIX repository links from native filesystem paths and treating regex replacement destinations as literal text.
- Made agent tooling and test fixtures explicitly UTF-8; generated adapters use LF. Added cross-host path, literal-backslash, multilingual CRLF and legacy-console regression coverage. Symlink protection tests skip only Windows missing-symlink-privilege error 1314.
- Expanded wiki-quality CI to Ubuntu, macOS and Windows, using the setup-python interpreter and distinct report artifact names. Native Windows validation: all 114 tests and required content/adapter/readability checks passed, without UTF-8-mode overrides. Remote macOS/Linux/Windows CI has not been executed in this session.

## [2026-10-23] application | Plain-language church music reader

- Added `applications/biblical-compatibility/themes/music-tastes-in-church.md`, a Ukrainian reader page with a short welcome, four everyday descriptions of musical experience, 12 illustrative church situations, and optional research details in collapsible blocks.
- Kept the invitation to make room for different tastes warm and distinct from criticism of ministers. Separated Christian pastoral care from the unverified Psychosophy explanation; retained context, no typing by genre, and no inference about spiritual maturity.
- Linked the reader from the application README and retained the existing research article. Bounded AI pastoral and lay-reader editorial reviews informed the final wording; no testing with actual church readers was performed.
- Validation: 120 unit tests passed using a writable temporary directory after incorporating the published cross-platform fixes; strict wiki, section, link, claim, index, adapter, agent-linter and readability checks passed. Regenerated the migration inventory for the new application link and regenerated the unchanged wiki catalog.

## [2026-10-30] research | Future positions and age of church-ministry recipients

- Preserved the user's unquantified observation: proposed 1F/4F association with youth ministry and 2F/3F with older-adult ministry. The user confirmed church context; counts, typing method and counterexamples remain unknown.
- Added a reviewed EN/RU/UK source-summary group, dated source ledger and proposed research route. Five primary studies provide adjacent findings and rival explanations, without directly testing the typological grouping. Access is limited to abstracts and indexed primary-source excerpts.
- Distinguished the archived 3F contact recommendation from serving older adults, and kept ministry choice separate from calling, ability, spiritual maturity and type inference. Independent AI domain, literature, wiki and methodology work informed the ingestion; no participant study occurred.
- Updated localized overview links and regenerated the catalog and inventory. All 120 tests and required content, adapter, linter and readability checks passed. Built and visually inspected the local EN/RU/UK pages; generated-link verification passed with actual companion-site assets. Review details: `reports/future-ministry-age-ingest-review-2026-10-30.md`.

## [2026-10-30] research | Working explanation through ministry format

- Extended the ministry-age source-summary triad to version 2 with a separately identified format hypothesis, conditional position scenarios, four imagined counterexamples and conditions that would weaken the explanation.
- Preserved the assistant/specialist origin in a new raw follow-up register; the original observation register remains unchanged. Distinguished the Present analogy, BWB reconstruction and unmeasured connection between ministry format and beneficiary age.
- Extended the proposed research route with separate H1/H2 questions, independent format assessment, position-specific predictions and a possible age-by-format vignette module. No participant study was started. Review details: `reports/future-ministry-format-hypothesis-review-2026-10-30.md`.
- Validation: all 120 repository tests and required wiki, source, adapter, linter and readability checks passed. Updated sections were visually checked in EN/RU/UK; the static build and generated links passed with the actual companion-site files. These checks do not validate the proposed association or mechanism.

## [2026-11-21] research | Music preferences and Psychosophy Emotion evidence

- Updated the three music and Emotion articles with a published comparison of expert-assigned 1E/4E and 2E/3E groups. Recorded the communication correlations, scale reliability, and limits of the sampling and classification methods.
- Added primary research on four observable listening or expression behaviors, on musical choices for different purposes, and on the timing of brain responses during music listening. None of the reviewed studies measured musical behavior, brain physiology, and Psychosophy Emotion position together.

## [2026-11-22] research | Emotion processing and Psychosophy evidence review

- Added a Russian-language systematic overview and a machine-readable search ledger. Screened 469 unique PubMed records and retained 94 reviews including those found through supplementary routes.
- Searched separately for primary Psychosophy studies. Recorded the reported communication questionnaire contrast between 1E/4E and 2E/3E, the descriptive figures for individual positions, and the unavailable 2026 report.
- Linked the review from all three language versions of the music and Emotion article.

## [2026-11-25] editorial | README and Start Here

- Simplified the README introduction and edited the English, Russian, and Ukrainian Start Here pages for clarity. Preserved links, claim statuses, and the limits on diagnosis, compatibility, and evidence for a natural predisposition.

## [2026-11-25] editorial | Main Idea and Four-Level Compatibility Architecture

- Edited both EN/RU/UK groups for clarity. Kept the relocation example, links, claim statuses, the limits of the typological hypotheses, and the priority of safety.

## [2026-11-29] editorial | SNIL Pilot on composite-intertype-combinatorics and 217-triad roadmap

- Rewrote `wiki/concepts/composite-intertype-combinatorics-{en,ru,uk}.md` (`semantic_version: 2`) in popular-science prose via the full 6-role SNIL collegium (Waves A, B, and C, with Wave C re-verification on `v2-final-r2`). Kept all combinatorics (`9,216`, `84,934,656`, `42,471,936`, `42,462,720`, `8,064`, `2.55 billion`), explicit analogy failure boundaries, the 5-step BWB inference separation, and the universal-core vs applied-track distinction.
- Published the 9-section Stage 0 SNIL pilot report in `reports/snil-pilot-composite-intertype-combinatorics-2026-11-29.md` and the complete 217-triad (651-page) 8-phase roadmap in `reports/wiki-popular-science-snil-roadmap-2026-11-29.md` (with Stage 0 marked complete).
- Verified index/inventory regeneration and the full `.github/workflows/wiki-quality.yml` and unit-test suite.

## [2026-12-15] editorial | Wiki readability in English, Russian and Ukrainian

- Edited all 648 active pages in 216 language groups with the readability editor instructions. Reviewed the historical group without changing it. Preserved original source files and questionnaire wording.
- Updated nine groups to distinguish project hypotheses from source findings, reconcile selected references and flag a counting discrepancy. See the [review report](reports/wiki-readability-2026-12-15.md) for evidence, diagnostics and remaining differences between languages.
- Regenerated the wiki catalog and migration inventory.

## [2026-12-15] editorial | Comprehension after one reading

- Added a first-reading self-check to the readability editor and synchronized the generated adapters.
- Revised all 648 active wiki pages. Left the three historical pages intact. Added concrete examples, explained alternative interpretations and restored the missing header in 48 tables without changing their data.
- Updated four groups to clarify a research proposal and discrepancies in source summaries. Regenerated the catalog and inventory. The [review report](reports/wiki-first-reading-2026-12-15.md) records examples, checks and unresolved source differences. No readers participated.

## [2026-12-16] editorial | More ways to read wiki articles

- Added optional multimodal explanations to the readability editor and rebuilt the four adapters.
- Added reading routes for 216 active groups on the website and device-based speech controls. Ten groups now include a fictional conversation, a diagram and a question with a separate explanation in English, Russian and Ukrainian.
- Revised four research summaries and two project descriptions. Regenerated the catalog and inventory. The [review](reports/wiki-reading-options-2026-12-16.md) links to the examples, source checks and limits of testing.

## [2026-12-16] editorial | Interactive stories

- Added ten [illustrated stories](https://before-we-build.github.io/wiki/stories-en.html#episodes) in English, Russian and Ukrainian. Each of the twenty turns gives two choices with separate explanations. Readers can compare both, skip ahead or open the article. Four stories link to the original studies.
- Added three optional sliders for the moving quote, the last bus and a pair’s mean change in switching delay. The stopwatch exercise uses invented numbers. The website stores only the IDs of explored turns for the browser tab.
- Updated the [readability editor](.agents/roles/readability-editor.md) and its generated adapters. Reviewed the distinction between an observation and an inference. Tested the story navigation, disclosures, translations and calculations. Comprehension, recall and interest have not been measured with readers.

## [2026-12-22] research | Draft protocol for a rater agreement study

- Added a draft, unregistered [protocol](research/studies/future-position-agreement/protocol-ru.md) and [rubric](research/studies/future-position-agreement/rubric-ru.md) to test whether trained raters agree on the proposed Future position. The migraine and ministry hypotheses depend on this measurement. No data have been collected.
- Added English versions for reviewers and an unsent [letter](research/outreach/psychometrician-protocol-review.md) asking a psychometrician to criticize the protocol.
- Added the analysis code with tests, and a simulation behind the proposed sample of 100 interviews and four raters.
- Corrected the review and validation status in the READMEs, and added citation metadata and licenses.

## [2026-12-23] research | Luddism, neo-Luddism, and third Future hypothesis

- Preserved the user's clarified conceptual hypothesis connecting Luddism / neo-Luddism (protective resistance to automation and AI driven by fear of losing control, human agency, and a rightful place in an imposed future) with third Future (`3F` / `3Б` / `3Мб`, Stowaway / Безбилетник / Безквитник) in `raw/general/2026-12-23-luddism-third-future-source-register.md`; no empirical participant counts were claimed.
- Added the synchronized EN/RU/UK source-summary group `wiki/sources/temporistics-third-future-luddism-hypothesis-{en,ru,uk}.md` reviewing archived Temporistics motifs (zero authorial Future-technology claims; tension between uncontrollability dread and fear of being "thrown off the ship") alongside seven historical, sociological, and psychological publications (Hobsbawm 1952; Nichols, Logan & Garcia 2025; Kellogg, Valentine & Christin 2020; Dietvorst, Simmons & Massey 2015, 2018; Wang & Wang 2022; Granulo, Fuchs & Puntoni 2019), with explicit abstract/metadata access limits.
- Updated `wiki/concepts/temporistics-future-technology-attitudes-{en,ru,uk}.md` (v3) and `wiki/entities/stowaway-bezbiletnik-{en,ru,uk}.md` (v2) to stop grouping historical/sociological Luddism with technological backwardness, localize Future position codes (`1F–4F`, `1Б–4Б`, `1Мб–4Мб`), and add explicit labor/HR non-inference guardrails; linked the new group from `temporistics-overview-{en,ru,uk}.md`.
- Added a proposed verification route in `research/instruments/luddism-third-future-hypothesis-2026-12-23.md` requiring Stage-0 rater-agreement clearance on technology-redacted interviews, five-factor separation of economic defense, ethical boundaries, digital unfamiliarity, agency-protective refusal, and anxious FOMO adoption, incremental validity checks over Big Five traits and `AIAS`, and a four-cell anti-unfalsifiability matrix for `H1` versus `H3`. Review record: `reports/luddism-third-future-ingest-review-2026-12-23.md`.

## [2026-12-27] research | The third function and theorizing

- Recorded the [original observation](raw/general/2026-12-27-third-function-theorizing-hypothesis.md) from Psychosophy and Temporistics. The proposed scope covers all typologies that preserve the meaning of Afanasyev’s four positions.
- Added the [hypothesis](wiki/concepts/afanasyev-third-function-theorizing-hypothesis-en.md) in English, Russian and Ukrainian. The article distinguishes building a general explanation from delaying action and describes how to compare the third position with the other three. No participant data accompanied the proposal.
- Linked all three versions from the discussions of attention in both systems and regenerated the catalog and inventory.

## [2026-12-27] research | Eternity in the first two positions and the search for a unifying principle

- Recorded the [original proposal and its extension to both positions](raw/general/2026-12-27-high-eternity-unifying-principle.md). The [new article](wiki/concepts/temporistics-high-eternity-unifying-principle-en.md) distinguishes noticing shared structure, choosing what it means and testing whether the pattern holds in a new case. No comparative results accompanied the proposal.
- Linked the hypothesis from the Temporistics overview and both archetype entries, [Guru](wiki/entities/guru-en.md) and [Philosopher](wiki/entities/philosopher-filosof-en.md), in English, Russian and Ukrainian. Regenerated the catalog and inventory.

## [2026-12-27] research | High Physics and bodily experience

- Recorded the [original observation](raw/general/2026-12-27-high-physics-bodily-experience.md) and added a hypothesis about both 1F and 2F to the [Physics overview](wiki/sources/psychosophy-physics-functions-en.md) in English, Russian and Ukrainian.
- Used the courtyard example to show how touch and the feeling of movement can change a decision. The proposed comparison considers each high position separately. No comparative data accompanied the observation.

## [2026-12-29] sources | Tetrads and overlapping eras in Temporistics

- Recorded the [school’s outline of three eras](raw/temporistics/2026-12-29-tetrad-eras.md) and added it to the [Temporistics overview](wiki/entities/temporistics-overview-en.md) in English, Russian and Ukrainian. The outline gives no dates or rule for assigning generations to tetrads.

## [2026-12-29] research | Historical order of tetrad motifs, 1526–2025

- Added a [source register](raw/general/2026-12-29-tetrad-history-sources.md), [30 document summaries, analysis and reproducible checks](research/studies/tetrad-history-1526-2025/README.md) and a [trilingual research appendix](wiki/concepts/temporistics-tetrad-history-en.md). Only one of 14 observed changes followed the proposed six-step order. Political texts provide no direct measurements of generational experience.

## [2026-12-29] research | Tetrad motifs across five fields, 1526–2025

- Recorded a [plan before coding](research/studies/tetrad-domains-1526-2025/protocol.md) and compared [100 short descriptions](research/studies/tetrad-domains-1526-2025/cards.md) of philosophy, Western Christianity, visual art, science and technology. In 25 changes between adjacent coded examples, seven followed the proposed order and six went one step back.
- Published the [timeline and reproducible comparisons](research/studies/tetrad-domains-1526-2025/README.md) and linked a [trilingual appendix](wiki/concepts/temporistics-tetrad-domains-en.md) to the earlier study. The additional comparison of overlapping eras came after coding. Selection, wording and missing observations limit historical interpretation.

## [2026-12-29] research | Time offsets between five fields, 1526–2025

- Reused the archived ratings in a [retrospective comparison](research/studies/tetrad-lags-1526-2025/README.md) across all 20 directions and four quarter-century offsets. Three of 84 comparisons with changes on both sides shared the same transition. The observed inventory allows at most one exact match per pair at a fixed offset.
- Added a [trilingual appendix](wiki/concepts/temporistics-tetrad-lags-en.md) and [tests](tests/test_tetrad_lags.py). The report distinguishes shared destinations, exact transitions and dated examples, and compares the search with all independent rotations of the five lists of 19 adjacent slots.

## [2026-12-29] research | Five examples per field and decade, 1526–2025

- Recorded the [plan](research/studies/tetrad-decades-1526-2025/protocol.md) before coding and compiled 1,250 dated records across 50 decades and five fields. Two shuffled readings by the same model yielded 589 matching motif pairs. Only one adjacent pair of decades met the primary threshold for technology.
- Added the [report and full chronology](research/studies/tetrad-decades-1526-2025/README.md), [trilingual appendix](wiki/concepts/temporistics-tetrad-decades-en.md), [analysis](research/studies/tetrad-decades-1526-2025/check.py) and [tests](tests/test_tetrad_decades.py). The proposed 70–90 year offset from science to philosophy did not recur consistently. The report separates the planned comparison from the search across fields and subsequent exclusions.

## [2026-12-29] research | Periods within five fields, 1526–2025

- Recorded a [secondary analysis plan](research/studies/tetrad-periods-1526-2025/protocol.md) and reused 589 agreed motif pairs. The [report](research/studies/tetrad-periods-1526-2025/README.md) compares separate and shared periods by holding out each century. It distinguishes a possible 76-year fluctuation in science from ordered changes of six tetrads.
- Added a [trilingual appendix](wiki/concepts/temporistics-tetrad-periods-en.md), the [period scan](research/studies/tetrad-periods-1526-2025/periods.csv), and tests of [period selection](tests/test_tetrad_periods.py) and [ordered calendars](tests/test_tetrad_calendar_order.py). The no-trend sensitivity analysis and the illustration by quarters were added after seeing the main results.

## [2026-12-29] research | Four temporal motifs in five fields, 1526–2025

- Recorded the [plan](research/studies/aspect-periods-1526-2025/protocol.md) and split each of 589 agreed pairs into four dependent indicators. The [report](research/studies/aspect-periods-1526-2025/README.md) compares periods on held-out centuries and distinguishes omitted ratings from unselected motifs. Past in science improved all five folds, though none of the 20 searches met the joint criterion.
- Added a [trilingual appendix](wiki/concepts/temporistics-aspect-periods-en.md), [period curves](research/studies/aspect-periods-1526-2025/periods.csv), and tests of the [aspect estimates](tests/test_aspect_periods.py) and [blocked controls](tests/test_aspect_controls.py).

## [2026-12-29] research | Does one temporal motif rise before another in a different field?

- Specified the [lag analysis](research/studies/aspect-lags-1526-2025/protocol.md) before comparing decade changes. The [report](research/studies/aspect-lags-1526-2025/README.md) documents 1,227 eligible comparisons out of 2,400, the missing technology coverage, two calendar controls and a split at 1776. Neither the full search nor the joint search for Past in science preceding Future in philosophy or religion cleared the planned threshold.
- Added [all comparisons](research/studies/aspect-lags-1526-2025/lags.csv), a [trilingual appendix](wiki/concepts/temporistics-aspect-lags-en.md) and tests for the [observed changes](tests/test_aspect_lags.py) and [calendar controls](tests/test_aspect_lag_controls.py).

## [2026-12-29] research | Past in science and Future in religion over five centuries

- Recorded the [plan](research/studies/science-religion-1526-2025/protocol.md), the paired comparison code and [300 additional summaries](raw/general/science-religion-1526-2025/README.md) before four separate shuffled readings of 800 cards. The [analysis](research/studies/science-religion-1526-2025/README.md) compares both orders on identical dates. All five rises of Past in the new science sample preceded rising Future in Christian accounts by one decade bin. Just two fell in the first half, below the required minimum. The pooled binary correlations tied.
- Preserved [annotations](research/studies/science-religion-1526-2025/ratings.csv), [decade shares](research/studies/science-religion-1526-2025/decades.csv), [lag comparisons](research/studies/science-religion-1526-2025/lags.csv), a [trilingual appendix](wiki/concepts/temporistics-science-religion-en.md) and tests of [calendar alignment](tests/test_science_religion.py) and [resampling](tests/test_science_religion_controls.py).

## [2026-12-29] research | Historical reconstruction in science and Future in religion

- Recorded the [narrower definition](research/studies/historical-past-1526-2025/protocol.md) before two new masked readings of all 400 science summaries. Kept the prior religion ratings. The [comparison](research/studies/historical-past-1526-2025/README.md) tracks the two remaining cases out of five, the mixed ancestry case, and uncertainty about both orders on all 800 summaries.
- Added [separate labels](research/studies/historical-past-1526-2025/ratings.csv), [decade profiles](research/studies/historical-past-1526-2025/decades.csv), [lag results](research/studies/historical-past-1526-2025/lags.csv), a [trilingual appendix](wiki/concepts/temporistics-historical-past-en.md), [recoding tests](tests/test_historical_past.py) and [paired resampling tests](tests/test_historical_past_paired.py).

## [2026-12-31] wiki | Structural logic (Ti)

- Added [five proposed operations of structural logic](wiki/concepts/socionics-reality-modeling-en.md#five-proposed-operations-of-structural-logic-ti) as a BWB working hypothesis in English, Russian and Ukrainian. The example asks which comparisons someone revisits when only one car’s price changes.
