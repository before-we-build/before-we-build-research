# Дорожная карта перевода всей вики Before We Build на научно-популярный язык (Коллегия SNIL)

Дата составления: 2026-11-29  
Объём корпуса по `reports/wiki-migration-inventory.json`: **217 триад (651 страница: EN / RU / UK)** — 648 активных страниц (216 триад) и 3 исторические страницы (1 триада, не редактируется для сохранения архивной точности).  
Стандарт проверки: **Полная 6-ролевая коллегия SNIL** (`.agents/skills/scientific-narrative/SKILL.md` и `.agents/skills/scientific-narrative/references/architecture-specification.md`).

> **Зачем эта дорожная карта:** нельзя честно прогнать 6 независимых рецензентов через 217 триад за один ход (~1 300+ рецензий). Поэтому работа разбита на эталонный **Этап 0 (Пилот)** и **Фазы 1–7**, где каждая партия триад проходит полный 3-волновый цикл SNIL и строгую CI-валидацию.

---

## Сводная таблица этапов

| Этап / Фаза | Фокус | Триад | Страниц (EN/RU/UK) | Статус |
|---|---|---:|---:|---|
| **Этап 0 (Пилот)** | Эталонная страница комбинаторики, с которой начался запрос | 1 | 3 | Завершено (2026-11-29) |
| **Фаза 1A** | Главные теоретические узлы и вводные без полной SNIL-редактуры | 8 | 24 | Не начато (рекомендуется следующим) |
| **Фаза 1B** | 8 центральных страниц, ранее правившихся в более лёгком режиме — доведение до полного стандарта SNIL | 8 | 24 | Не начато |
| **Фаза 2** | Интертипные отношения и практические форматы совместимости | 11 | 33 | Не начато |
| **Фаза 3** | Механика трёх типологий, обзоры систем и руководства для читателя | 22 | 66 | Не начато |
| **Фаза 4** | Публичный язык, философия проекта и мировоззренческие приложения | 15 | 45 | Не начато |
| **Фаза 5** | Исследовательские приложения, мосты к наукам и методология (`26` активных + `1` историческая вне правки) | 27 | 81 | Не начато |
| **Фаза 6** | Конспекты научных и типологических источников (`6A / 6B / 6C`) | 45 | 135 | Не начато |
| **Фаза 7** | Каталог сущностей: архетипы и 64 типа (`7A / 7B / 7C / 7D`, шаблонно-пакетный режим SNIL) | 80 | 240 | Не начато |
| **Итого** | **Весь корпус вики Before We Build** | **217** | **651** | **Этап 0 завершён; Фазы 1–7 готовы к поэтапному запуску** |

---

## Регламент каждой партии (обязательные ворота SNIL и CI)

Для каждой партии (обычно 3–5 тематически близких триад, кроме пакетного режима Фазы 7):

1. **Волна A (параллельно, read-only на исходной версии):** 3 отдельных субагента — `snil_architect`, `snil_explainer`, `snil_editor`.
2. **Синтез Директора и правка триады (EN/RU/UK):**
   - приоритет: (1) научная и эпистемическая точность → (2) понятность и живая модель → (3) любопытство и ритм → (4) сжатие;
   - к каждой аналогии — явная граница «где аналогия ломается»;
   - строгая разделимость 5 уровней вывода BWB (человек → след → типовая гипотеза → латентный процесс → природная предрасположенность);
   - короткие предложения (< 28 слов EN, < 32 слов RU/UK), абзацы < 130 EN / < 150 RU/UK, 3–5 живых вопросов читателя, ноль шаблонных штампов ИИ и канцелярита.
3. **Волна B (после редактуры):** отдельный `naturalness-style-reviewer` -> точечные правки естественности при 100% сохранении смысла и оговорок.
4. **Волна C (параллельно на пост-редакции):** `snil_epistemic_auditor` (право вето при точности или калибровке < 8.0) + `snil_reader_panel` (5 персон, качественная карта риска ухода читателя с пометкой *симуляция*). Если Волна C требует правок текста — обязательная повторная проверка изменённой версии у затронутых рецензентов.
5. **Пороги качества:** целевой внутренний ориентир `SPS ≥ 85` с обязательными ограничителями (`accuracy < 8.0 -> ≤ 60`, `epistemic < 8.0 -> ≤ 65`, `clarity < 7.0 -> ≤ 70`, `conceptual < 7.0 -> ≤ 70`).
6. **Синхронизация и CI:** обновление `semantic_version` / `reviewed_semantic_version` / `updated`, полная синхронизация `<!-- section:... -->` и `claims`/`caveat_ids`, пересборка `index.md` и `reports/wiki-migration-inventory.json`, запись в `log.md`, прохождение всех проверок `.github/workflows/wiki-quality.yml` и отчёт с 6-строчным журналом реальных ID субагентов.

---

## Этап 0 — Пилот и эталонная калибровка (1 триада / 3 страницы)

- [x] `composite-intertype-combinatorics` (`research-appendix`) — пилотная переработка в научно-популярный стиль через полную 6-ролевую коллегию SNIL; отчёт в `reports/snil-pilot-composite-intertype-combinatorics-2026-11-29.md`.

---

## Фаза 1 — Главная теория и входные двери (16 триад / 48 страниц)

Самая важная фаза: эти страницы открывают большинство читателей и на них ссылаются сотни других статей.

### Фаза 1A — 8 ключевых входных узлов без полной SNIL-переработки (высший приоритет)

- [ ] `compatibility-level-boundaries` (`explanation`, 316 входящих ссылок) — как не путать ценности, стратегию, действия и информацию.
- [ ] `epistemic-status-and-inference-limits` (`hub`, 87 входящих ссылок) — как отличать факты, гипотезы и границы выводов без академической тяжести.
- [ ] `typology-reconceptualization` (`explanation`, 39 входящих ссылок) — почему тип в BWB — не «тип личности», а гипотеза о процессе.
- [ ] `glossary-core` (`hub`, 27 входящих ссылок) — ключевые термины проекта живым языком с понятными примерами.
- [ ] `project-positioning` (`explanation`, 24 входящих ссылки) — где заканчивается универсальное ядро и начинаются частные приложения (христианское и др.).
- [ ] `evidence-workflow-and-walkthrough` (`explanation`, 21 входящая ссылка) — разбор реального примера переезда по шагам без баллов.
- [ ] `christian-application-overview` (`application`, 39 входящих ссылок) — как христианское приложение работает поверх универсальной карты разговора.
- [ ] `compatibility-research-catalog` (`hub`, 21 входящая ссылка) — путеводитель по научным исследованиям совместимости.

### Фаза 1B — 8 центральных страниц, ранее прошедших мягкую правку (доведение до полного 6-ролевого стандарта SNIL)

- [ ] `start-here` (`hub`)
- [ ] `main-idea` (`hub`)
- [ ] `four-level-compatibility-architecture` (`hub`)
- [ ] `latent-process` (`explanation`)
- [ ] `value-moral-compatibility` (`explanation`)
- [ ] `strategic-compatibility` (`explanation`)
- [ ] `operational-compatibility` (`explanation`)
- [ ] `tactical-compatibility` (`explanation`)

---

## Фаза 2 — Интертипные отношения и практический компромисс (11 триад / 33 страницы)

Отвечает на главные прикладные вопросы читателя: «что означают названия отношений и как говорить о них без ярлыков?».

### Модели отношений (`relation`, 4 триады)
- [ ] `socionics-intertype-relations`
- [ ] `psychosophy-intertype-relations`
- [ ] `temporistics-intertype-relations`
- [ ] `cognitive-complexity-relations`

### Практические руководства по отношениям и компромиссу (`explanation`, 7 триад)
- [ ] `intertype-relations-matrix`
- [ ] `adequate-compromise`
- [ ] `adequate-intertype-formats`
- [ ] `adequate-compromise-relations-all-typologies`
- [ ] `intertype-relation-naming-audit`
- [ ] `michelangelo-phenomenon`
- [ ] `composite-quadra-tetrad-names`

---

## Фаза 3 — Механика трёх типологий и гиды для читателя (22 триады / 66 страниц)

Раскрывает «под капотом» каждую из трёх систем так, чтобы читатель понимал механизмы до терминов.

### Обзоры трёх систем (`entity`, 3 триады)
- [ ] `temporistics-overview`
- [ ] `psychosophy-overview`
- [ ] `socionics-overview`

### Соционика (`explanation`, 6 триад)
- [ ] `socionics-reality-modeling`
- [ ] `socionics-model-a`
- [ ] `socionics-function-positions`
- [ ] `socionics-information-elements`
- [ ] `socionics-model-a-blocks`
- [ ] `kalinauskas-steering-wheel`

### Психософия (`explanation`, 3 триады)
- [ ] `afanasyev-model`
- [ ] `psychosophy-functions`
- [ ] `afanasyev-syntax-of-love`

### Темпористика (`explanation`, 4 триады)
- [ ] `temporistics-model`
- [ ] `temporal-aspects`
- [ ] `temporistics-future-technology-attitudes`
- [ ] `third-present-exile-latent-process`

### Межсистемные мосты и чтение результатов (`explanation`, 6 триад)
- [ ] `test-result-reading-guide`
- [ ] `compatibility-measurement-roadmap`
- [ ] `cross-typology-terminology-conflicts`
- [ ] `emotion-vs-ethics-boundary`
- [ ] `typology-code-conventions`
- [ ] `typology-disambiguation-guide`

---

## Фаза 4 — Публичный язык, философия и мировоззренческие приложения (15 триад / 45 страниц)

### Язык, профили и мета-темы (`explanation`, 8 триад)
- [ ] `composite-profile-sli-elvf-vpnb`
- [ ] `public-language-boundaries`
- [ ] `canonical-typology-registry`
- [ ] `glossary-audience-translation`
- [ ] `psychology-of-everything`
- [ ] `prophetic-visionary-cognition`
- [ ] `report-caveat-standard`
- [ ] `temporistics-third-aspect-sin-patterns`

### Христианские и прикладные модули (`application`, 7 триад)
- [ ] `family-formation-principles`
- [ ] `typologies-as-supporting-tools`
- [ ] `biblical-grounding-policy`
- [ ] `christian-foundation-of-family`
- [ ] `spiritual-foundation-levels`
- [ ] `spiritual-maturity-models-comparison`
- [ ] `christian-entity-renaming-audit`

---

## Фаза 5 — Исследовательские приложения и научные мосты (27 триад / 81 страница)

Включает **26 активных** `research-appendix` триад (2-я не вошедшая — уже переработана в Этапе 0) и **1 историческую** триаду вне редактирования.

### Научные мосты, валидация и психометрика (15 активных триад)
- [ ] `validation-program`
- [ ] `compatibility-measurement-methods`
- [ ] `human-compatibility-history`
- [ ] `before-we-build-vs-big-five`
- [ ] `sociological-compatibility-analogues`
- [ ] `neuroscience-compatibility-bridges`
- [ ] `temporistics-cognitive-resource-routing-creation-model`
- [ ] `afanasyev-resource-distribution-model`
- [ ] `neural-correlates-analysis-synthesis`
- [ ] `glossary-extended`
- [ ] `music-styles-and-psychosophy-emotion`
- [ ] `cross-typology-mapping-framework`
- [ ] `mbti-socionics-terminology-mapping`
- [ ] `civilian-profile-sli-elvf-vpnb`
- [ ] `esco-typology-mapping`

### Протоколы тестов и публичные кейсы (11 активных триад + 1 историческая)
- [ ] `typology-test-design-protocol`
- [ ] `socionics-test-specification`
- [ ] `psychosophy-test-specification`
- [ ] `temporistics-test-specification`
- [ ] `multilingual-translation-policy`
- [ ] `public-figure-typing-evidence-protocol`
- [ ] `public-figure-typing-evidence-dossiers-batch-1`
- [ ] `public-figure-typing-methodology-audit`
- [ ] `public-figure-typing-agent-pipeline`
- [ ] `baptist-audience-public-figure-typing`
- [ ] `public-figure-typing-pipeline-run-2026-06-21`
- [archive-exempt] `public-figure-typing-pipeline-run-2026-06-21-method-v2` (`document_status: historical` — сохраняется как неизменяемая архивная запись)

---

## Фаза 6 — Конспекты источников (45 триад / 135 страниц)

Все 45 триад с ролью `source-summary` с обязательным сохранением 6 секций оценки (`source-claims`, `source-evidence`, `source-limitations`, `bwb-accepts`, `bwb-contested`, `bwb-rejected-or-historical`) и точных ссылок.

### 6A — Эмпирическая психология, нейронаука и методы (17 триад)
- [ ] `butler-temporal-interpersonal-emotion-systems-2011`
- [ ] `rossignac-milon-bolger-higgins-merged-minds-2021`
- [ ] `fitzsimons-finkel-vandellen-transactive-goal-dynamics-2015`
- [ ] `schaner-intrahousehold-preference-heterogeneity-2015`
- [ ] `guo-gong-yang-executive-social-hyperscanning-2026`
- [ ] `joel-eastwick-finkel-machine-learning-relationships-2020`
- [ ] `volkov-voloskova-gladkikh-multilevel-compatibility-2025`
- [ ] `compatibility-studies-couples`
- [ ] `compatibility-studies-cooperation`
- [ ] `compatibility-studies-prediction`
- [ ] `big-five-alternatives`
- [ ] `neural-correlates-analysis-synthesis-2026`
- [ ] `brain-typology-neuroscience`
- [ ] `migraine-forecasting-evidence`
- [ ] `ai-text-style-evidence`
- [ ] `scientific-narrative-intelligence-layer`
- [ ] `psychology-of-everything-synthesis`

### 6B — Первоисточники и функции трёх типологий (18 триад)
- [ ] `augustinaviciute-information-metabolism-foundations`
- [ ] `socionics-detailed`
- [ ] `socionics-function-dichotomies`
- [ ] `socionics-plus-minus-signs`
- [ ] `socionics-reinin-dichotomies`
- [ ] `kalinauskas-steering-wheel-source-notes`
- [ ] `bukalov-neural-structures-correlates`
- [ ] `community-socionics-idealist`
- [ ] `iis-41-conference-program-topics`
- [ ] `psychosophy-detailed`
- [ ] `psychosophy-volition-functions`
- [ ] `psychosophy-logic-functions`
- [ ] `psychosophy-emotion-functions`
- [ ] `psychosophy-physics-functions`
- [ ] `fourth-physics-deep-research`
- [ ] `psychosophy-quadras`
- [ ] `psychosophy-typing-methods`
- [ ] `temporistics-detailed`

### 6C — Прочие гипотезы по источникам, обзоры среды и инструменты (10 триад)
- [ ] `temporistics-eternity-altruism-hypothesis`
- [ ] `temporistics-future-ministry-age-hypothesis`
- [ ] `typology-activity-theory-mapping`
- [ ] `typology-authors-timeline`
- [ ] `typology-researchers`
- [ ] `civilian-career-role-families`
- [ ] `competitor-mosaic-relationship-intelligence`
- [ ] `psypilot-ai-psychologist-toolkit`
- [ ] `deep-research-report`
- [ ] `resource-map`

---

## Фаза 7 — Каталог сущностей: архетипы и 64 типа (80 триад / 240 страниц)

Из 83 `entity`-триад 3 обзорные (`temporistics-overview`, `psychosophy-overview`, `socionics-overview`) входят в Фазу 3. Остаются 80 типовых и архетипных триад.

**Пакетно-шаблонный протокол SNIL для однородных каталогов:** для каждого из четырёх семейств (7A, 7B, 7C, 7D) сначала 1–2 эталонные триады проходят полный 6-ролевой разбор SNIL для калибровки шаблона («живой сценарий → модельная гипотеза → альтернативные объяснения → границы вывода»), затем остальные триады семейства переписываются по утверждённому шаблону партиями по 4–8 триад и проходят полную 6-ролевую пакетную проверку коллегии SNIL на партию.

### 7A — 16 позиционных архетипов темпористики (16 триад)
- [ ] `avtor-author`
- [ ] `chronicler-letopisets`
- [ ] `kritik-critic`
- [ ] `reader-chitatel`
- [ ] `host-khozyain`
- [ ] `local-mestnyi`
- [ ] `exile-izgnannik`
- [ ] `guest-gost`
- [ ] `captain-kapitan`
- [ ] `stewersman-rulevoi`
- [ ] `stowaway-bezbiletnik`
- [ ] `passenger-passazhir`
- [ ] `guru`
- [ ] `philosopher-filosof`
- [ ] `philistine-obyvatel`
- [ ] `student-uchenik`

### 7B — 16 соционических типов (16 триад)
- [ ] `ile-intuitive-logical-extrovert`
- [ ] `sei-sensory-ethical-introvert`
- [ ] `ese-ethical-sensory-extrovert`
- [ ] `lii-logical-intuitive-introvert`
- [ ] `eie-ethical-intuitive-extrovert`
- [ ] `lsi-logical-sensory-introvert`
- [ ] `sle-sensory-logical-extrovert`
- [ ] `iei-intuitive-ethical-introvert`
- [ ] `see-sensory-ethical-extrovert`
- [ ] `ili-intuitive-logical-introvert`
- [ ] `lie-logical-intuitive-extrovert`
- [ ] `esi-ethical-sensory-introvert`
- [ ] `lse-logical-sensory-extrovert`
- [ ] `eii-ethical-intuitive-introvert`
- [ ] `iee-intuitive-ethical-extrovert`
- [ ] `sli-sensory-logical-introvert`

### 7C — 24 психософских типа (24 триады)
- [ ] `psychosophy-type-vefl`
- [ ] `psychosophy-type-velf`
- [ ] `psychosophy-type-vfel`
- [ ] `psychosophy-type-vfle`
- [ ] `psychosophy-type-vlef`
- [ ] `psychosophy-type-vlfe`
- [ ] `psychosophy-type-evfl`
- [ ] `psychosophy-type-evlf`
- [ ] `psychosophy-type-efvl`
- [ ] `psychosophy-type-eflv`
- [ ] `psychosophy-type-elvf`
- [ ] `psychosophy-type-elfv`
- [ ] `psychosophy-type-fvel`
- [ ] `psychosophy-type-fvle`
- [ ] `psychosophy-type-fevl`
- [ ] `psychosophy-type-felv`
- [ ] `psychosophy-type-flve`
- [ ] `psychosophy-type-flev`
- [ ] `psychosophy-type-lvef`
- [ ] `psychosophy-type-lvfe`
- [ ] `psychosophy-type-levf`
- [ ] `psychosophy-type-lefv`
- [ ] `psychosophy-type-lfve`
- [ ] `psychosophy-type-lfev`

### 7D — 24 темпористических типа (24 триады)
- [ ] `temporistics-type-pnfe`
- [ ] `temporistics-type-pnef`
- [ ] `temporistics-type-pfne`
- [ ] `temporistics-type-pfen`
- [ ] `temporistics-type-penf`
- [ ] `temporistics-type-pefn`
- [ ] `temporistics-type-npfe`
- [ ] `temporistics-type-npef`
- [ ] `temporistics-type-nfpe`
- [ ] `temporistics-type-nfep`
- [ ] `temporistics-type-nepf`
- [ ] `temporistics-type-nefp`
- [ ] `temporistics-type-fpne`
- [ ] `temporistics-type-fpen`
- [ ] `temporistics-type-fnpe`
- [ ] `temporistics-type-fnep`
- [ ] `temporistics-type-fepn`
- [ ] `temporistics-type-fenp`
- [ ] `temporistics-type-epnf`
- [ ] `temporistics-type-epfn`
- [ ] `temporistics-type-enpf`
- [ ] `temporistics-type-enfp`
- [ ] `temporistics-type-efpn`
- [ ] `temporistics-type-efnp`
