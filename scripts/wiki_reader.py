"""Reading aids for the static wiki. The article remains the only source of prose."""
from __future__ import annotations

import html
import json
from pathlib import Path


# A route only appears when its destinations exist, using the article's own
# headings. Keys come from synchronized Markdown section markers, never titles.
ROUTES = (
    (("source-claims", "source-evidence", "source-limitations"), "source"),
    (("reading", "questions", "caveat"), "entity"),
    (("shared-example", "alternatives", "non-inferences"), "example"),
    (("in-90-seconds", "conversation-questions", "researcher-route"), "context"),
    (("in-90-seconds", "selection-and-gaps", "researcher-route"), "source"),
    (("overview-and-scope", "observations-and-alternatives", "non-inferences"), "model"),
    (("1-proposed-mechanism", "3-affirmation-and-coercion", "6-evidence-status-and-sources"), "example"),
)

QUESTIONS = {
    "en": {
        "source": "Pick one claim. What evidence supports it? Where does the evidence stop?",
        "entity": "Think of one action. Could the person’s role or the circumstances explain it?",
        "example": "Change one detail in the example. Would your explanation still fit?",
    },
    "ru": {
        "source": "Выберите одно утверждение. Какие данные его поддерживают? Что пока неизвестно?",
        "entity": "Вспомните один поступок. Можно ли объяснить его ролью человека или обстоятельствами?",
        "example": "Измените одну деталь в примере. Подойдёт ли прежнее объяснение?",
    },
    "uk": {
        "source": "Виберіть одне твердження. Які дані його підтверджують? Що поки невідомо?",
        "entity": "Згадайте один вчинок. Чи можна пояснити його роллю людини або обставинами?",
        "example": "Змініть одну деталь у прикладі. Чи підійде попереднє пояснення?",
    },
}


# Less uniform articles use hand-picked section IDs, shared across the triad.
CUSTOM_ROUTES = {}
for prompt, group in json.loads(Path(__file__).with_suffix(".json").read_text(encoding="utf-8")).items():
    for lang, question in group["question"].items():
        QUESTIONS[lang][prompt] = question
    for slug, ids in group["articles"].items():
        CUSTOM_ROUTES[slug] = (tuple(ids), prompt)


def reading_route(toc: list[dict[str, str]], lang: str, slug: str) -> str:
    sections = {item["section"]: item for item in toc if item.get("section")}
    candidates = (CUSTOM_ROUTES[slug],) if slug in CUSTOM_ROUTES else ROUTES
    for keys, prompt in candidates:
        if all(key in sections for key in keys):
            links = "".join(
                f'<li><a href="#{html.escape(sections[key]["id"])}">'
                f'{html.escape(sections[key]["title"])}</a></li>'
                for key in keys
            )
            question = html.escape(QUESTIONS[lang][prompt])
            return (f'<div class="reading-route"><p>{question}</p>'
                    f'<ol class="reading-steps">{links}</ol></div>')
    return ""
