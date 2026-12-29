---
title: Повторяются ли четыре мотива темпористики через равные промежутки времени? 1526–2025 годы
type: concept
tags: [temporistics, tetrads, history, document-analysis]
created: 2026-12-29
updated: 2026-12-29
lang: ru
translation_group: temporistics-aspect-periods
semantic_version: 1
reviewed_semantic_version: 1
document_status: active
page_role: research-appendix
claim_status: [research-hypothesis, evidence-informed]
claims:
  - id: aspect-periods-recurrence
    status: research-hypothesis
  - id: aspect-periods-pairs
    status: evidence-informed
  - id: aspect-periods-search
    status: evidence-informed
  - id: aspect-periods-transfer
    status: evidence-informed
  - id: aspect-periods-controls
    status: evidence-informed
caveat_ids: [exploratory-analysis, purposive-document-sample, dependent-observations, no-person-typing, no-generational-inference, no-causal-inference]
sources:
  - research/studies/aspect-periods-1526-2025/protocol.md
  - research/studies/aspect-periods-1526-2025/README.md
  - research/studies/aspect-periods-1526-2025/check.py
  - research/studies/aspect-periods-1526-2025/controls.py
  - research/studies/aspect-periods-1526-2025/periods.csv
  - research/studies/tetrad-periods-1526-2025/README.md
  - research/studies/tetrad-periods-1526-2025/check.py
  - research/studies/tetrad-decades-1526-2025/README.md
  - research/studies/tetrad-decades-1526-2025/ratings.csv
  - research/studies/tetrad-decades-1526-2025/check.py
  - raw/general/tetrad-decades-1526-2025/philosophy.csv
  - raw/general/tetrad-decades-1526-2025/religion.csv
  - raw/general/tetrad-decades-1526-2025/art.csv
  - raw/general/tetrad-decades-1526-2025/science.csv
  - raw/general/tetrad-decades-1526-2025/technology.csv
---

# Повторяются ли четыре мотива темпористики через равные промежутки времени? 1526–2025 годы

[[temporistics-aspect-periods-en|English]] · Русский · [[temporistics-aspect-periods-uk|Українська]]

<!-- section:question -->
## Что могло бы повторяться?

<!-- claim:aspect-periods-recurrence -->
Мы проверили, как часто каждый из четырёх аспектов темпористики попадал в пару мотивов, выбранных для пересказа. **Ни в одном из 20 сочетаний области и аспекта мы не нашли убедительных свидетельств цикла.** Самый перспективный кандидат для дальнейшей проверки — период 77 лет для Прошлого в науке.

<!-- section:shared-example -->
## Как мы считали мотивы

<!-- claim:aspect-periods-pairs -->
В пересказе диалога Агриколы 1530 года (SC003) собеседники сравнивают описания минералов у древних авторов с опытом рудокопов. Модель выбрала Прошлое и Настоящее. В пересказе работы 1533 года о триангуляции (SC004) речь идёт о том, как найти на карте далёкий объект. Здесь модель выбрала Настоящее и Вечность. Для Настоящего мы учли оба пересказа, для Прошлого — только первый.

Одна языковая модель дважды прочла [[temporistics-tetrad-decades-ru|1 250 русскоязычных пересказов]]. Мы взяли только те 589, для которых модель оба раза выбрала одну и ту же пару. Каждый пересказ даёт ровно два мотива, поэтому частоты четырёх мотивов зависят друг от друга.

<!-- section:periods -->
## Какие периоды лучше всего описали данные?

<!-- claim:aspect-periods-search -->
Для каждого мотива в каждой области мы перебрали периоды от 40 до 160 лет с шагом в год. В таблице указана длина волны в годах, при которой сумма квадратов ошибок на всех доступных пересказах была наименьшей.

| Область | Пересказов | Прошлое | Настоящее | Будущее | Вечность |
| --- | ---: | ---: | ---: | ---: | ---: |
| Философия | 186 | 82 | 49 | 55 | 56 |
| Религия | 146 | 60 | 149 | 61 | 112 |
| Искусство | 118 | 89 | 42¹ | 87 | 127 |
| Наука | 106 | 77 | 97 | 40 | 78 |
| Техника | 33 | 56¹ | — | 87 | 54¹ |

¹ Эти три оценки лишь описывают выборку. В искусстве Настоящее отсутствовало всего в шести парах. В технике Прошлое вошло в восемь пар, Вечность — в две. Настоящее вошло во все 33 пары. Частота не менялась, поэтому определить период нельзя.

<!-- section:transfer -->
## Помогли ли волны в других столетиях?

<!-- claim:aspect-periods-transfer -->
Мы по очереди исключали одно столетие и заново подбирали волну по остальным четырём. Более простая модель использовала постоянную долю пар с этим мотивом за те же четыре века. Ошибки обеих моделей мы сравнивали на пересказах из исключённого столетия. Лишь в четырёх случаях волна снизила сумму квадратов ошибок за все пять проверок.

| Область и мотив | Снижение ошибки |
| --- | ---: |
| Наука · Прошлое | 9,91 % |
| Религия · Будущее | 5,96 % |
| Философия · Будущее | 2,89 % |
| Религия · Вечность | 0,30 % |

Затем для каждого чтения мы взяли все выбранные в нём пары, включая случаи расхождения. Для Будущего в философии оба раза получилось 55 лет. Для Будущего в религии оценки разошлись — 62 и 46 лет.

<!-- section:controls -->
## Насколько убедителен результат для 77 лет?

<!-- claim:aspect-periods-controls -->
В науке Прошлое вошло в 37 из 106 пар. Волна снизила ошибку в каждом исключённом столетии. Без первого века получился период 79 лет. В остальных четырёх случаях — 77 лет.

Как часто можно получить такой же выигрыш, если изменить порядок лет? Мы перемешивали десятилетия внутри каждого века и повторяли поиск. Из 1 999 перестановок 29 дали такой же или больший выигрыш. При перестановке двадцатилетних отрезков таких случаев было 18 из 1 999.

К числителю и знаменателю каждой дроби мы прибавили по единице. Большая из двух долей составила 0,015. После поправки Холма на 20 сравнений она выросла до **0,30**, что выше порога 0,05.

<!-- section:limits -->
## Что ограничивает вывод?

В [[temporistics-tetrad-periods-ru|предыдущем исследовании тетрад]] на тех же пересказах мы уже заметили возможную волну в 76–77 лет в науке. Этот результат повлиял на выбор волны без линейного тренда. Для независимой проверки нужны новые данные. На картину могли повлиять отбор, формулировки, пропуски и общие ошибки двух чтений. По этим результатам нельзя установить порядок смены тетрад, объяснить ход истории или определить тип человека либо поколения.

<!-- section:researcher-route -->
## Как проверить результаты

См. [отчёт, протокол, таблицу периодов и код](https://github.com/before-we-build/before-we-build-research/tree/main/research/studies/aspect-periods-1526-2025). Нужны Python 3.11 или новее и NumPy. Из корня репозитория запустите `python -B research/studies/aspect-periods-1526-2025/check.py`.
