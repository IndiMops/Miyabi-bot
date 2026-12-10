"""Remielle: Mindscape Cinema section, two Mindscapes per page.

Source: the Mindscape Cinema section of Remielle Dan's Fandom page.
"""

from embeds.wiki.characters.sections import section

from .common import field, page

SKILL_LEVELS = "Підвищує рівень Basic Attack, Dodge, Assist, Special Attack та Chain Attack на 2."

M1_M2 = page(
    "M1–M2",
    "Кожен рівень Mindscape потребує 1 Agent Focus: Remielle.",
    fields=(
        field(
            "M1 — Naive Oath",
            "На вході в бій Remielle отримує 3 особливі Voidflare (в Investigation "
            "Zone — раз на 180 с). Luminize ігнорує 50% All-Attribute RES цілі. "
            "Assist: Flower & Feather Dance дає 200 Decibels (раз на 18 с). Поки "
            "Remielle в Phase Flow, Attribute Anomaly DMG інших агентів загону +10%.\n"
            "**Практичний вплив:** Luminize доступний одразу з початку бою й б'є "
            "значно сильніше.",
        ),
        field(
            "M2 — Fall Into the Noise",
            "Refringe Coefficient +20%. Anomaly DMG Anomaly-агентів по ворогу з "
            "Prismatic ігнорує 15% DEF (ще 8 с після зняття Prismatic). У Phase Flow "
            "Remielle частіше атакує й накладає Lumiflux Buildup.\n"
            "**Практичний вплив:** сильніші Refringed Anomaly всього загону та "
            "швидший цикл Phase Flow.",
        ),
    ),
)

M3_M4 = page(
    "M3–M4",
    fields=(
        field("M3 — The Garden of Diverging Time", SKILL_LEVELS),
        field(
            "M4 — The Long Goodbye",
            "Множник шкоди Luminize +12%. Якщо Remielle витратить усі 3 особливі "
            "Voidflare, отримані на вході в бій, вона одразу отримує їх знову (один "
            "раз; ефект зникає після спрацювання або на вході в Phase Flow).\n"
            "**Практичний вплив:** ще одна сильна серія Luminize на початку бою.",
        ),
    ),
)

M5_M6 = page(
    "M5–M6",
    fields=(
        field("M5 — To Drink Forgetfulness", SKILL_LEVELS),
        field(
            "M6 — Lone Feather's Endless Flight",
            "Basic Attack: Rainbow's End і Fleeting Grace запускають Luminize двічі. "
            "Якщо 4-й удар Basic Attack влучає, після атаки Remielle отримує 3 "
            "особливі Voidflare; вони завдають 25% шкоди особливих Voidflare з "
            "початку бою.\n"
            "**Практичний вплив:** подвійний Luminize і Voidflare без очікування "
            "Refringe союзників.",
        ),
    ),
)

SECTION = section(
    key="RemielleMindscapeCinema",
    label="Mindscape Cinema",
    summary="Рівні Mindscape",
    pages=(M1_M2, M3_M4, M5_M6),
)
