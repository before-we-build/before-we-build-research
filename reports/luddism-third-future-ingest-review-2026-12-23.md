# Luddism, neo-Luddism, and third Future: ingest review

Date: 2026-12-23. Scope: record a user-origin conceptual hypothesis, review adjacent historical, sociological, and psychological literature, refine the existing technology-attitudes triad, and propose a falsifiable research route. No participant recruitment, data collection, or workplace screening occurred.

## Ownership and review

Per `.agents/ORGANIZATION.md`, Antigravity generic subagents (`self` and read-only `research`) executed the canonical role instructions explicitly; native named-role registration is not claimed for this host.

- `temporistics-researcher` audited all 21 archived files in `raw/temporistics/` and existing Future triads. Confirmed zero mentions of Luddism, automation, machines, algorithms, or AI, and zero authorial claims connecting Future positions to technological attitudes; extracted both the uncontrollability/control-nest motifs and the competing belonging/conformity motif ("being thrown off the ship") for `3F` (`3Б` / `3Мб`). Identified local code localization (`1F–4F`, `1Б–4Б`, `1Мб–4Мб`) and explicit file-path source improvements.
- `literature-researcher` + `sociology-researcher` executed bounded searches across PubMed, OpenAlex, and scholarly web indexes (zero published studies testing Temporistics with Luddism, technophobia, or AI resistance) and verified seven external peer-reviewed/landmark records (`Hobsbawm 1952`; `Nichols, Logan & Garcia 2025`; `Kellogg, Valentine & Christin 2020`; `Dietvorst, Simmons & Massey 2015`; `Dietvorst, Simmons & Massey 2018`; `Wang & Wang 2022`; `Granulo, Fuchs & Puntoni 2019`) with micro/meso/macro sociological rival explanations.
- `psychometrics-methodologist` + `statistical-validation-agent` designed the Stage-0 rater-agreement prerequisite (`3Б` vs `{1Б, 2Б, 4Б}` Krippendorff's alpha 95% CI >= `0.667` with two-way technology redaction), five-factor construct separation (`Econ_Defense`, `Norm_Boundary`, `Tech_Unfamiliarity`, `Agency_Refusal`, `Anxious_Adoption`), two-step DAG adjustment (`Model 1` exogenous confounders vs `Model 2` incremental validity over Big Five traits, intolerance of uncertainty, locus of control, and `AIAS`), and the four-cell `H1`/`H3` anti-unfalsifiability verdict matrix.
- An independent read-only review subagent executed `source-provenance-auditor`, `empirical-claims-caveats-reviewer`, and `wiki-consistency-checker` across all 14 created and modified files (`0 P0`, `4 P1`, `7 P2`). Root resolved every P1 and P2 finding before finalizing:
  1. Noted the single passing occurrence of «о новых технологиях» under fourth Past (`raw/temporistics/how-to-distinguish-author-from-critic.md:59`) instead of overstating zero occurrences of the word "technology" across all raw files.
  2. Separated access depth for `Hobsbawm (1952)` (no indexed abstract in OpenAlex or PubMed; metadata + secondary scholarly indexing) from `L02`–`L07` (verbatim OpenAlex/PubMed abstracts + metadata).
  3. Restricted `Granulo, Fuchs & Puntoni (2019)` and `Wang & Wang (2022)` descriptions strictly to verbatim abstract claims and restored full EN/RU/UK parity on the observer-versus-self replacement reversal.
  4. Aligned RU/UK Socionics `ЧЛ / Te` wording in `temporistics-future-technology-attitudes` with EN tactical information-modeling language (removing «технологическая грамотность» so an aspect is never paired with a learned ability), fixed RU/UK phrasing in the `2Б`/`2Мб` shared example, added explicit workplace/HR non-inference guardrails on the concept triad, and clarified that primary `3F` contrast clearance and technology redaction extend `research/studies/future-position-agreement/protocol-{en,ru}.md` draft 0.2.

These are bounded AI specialist reviews, not independent human peer review, ethics approval, or psychometric validation.

## Decisions

Preserve the user's clarification that the link between Luddism / neo-Luddism and `3F` (`3Б` / `3Мб`, Stowaway / Безбилетник / Безквитник) is a conceptual mechanism hypothesis without claimed empirical counts. Separate six constructs frequently conflated under "Luddism": the colloquial backwardness slur, material labor defense, Level-1 value-moral boundaries, low digital familiarity, agency-protective technological refusal, and conformist anxious adoption. Keep both `H1` (agency-protective refusal) and `H3` (defensive bifurcation between refusal and anxious FOMO adoption) explicitly falsifiable, and prohibit typing from technological stances, dismissing worker/citizen grievances as `3F` anxiety, or HR/change-management screening.

## Artifacts

- `raw/general/2026-12-23-luddism-third-future-source-register.md`
- `wiki/sources/temporistics-third-future-luddism-hypothesis-{en,ru,uk}.md` (active v1/1)
- `research/instruments/luddism-third-future-hypothesis-2026-12-23.md`
- `wiki/concepts/temporistics-future-technology-attitudes-{en,ru,uk}.md` (updated to v3/3)
- `wiki/entities/stowaway-bezbiletnik-{en,ru,uk}.md` (updated to v2/2)
- `wiki/entities/temporistics-overview-{en,ru,uk}.md` (localized inbound links)

## Validation

All repository verification gates passed locally on Windows (`PYTHONUTF8=1`, `python -X utf8`):

- `python -X utf8 -m unittest discover -s tests -v`: 150 tests passed (exit 0), including `test_complete_generated_wiki_has_no_broken_local_references` across all 654 generated HTML wiki pages.
- `node --test tests/wiki_reader.test.js tests/wiki_stories.test.js`: 11 tests passed (exit 0).
- `python -X utf8 scripts/validate_wiki.py --strict`: `OK: no issues found` (exit 0).
- `python -X utf8 scripts/add_wiki_section_ids.py --check`: `OK: all active headings have synchronized section IDs` (exit 0).
- `python -X utf8 scripts/check_wikilinks.py --strict`: `OK: no issues found` (exit 0).
- `python -X utf8 scripts/audit_claim_language.py --strict`: `OK: no issues found` (exit 0).
- `python -X utf8 scripts/generate_wiki_index.py --check`: `OK` (218 complete EN/RU/UK triads, 654 pages).
- `python -X utf8 scripts/generate_wiki_inventory.py --output reports/wiki-migration-inventory.json --check`: `OK`.
- `python -X utf8 scripts/generate_agent_adapters.py --check` and `python -X utf8 scripts/lint-agents.py --static-only`: `OK`.
- `python -X utf8 scripts/check_scientific_narrative.py --strict`: full 654-page corpus passed with 0 errors; targeted scores: `temporistics-future-technology-attitudes-{en,ru,uk}` = 100.0 / 100.0 / 100.0; `stowaway-bezbiletnik-{en,ru,uk}` = 100.0 / 100.0 / 100.0; `temporistics-third-future-luddism-hypothesis-{en,ru,uk}` = 97.5 / 100.0 / 100.0 (1 frontmatter source-list length warning on EN; 0 prose warnings). These heuristic checks do not measure human reader comprehension.
- `git diff --check`: exit 0.
