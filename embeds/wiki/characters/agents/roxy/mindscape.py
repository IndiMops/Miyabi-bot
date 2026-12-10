"""Roxy: Mindscape Cinema section, two Mindscapes per page.

Source: the Mindscape Cinema section of Roxy's Fandom page. The M2 stack
name is written "Windflow" (the source has a stray brace after it).
"""

from embeds.wiki.characters.sections import section

from .common import field, page

SKILL_LEVELS = "Підвищує рівень Basic Attack, Dodge, Assist, Special Attack та Chain Attack на 2."

M1_M2 = page(
    "M1–M2",
    "Кожен рівень Mindscape потребує 1 Agent Focus: Roxy.",
    fields=(
        field(
            "M1 — Versatile Attendant",
            "Влучання EX Special Attack: Kindly Rest in Peace знижує All-Attribute "
            "RES ворога на 15% на 50 с (повтор оновлює тривалість). CRIT DMG Roxy "
            "+40%.\n"
            "**Практичний вплив:** постійне зниження RES для всього загону, хоч би "
            "якого атрибута був DPS.",
        ),
        field(
            "M2 — Clocking Out Myth",
            "EX Special Attack: Don't Catch a Chill завдає на 5% більше Daze. Кожна "
            "детонація Eye of the Storm дає 1 стак Windflow (до 3). Якщо Roxy "
            "перемикається з поля в стані Whirlwind, вона витрачає всі стаки: "
            "кожен утримує Whirlwind ще 0.2 с без витрати Energy (до 0.6 с). "
            "Влучання Don't Catch a Chill підвищує Stun DMG Multiplier ворога на "
            "30% до кінця його Stun.\n"
            "**Практичний вплив:** більше шкоди по оглушеному ворогу для всього "
            "загону.",
        ),
    ),
)

M3_M4 = page(
    "M3–M4",
    fields=(
        field("M3 — Tales of Insomnia", SKILL_LEVELS),
        field(
            "M4 — R.I.P.",
            "Успішне парирування Defensive Assist дає 1 Energy, влучання Dodge "
            "Counter: Returned Courtesy — 2 Energy (кожне раз за навичку). Ultimate: "
            "Requiem for the Night-Burial завдає на 20% більше DMG і на 10% більше "
            "Daze.\n"
            "**Практичний вплив:** трохи швидший цикл Energy і сильніший Ultimate.",
        ),
    ),
)

M5_M6 = page(
    "M5–M6",
    fields=(
        field("M5 — Second Heartbeat", SKILL_LEVELS),
        field(
            "M6 — Eternity and the Clockwork Doll",
            "Атаки Roxy ігнорують 15% Wind RES. Коли Special Attack: Forgive Me for "
            "Not Seeing You Off створює Giant Windstorm, основна ціль отримує "
            "**Afterecho**: кожні 3 с на ній виникає ще один Giant Windstorm, разом "
            "2 додаткові (повтор додає ще й оновлює тривалість). Шкода Giant "
            "Windstorm зростає до 250% від початкової, Daze — на 20%.\n"
            "**Практичний вплив:** кожна детонація трьох Eyes of the Storm дає три "
            "посилені Giant Windstorm замість одного.",
        ),
    ),
)

SECTION = section(
    key="RoxyMindscapeCinema",
    label="Mindscape Cinema",
    summary="Рівні Mindscape",
    pages=(M1_M2, M3_M4, M5_M6),
)
