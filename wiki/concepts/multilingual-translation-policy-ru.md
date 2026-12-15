---
title: Политика многоязычных переводов
type: concept
tags: [policy, multilingual, translation, wiki, conventions]
created: 2026-04-26
updated: 2026-12-15
sources: []
lang: ru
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

# Политика многоязычных переводов

[[multilingual-translation-policy-en|English]] | Русский | [[multilingual-translation-policy-uk|Українська]]

<!-- section:purpose -->
## Назначение

У каждой активной статьи вики Before We Build три равноправные версии — английская, русская и украинская. Во всех трёх сохраняйте смысл, степень обоснованности утверждений, оговорки, примеры и источники. В переводе утверждение не должно звучать увереннее.

<!-- section:file-naming -->
## Имена файлов

Используется симметричная схема:

- `page-en.md`
- `page-ru.md`
- `page-uk.md`

Канонического языка без суффикса и скрытого перехода на другой язык нет.

<!-- section:metadata -->
## Общие метаданные

У трёх версий совпадают `translation_group`, `semantic_version`,
`document_status`, `page_role`, идентификаторы и статусы утверждений,
оговорок, источников и разделов. Каждый файл указывает собственный `lang`.

Для активной страницы значения `reviewed_semantic_version` и `semantic_version` должны совпадать во всех трёх файлах. Если меняется смысл, обновляйте все версии одновременно. Пока проверка не завершена, вся группа сохраняет статус `draft` и не попадает в Start Here.

<!-- section:links -->
## Ссылки

Внутренние ссылки обычно сохраняют язык читателя. Переход между языками
разрешён только при явном сравнении переводов. Старые пути записываются в
`wiki/slug-migrations.json`; файлы-перенаправления не сохраняются.

<!-- section:review -->
## Смысловая проверка

Автоматические проверки охватывают структуру. Рецензент должен убедиться, что во всех трёх версиях совпадают утверждения и степень уверенности в них. Проверьте, нет ли вывода, который появился только в одной версии. Выбирайте естественные для каждого языка формулировки, даже если для этого придётся отойти от дословного перевода.

<!-- section:caveat -->
## Оговорка

`translation-does-not-strengthen-claims`: проектная гипотеза остаётся
гипотезой во всех языках, даже если в одном языке доступна более уверенно
звучащая бытовая формулировка.
