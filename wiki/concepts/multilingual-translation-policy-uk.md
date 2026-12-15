---
title: Політика багатомовних перекладів
type: concept
tags: [policy, multilingual, translation, wiki, conventions]
created: 2026-04-26
updated: 2026-12-15
sources: []
lang: uk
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

# Політика багатомовних перекладів

[[multilingual-translation-policy-en|English]] | [[multilingual-translation-policy-ru|Русский]] | Українська

<!-- section:purpose -->
## Призначення

Кожна активна стаття вікі Before We Build має три рівноправні версії — англійську, російську й українську. В усіх трьох зберігайте зміст, ступінь обґрунтованості тверджень, застереження, приклади та джерела. У перекладі твердження не має звучати впевненіше.

<!-- section:file-naming -->
## Назви файлів

Використовується симетрична схема:

- `page-en.md`
- `page-ru.md`
- `page-uk.md`

Канонічної мови без суфікса й прихованого переходу на іншу мову немає.

<!-- section:metadata -->
## Спільні метадані

У трьох версіях збігаються `translation_group`, `semantic_version`,
`document_status`, `page_role`, ідентифікатори та статуси тверджень,
застережень, джерел і розділів. Кожен файл указує власний `lang`.

Для активної сторінки значення `reviewed_semantic_version` і `semantic_version` мають збігатися в усіх трьох файлах. Якщо змінюється зміст, оновлюйте всі версії одночасно. Поки перевірку не завершено, уся група зберігає статус `draft` і не потрапляє до Start Here.

<!-- section:links -->
## Посилання

Внутрішні посилання зазвичай зберігають мову читача. Перехід між мовами
дозволений лише під час явного порівняння перекладів. Старі шляхи записуються
до `wiki/slug-migrations.json`; файли-перенаправлення не зберігаються.

<!-- section:review -->
## Змістова перевірка

Автоматичні перевірки охоплюють структуру. Рецензент має переконатися, що в усіх трьох версіях збігаються твердження й ступінь упевненості в них. Перевірте, чи немає висновку, який з’явився лише в одній версії. Обирайте природні для кожної мови формулювання, навіть якщо для цього доведеться відійти від дослівного перекладу.

<!-- section:caveat -->
## Застереження

`translation-does-not-strengthen-claims`: проєктна гіпотеза залишається
гіпотезою всіма мовами, навіть якщо однією мовою доступне впевненіше за тоном
побутове формулювання.
