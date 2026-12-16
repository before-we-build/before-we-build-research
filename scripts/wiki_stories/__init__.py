"""Build the illustrated decision stories as ordinary, progressively enhanced HTML."""
from __future__ import annotations

import json
import re
from html import escape
from pathlib import Path

from .labs import lab_html

HERE = Path(__file__).parent
LANGS = ("uk", "en", "ru")
SERIES = ("move", "evidence")
STUDIES = {
    "michelangelo-phenomenon": "https://pubmed.ncbi.nlm.nih.gov/10474210/",
    "joel-eastwick-finkel-machine-learning-relationships-2020": "https://doi.org/10.1073/pnas.1917036117",
    "guo-gong-yang-executive-social-hyperscanning-2026": "https://doi.org/10.1002/brb3.71214",
    "rossignac-milon-bolger-higgins-merged-minds-2021": "https://doi.org/10.1037/pspi0000266",
}
TEXT = {
    "ru": {
        "title": "Истории с выбором", "wiki": "Вики", "all": "Все истории",
        "move": "Переезд", "evidence": "Что говорят данные",
        "start": "Пройти историю", "back": "Назад", "next": "Следующая история",
        "turn": "Новый поворот", "article": "Читать статью", "study": "Исследование", "step": "Ход",
        "fiction": "Вымышленная ситуация", "lesson": "Что запомнить",
        "total": "Просмотрено разборов", "retry": "Начать заново", "listen": "Послушать",
        "select": "Выберите реплику или ответ. Можно сравнить оба варианта.",
        "recall": "Вспомните один поворот, который изменил ваш ответ. Какой вопрос вы теперь зададите в похожей ситуации?",
        "show": "Сравнить оба варианта", "hide": "Скрыть ответы",
        "resume": "Продолжить", "intro": "Как поступите вы?", "read": "Слушать этот ход",
    },
    "uk": {
        "title": "Історії з вибором", "wiki": "Вікі", "all": "Усі історії",
        "move": "Переїзд", "evidence": "Про що свідчать дані",
        "start": "Пройти історію", "back": "Назад", "next": "Наступна історія",
        "turn": "Новий поворот", "article": "Читати статтю", "study": "Дослідження", "step": "Хід",
        "fiction": "Вигадана ситуація", "lesson": "Що запам’ятати",
        "total": "Переглянуто розборів", "retry": "Почати спочатку", "listen": "Послухати",
        "select": "Виберіть репліку чи відповідь. Можна порівняти обидва варіанти.",
        "recall": "Згадайте один поворот, який змінив вашу відповідь. Про що ви тепер запитаєте в схожій ситуації?",
        "show": "Порівняти обидва варіанти", "hide": "Сховати відповіді",
        "resume": "Продовжити", "intro": "Як вчините ви?", "read": "Слухати цей хід",
    },
    "en": {
        "title": "Interactive stories", "wiki": "Wiki", "all": "All stories",
        "move": "The move", "evidence": "What the evidence says",
        "start": "Try this story", "back": "Back", "next": "Next story",
        "turn": "Plot twist", "article": "Read the article", "study": "Original study", "step": "Turn",
        "fiction": "Fictional scenario", "lesson": "Takeaway",
        "total": "Turns explored", "retry": "Start again", "listen": "Listen",
        "select": "Choose a response. You can compare both options.",
        "recall": "Think of one detail that changed your answer. What would you ask next time you face a similar situation?",
        "show": "Compare both options", "hide": "Hide answers",
        "resume": "Continue", "intro": "What would you do?", "read": "Listen to this turn",
    },
}


def _check_copy(copy: dict) -> None:
    if set(copy) != {"title", "twist", "rounds", "takeaway"} or len(copy["rounds"]) != 2:
        raise ValueError("Expected a title, a twist, two turns and a takeaway")
    fields = [copy["title"], copy["twist"], copy["takeaway"]]
    for turn in copy["rounds"]:
        if set(turn) != {"scene", "question", "choices"} or len(turn["choices"]) != 2:
            raise ValueError("Expected a scene, a question and two choices")
        fields.extend([turn["scene"], turn["question"]])
        for choice in turn["choices"]:
            if set(choice) != {"text", "feedback"}:
                raise ValueError("Each choice needs its own explanation")
            fields.extend(choice.values())
        for field in ("text", "feedback"):
            if turn["choices"][0][field] == turn["choices"][1][field]:
                raise ValueError("Choices and explanations must differ")
    if not all(isinstance(value, str) and value.strip() for value in fields):
        raise ValueError("Every field must contain text")


def load_stories(groups: dict) -> list[dict]:
    stories = []
    seen = {"episodes", "recap"}
    for series in SERIES:
        for story in json.loads((HERE / f"{series}.json").read_text(encoding="utf-8")):
            slug = story["slug"]
            if slug in seen or f"{slug}-2" in seen or not re.fullmatch(r"[a-z0-9-]+", slug):
                raise ValueError(f"Invalid or duplicate story slug {slug}")
            seen.update((slug, f"{slug}-2"))
            if set(story) != {"slug", *LANGS}:
                raise ValueError(f"Expected a complete EN/RU/UK story for {slug}")
            for lang in LANGS:
                page = groups.get(slug, {}).get(lang)
                if not page or page.metadata.get("document_status") != "active":
                    raise ValueError(f"No active source page for {slug}-{lang}")
                try:
                    _check_copy(story[lang])
                except (ValueError, TypeError, KeyError) as exc:
                    raise ValueError(f"Invalid story {slug}-{lang}: {exc}") from exc
            stories.append(dict(story, series=series))
    return stories


def article_entry(slug: str, story_ids: set[str], depth: str, lang: str) -> str:
    ui = TEXT[lang]
    if slug not in story_ids:
        return ""
    return (f'<a class="story-entry" href="{depth}stories-{lang}.html#{slug}">'
            f'{ui["start"]} <span aria-hidden="true">→</span></a>')


def _choice(choice: dict, letter: str) -> str:
    return f"""<details class="choice">
      <summary><span aria-hidden="true">{letter}</span>{escape(choice['text'])}</summary>
      <p class="feedback">{escape(choice['feedback'])}</p>
    </details>"""


def _turn(stories, index, number, lang, article):
    story, ui = stories[index], TEXT[lang]
    copy = story[lang]
    turn = copy["rounds"][number - 1]
    slug = story["slug"]
    step = slug if number == 1 else f"{slug}-2"
    previous = slug if number == 2 else (stories[index-1]["slug"] + "-2" if index else "episodes")
    following = stories[index+1] if index+1 < len(stories) else None
    if number == 1:
        target, action = f"{slug}-2", escape(copy["twist"])
    elif following:
        target, action = following["slug"], escape(following[lang]["title"])
    else:
        target, action = "recap", ui["lesson"]
    takeaway = ""
    if number == 2:
        takeaway = (f'<p class="takeaway"><strong>{ui["lesson"]}</strong> '
                    f'{escape(copy["takeaway"])}</p>')
    study = ""
    if slug in STUDIES:
        study = (f'<a class="article-link" href="{STUDIES[slug]}">{ui["study"]} '
                 f'<span aria-hidden="true">↗</span></a>')
    choices = "".join(_choice(choice, label) for choice, label in zip(turn["choices"], ("A", "B")))
    cue = ui["turn"] if number == 1 else (ui["next"] if following else "")
    return f"""
    <section class="stage {story['series']}" id="{step}" data-story="{slug}" aria-labelledby="title-{step}">
      <div class="cover">
        <div class="cover-title">
          <p class="series">{ui[story["series"]]} <span>·</span> {index+1:02d} / {len(stories):02d}</p>
          <h2 id="title-{step}" tabindex="-1">{escape(copy['title' if number == 1 else 'twist'])}</h2>
        </div>
        <img src="story-art/{slug}.svg" width="480" height="280" alt="">
      </div>
      <div class="decision">
        <div class="turn-label"><span>{ui["fiction"]}</span> <b>{ui["step"]} {number}/2</b></div>
        <p class="scene">{escape(turn["scene"])}</p>
        <h3>{escape(turn['question'])}</h3>
        <div class="options">{choices}</div>
        <button class="compare" type="button" hidden data-show="{ui['show']}" data-hide="{ui['hide']}">{ui["show"]}</button>
        {takeaway}
        {lab_html(slug, number, lang)}
        <nav class="stage-nav">
          <a class="back" href="#{previous}" aria-label="{ui['back'] if index or number == 2 else ui['all']}">←</a>
          <a class="forward" href="#{target}"><span><small>{cue}</small>{action}</span><span aria-hidden="true">→</span></a>
        </nav>
        <nav class="reading-links">
          <a class="article-link" href="{escape(article)}">{ui['article']} <span aria-hidden="true">↗</span></a>
          {study}
        </nav>
      </div>
    </section>"""


def _page(stories, lang, groups, slug_map):
    ui = TEXT[lang]
    switches = "".join(
        f'<a lang="{peer}" hreflang="{peer}" href="stories-{peer}.html"'
        + (' aria-current="page"' if peer == lang else '') + f'>{peer.upper()}</a>'
        for peer in LANGS
    )
    stages, menu, recall = [], [], []
    for index, story in enumerate(stories):
        slug = story["slug"]
        page = groups[slug][lang]
        article = slug_map[page.path.stem]
        for number in (1, 2):
            stages.append(_turn(stories, index, number, lang, article))
        title = escape(story[lang]["title"])
        if not index or story["series"] != stories[index-1]["series"]:
            menu.append(f'<h3>{ui[story["series"]]}</h3>')
        menu.append(f'<a href="#{slug}"><img src="story-art/{slug}.svg" alt="" width="72" height="42">'
                    f'<span>{index+1:02d}</span>{title}</a>')
        recall.append(f'<details><summary>{title}</summary><p>{escape(story[lang]["takeaway"])}</p>'
                      f'<a href="{escape(article)}">{escape(page.title)}</a></details>')
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{ui['title']} · Before We Build</title>
  <link rel="icon" href="../assets/icon.svg">
  <link rel="stylesheet" href="stories.css">
</head>
<body>
  <header class="mast">
    <a href="index.html" class="brand"><span aria-hidden="true">←</span> {ui['wiki']}</a>
    <h1>{ui['title']}</h1>
    <nav class="languages">{switches}</nav>
  </header>
  <main>
    <div class="tools">
      <a class="menu-button" href="#episodes"><span aria-hidden="true"></span>{ui['all']}</a>
      <details class="wiki-audio" hidden data-turn="{ui['read']}"><summary>{ui['listen']}</summary></details>
    </div>
    <div class="track" aria-hidden="true" hidden>{'<i></i>' * len(stories)}</div>
    <div class="article-body">
      {''.join(stages)}
      <section class="directory" id="episodes">
        <h2 tabindex="-1">{ui['intro']}</h2>
        <p>{ui['select']}</p>
        <a class="resume" hidden><b>{ui['resume']} →</b> <span></span></a>
        <nav>{''.join(menu)}</nav>
      </section>
      <section class="recap" id="recap">
        <h2 tabindex="-1">{ui['lesson']}</h2>
        <p>{ui['recall']}</p>
        {''.join(recall)}
        <a class="replay" href="#{stories[0]['slug']}">{ui['retry']} →</a>
      </section>
    </div>
    <footer><span>Before We Build</span><span class="progress" hidden>{ui['total']} <b aria-live="polite">0</b> / {len(stages)}</span></footer>
  </main>
  <script src="stories.js"></script>
  <script src="wiki-reader.js"></script>
</body>
</html>
"""


def build_stories(output_dir: Path, stories: list[dict], groups: dict, slug_map: dict) -> None:
    for suffix in ("css", "js"):
        name = f"stories.{suffix}"
        (output_dir / name).write_bytes((HERE / name).read_bytes())
    art = output_dir / "story-art"
    art.mkdir(exist_ok=True)
    for story in stories:
        name = story["slug"] + ".svg"
        (art / name).write_bytes((HERE / "art" / name).read_bytes())
    for lang in LANGS:
        (output_dir / f"stories-{lang}.html").write_text(_page(stories, lang, groups, slug_map), encoding="utf-8")
