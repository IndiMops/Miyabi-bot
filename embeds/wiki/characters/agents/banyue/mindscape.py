"""Banyue: Mindscape Cinema section, two Mindscapes per page.

Source: the Mindscape Cinema section of Banyue's Fandom page, cross-checked
with Prydwen.
"""

from embeds.wiki.characters.sections import section

from .common import field, page

SKILL_LEVELS = "Підвищує рівень Basic Attack, Dodge, Assist, Special Attack та Chain Attack на 2."

M1_M2 = page(
    "M1–M2",
    "Кожен рівень Mindscape потребує 1 Agent Focus: Banyue.",
    fields=(
        field(
            "M1 — Greed Burns Like Fire",
            "One's Path і Earth Shaker накладають Tremor: −10% Fire RES ворога на "
            "30 с. По цілі в Tremor Lion's Roar, Mountain Tremor (обидві, разом "
            "із Wrath-версіями), Toppling Mountain і Crushing Peaks завдають на "
            "10% більше Sheer DMG. Crushing Peaks по ворогу в Stun продовжує Stun "
            "на 2 с (раз за Stun, не стакається з подібними ефектами).\n"
            "**Практичний вплив:** більше шкоди всього циклу та довше вікно Stun "
            "для фіналу.",
        ),
        field(
            "M2 — Anger Cuts Like a Blade",
            "Бонуси Core Passive до CRIT DMG і Fire DMG зростають ще на 15%. У "
            "Visage of Wrath кожен EX Special Attack за Mountain's Might відновлює "
            "ще 5 Adrenaline.\n"
            "**Практичний вплив:** сильніші удари та швидший запас Adrenaline на "
            "наступний цикл.",
        ),
    ),
)

M3_M4 = page(
    "M3–M4",
    fields=(
        field("M3 — Ignorance Binds Like Chains", SKILL_LEVELS),
        field(
            "M4 — Purge Unit - Type Zero",
            "Lion's Roar - Wrath, Mountain Tremor - Wrath, Toppling Mountain і "
            "Crushing Peaks завдають на 30% більше шкоди.\n"
            "**Практичний вплив:** посилює найсильніші атаки, тобто основну шкоду "
            "Banyue.",
        ),
    ),
)

M5_M6 = page(
    "M5–M6",
    fields=(
        field("M5 — Student", SKILL_LEVELS),
        field(
            "M6 — Descended Vidyaraja",
            "Будь-який EX Special Attack у будь-який момент дає Vidyaraja; її "
            "бонус Fire DMG зростає ще на 8%, тривалість — до 30 с. Crushing "
            "Peaks додатково завдає ворогам поруч Fire DMG у 600% від Sheer "
            "Force. Dodge: Battle Cry одразу після EX Special Attack теж дає "
            "Vidyaraja.\n"
            "**Практичний вплив:** Vidyaraja легко тримати й поза Visage of "
            "Wrath, а фінал циклу б'є ще сильніше.",
        ),
    ),
)

SECTION = section(
    key="BanyueMindscapeCinema",
    label="Mindscape Cinema",
    summary="Рівні Mindscape",
    pages=(M1_M2, M3_M4, M5_M6),
)
