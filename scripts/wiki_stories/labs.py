"""Optional what-if sliders. All amounts are illustrative, including the delay changes."""

# Each tuple gives a disclosure label, a prompt and three readings.
LABS = {
    ("operational-compatibility", 2): ("quote", 0, 400, 50, 200, {
        "ru": ("Изменить цену разборки", "Доплата за разборку", "Всего", "Можно подтвердить самому", "Ровно на пределе", "Нужно обсудить вдвоём"),
        "uk": ("Змінити ціну розбирання", "Доплата за розбирання", "Разом", "Можна підтвердити самому", "Рівно на межі", "Варто обговорити вдвох"),
        "en": ("Change the disassembly fee", "Extra fee", "Total", "Lev can book on his own", "Exactly at the limit", "They need to discuss it"),
    }),
    ("tactical-compatibility", 1): ("bus", 0, 10, 1, 5, {
        "ru": ("Успеет ли Мира?", "Минут на кассу", "На остановке", "Есть запас", "Ровно к отправлению", "Автобус уже ушёл"),
        "uk": ("Чи встигне Міра?", "Хвилин на касу", "На зупинці", "Є запас часу", "Рівно на час відправлення", "Автобус уже поїхав"),
        "en": ("Can Mira catch the bus?", "Minutes at the till", "Arrival at the stop", "Time to spare", "Right at departure", "The bus has left"),
    }),
    ("guo-gong-yang-executive-social-hyperscanning-2026", 2): ("pair", -60, 20, 5, 10, {
        "ru": ("Изменить результат одного игрока", "Изменение задержки у первого, мс", "У второго, мс", "Среднее изменение остаётся −20 мс"),
        "uk": ("Змінити результат одного гравця", "Зміна затримки в першого, мс", "У другого, мс", "Середня зміна лишається −20 мс"),
        "en": ("Change one player’s result", "Change in the first player’s delay, ms", "Second player, ms", "Mean change stays at −20 ms"),
    }),
}


def lab_html(slug: str, number: int, lang: str) -> str:
    config = LABS.get((slug, number))
    if not config:
        return ""
    name, low, high, step, initial, labels = config
    title, prompt, result, *messages = labels[lang]
    return f"""<details class="lab" data-lab="{name}" hidden>
      <summary>{title}</summary>
      <div class="experiment">
        <label for="slide-{name}">{prompt} <b></b></label>
        <input type="range" id="slide-{name}" min="{low}" max="{high}" step="{step}" value="{initial}">
        <output for="slide-{name}">
          <span>{result} <b></b></span>
          {''.join(f'<span class="message">{msg}</span>' for msg in messages)}
        </output>
      </div>
    </details>"""
