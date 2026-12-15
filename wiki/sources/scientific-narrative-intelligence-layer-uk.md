---
title: "Шар наукової наративної аналітики (SNIL)"
type: source
tags: [agents, methodology, science-communication, latent-process, epistemic-drift, source-summary]
created: 2026-09-05
updated: 2026-12-15
lang: uk
sources: [raw/general/scientific-narrative-intelligence-layer.md, raw/general/latent-process-narrative-exposition.md]
translation_group: scientific-narrative-intelligence-layer
semantic_version: 1
reviewed_semantic_version: 1
document_status: active
page_role: source-summary
claim_status: [source-attribution, project-definition]
claims: []
caveat_ids: []
---

# Шар наукової наративної аналітики (SNIL)

[[scientific-narrative-intelligence-layer-en|English]] · [[scientific-narrative-intelligence-layer-ru|Русский]] · Українська

**Автори:** Проєкт Before We Build (мультиагентна архітектура Antigravity та стрес-тестування OpenAI Codex CLI)
**Джерела:** `raw/general/scientific-narrative-intelligence-layer.md`, `raw/general/latent-process-narrative-exposition.md`
**Дата розробки:** 2026-09-05

<!-- section:overview -->
## Огляд

Як зробити науковий текст таким же захопливим і наочним, як кіно, і зберегти точність? Система Scientific Narrative Intelligence Layer (SNIL) пропонує почати зі знайомого читачеві досвіду й крок за кроком пояснити складні приховані механізми, не спрощуючи самих ідей.

**Точність і обґрунтованість висновків важливіші за видовищність.** Коли текст втрачає строгість, перебільшує ступінь упевненості або видає аналогію за доказ, SNIL називає це епістемічним дрейфом.

<!-- section:source-claims -->
## Що стверджують джерела

За правилами SNIL кожна наступна думка має відповідати на запитання, що виникло в читача, або ставити нове, глибше запитання.

У середовищі Antigravity 22 ролі теоретичної моделі розподілено між 5 спеціалізованими субагентами — `snil_architect`, `snil_explainer`, `snil_editor`, `snil_epistemic_auditor` (із викликом OpenAI Codex CLI) та `snil_reader_panel` (симуляція 5 читацьких персон).

SNIL оцінює текст за шкалою Scientific Popularization Score (0–100). Якщо за наукову точність текст отримав менше ніж 8.0 із 10, загальний бал не може перевищити 60 і система блокує публікацію.

<!-- section:source-evidence -->
## Які дані чи свідчення наведено

У джерелах описано, як текст про латентний процес ([[latent-process-uk]]) пройшов усі етапи SNIL.
1. Симуляція фокус-групи читачів зафіксувала початковий прогноз дочитування 79.8% (~80%) і виявила критичні точки ризику відтоку (Hazard Rate).
2. Незалежний аудит OpenAI Codex CLI через `codex exec -s read-only` викрив приховану інфляцію впевненості в інтерпретації факторного аналізу (коваріація моделює спільну дисперсію, але не доводить матеріальний механізм) і неузгодженість із 5 канонічними рівнями висновку BWB.
3. Після внесення правок Director'ом підсумковий бал досяг 95.2 / 100, а прогноз дочитування зріс до 88–92%.

<!-- section:source-limitations -->
## Обмеження

Модель оцінює ймовірність того, що читач припинить читати. Вона не вимірює поведінку реальних читачів.

Для роботи SNIL потрібно узгодити контексти агентів і забезпечити доступ до незалежного зовнішнього рецензента (Codex CLI).

<!-- section:bwb-accepts -->
## Що приймає BWB

BWB приймає методологію SNIL як стандарт для створення публічних науково-популярних експозицій своїх теоретичних конструктів. Приймаються: 5-кроковий алгоритм пояснення (інтуїція $\to$ приклад $\to$ модель $\to$ термін $\to$ межі застосування), обов'язкове зазначення меж кожної аналогії та п'ятирівнева драбина епістемічного висновку.

<!-- section:bwb-contested -->
## Що залишається спірним або відкритим

Відкритим залишається питання масштабованості мультиагентного конвеєра на великі книги та інтерактивні курси, а також емпіричне калібрування модельованого Hazard Rate за реальними даними веб-аналітики (картами скролінгу та дочитуваннями).

<!-- section:bwb-rejected-or-historical -->
## Що відкинуто або зберігається лише історично

Відкидається подання аналогій (ляльковий театр, годинник ратуші, шкатулка) як доказу реальних фізичних механізмів психіки. Категорично відкидається використання типологічних ярликів для виправдання насильства, примусу, експлуатації чи порушення етичних меж.

<!-- section:next-reading -->
## Наступне читання

Продовжте з [[latent-process-uk]], [[epistemic-status-and-inference-limits-uk]] та [[four-level-compatibility-architecture-uk]].

[[ai-text-style-evidence-uk]]
