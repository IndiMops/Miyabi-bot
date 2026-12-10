"""Ellen Joe: Mindscape Cinema section, two Mindscapes per page.

Source: the Mindscape Cinema section of Ellen's Fandom page.
"""

from embeds.wiki.characters.sections import section

from .common import field, page

SKILL_LEVELS = "Підвищує рівень Basic Attack, Dodge, Assist, Special Attack та Chain Attack на 2."

M1_M2 = page(
    "M1–M2",
    "Кожен рівень Mindscape потребує 1 Agent Focus: Ellen.",
    fields=(
        field(
            "M1 — Glacial Omen",
            "Swift Scissors в Arctic Ambush дає 3 Flash Freeze Charge замість 1, "
            "Charged Scissors — 6 замість 3. Кожен витрачений заряд на 15 с "
            "підвищує CRIT Rate Ellen на 2% (до 6 стаків, кожен зі своєю "
            "тривалістю).\n"
            "**Практичний вплив:** один Charged Scissors одразу заповнює весь "
            "запас зарядів, а їх витрата дає до +12% CRIT Rate.",
        ),
        field(
            "M2 — Arctic Ocean Predator",
            "Після 3-го удару Basic Attack: Flash Freeze Trimming можна одразу "
            "використати EX Special Attack: Sharknami. Під час EX Special Attack "
            "кожен Flash Freeze Charge дає цій атаці +20% CRIT DMG (до 60%).\n"
            "**Практичний вплив:** швидший перехід до Sharknami і сильніші EX "
            "Special Attack, якщо приберегти заряди.",
        ),
    ),
)

M3_M4 = page(
    "M3–M4",
    fields=(
        field("M3 — Overtime-Intolerant", SKILL_LEVELS),
        field(
            "M4 — Endless Hoarfrost",
            "Коли будь-хто із загону заморожує (Freeze) або станить ворога, Ellen "
            "отримує 6 Flash Freeze Charge і Quick Charge та відновлює 4 Energy "
            "(Energy — не частіше ніж раз на 10 с).\n"
            "**Практичний вплив:** повний запас зарядів саме тоді, коли час "
            "завдавати шкоду: після Freeze або Stun ворога.",
        ),
    ),
)

M5_M6 = page(
    "M5–M6",
    fields=(
        field("M5 — Adequate Sleep", SKILL_LEVELS),
        field(
            "M6 — The Feast Begins",
            "EX Special Attack, Chain Attack або отримання Quick Charge на 6 с "
            "підвищують PEN Ratio Ellen на 20% і дають 1 стак The Feast Begins "
            "(до 3). На 3 стаках Charged Scissors в Arctic Ambush витрачає їх "
            "і завдає на 250% більше шкоди.\n"
            "**Практичний вплив:** регулярний дуже сильний Charged Scissors і "
            "краще пробиття захисту.",
        ),
    ),
)

SECTION = section(
    key="EllenMindscapeCinema",
    label="Mindscape Cinema",
    summary="Рівні Mindscape",
    pages=(M1_M2, M3_M4, M5_M6),
)
