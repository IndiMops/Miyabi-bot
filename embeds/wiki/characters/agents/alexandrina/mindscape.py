"""Rina: Mindscape Cinema section, two Mindscapes per page.

Source: the Mindscape Cinema section of Rina's Fandom page.
"""

from embeds.wiki.characters.sections import section

from .common import field, page

SKILL_LEVELS = "Підвищує рівень Basic Attack, Dodge, Assist, Special Attack та Chain Attack на 2."

M1_M2 = page(
    "M1–M2",
    "Кожен рівень Mindscape потребує 1 Agent Focus: Rina.",
    fields=(
        field(
            "M1 — Dance Duet",
            "Після атаки Drusilla та Anastella лишаються на місці ще 5.5 с, перш "
            "ніж повернутися до Rina. Бафф Core Passive для персонажів у радіусі "
            "10 м зростає до 130%.\n"
            "**Практичний вплив:** бафф PEN Ratio тримається довше, а союзники "
            "поруч отримують його в 1.3 раза більшим.",
        ),
        field(
            "M2 — Master's Paragon",
            "Після входу в бій або виходу на поле шкода Rina +15% на 12 с "
            "(не частіше ніж раз на 18 с).\n"
            "**Практичний вплив:** невелике посилення її власної шкоди на початку "
            "кожного виходу.",
        ),
    ),
)

M3_M4 = page(
    "M3–M4",
    fields=(
        field("M3 — Head Maid's Specialty", SKILL_LEVELS),
        field(
            "M4 — Needle and Hammer",
            "Поки на полі обидві Bangboo, Energy Regen Rina +0.5/с. Ефект зникає, "
            "коли Drusilla або Anastella повертається до Rina.\n"
            "**Практичний вплив:** частіші EX Special Attack, якщо тримати обох "
            "Bangboo в атаці.",
        ),
    ),
)

M5_M6 = page(
    "M5–M6",
    fields=(
        field("M5 — Head Maid Perfectionist", SKILL_LEVELS),
        field(
            "M6 — Stormy Night's Fright",
            "Коли EX Special Attack, Chain Attack або Ultimate влучає у ворога, "
            "Electric DMG усього загону +15% на 8 с.\n"
            "**Практичний вплив:** ще один командний бафф, найкорисніший в "
            "електричному загоні.",
        ),
    ),
)

SECTION = section(
    key="AlexandrinaMindscapeCinema",
    label="Mindscape Cinema",
    summary="Рівні Mindscape",
    pages=(M1_M2, M3_M4, M5_M6),
)
