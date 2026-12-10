"""Aria: Mindscape Cinema section, two Mindscapes per page.

Source: the Mindscape Cinema section of Aria's Fandom page.
"""

from embeds.wiki.characters.sections import section

from .common import field, page

SKILL_LEVELS = "Підвищує рівень Basic Attack, Dodge, Assist, Special Attack та Chain Attack на 2."

M1_M2 = page(
    "M1–M2",
    "Кожен рівень Mindscape потребує 1 Agent Focus: Aria.",
    fields=(
        field(
            "M1 — Energetic Sound Waves",
            "Basic Attack, Special Attack та EX Special Attack Aria ігнорують 10% "
            "Ether Anomaly Buildup RES цілі. Abloom може бути критичним: базово "
            "25% CRIT Rate і 25% CRIT DMG; кожна одиниця початкової Anomaly "
            "Mastery понад 100 додає 0.5% CRIT Rate цього ефекту.\n"
            "**Практичний вплив:** частіші Ether Anomaly і помітно сильніший Abloom "
            "за високої Anomaly Mastery.",
        ),
        field(
            "M2 — Fantastical Beat",
            "Атаки та Abloom Aria ігнорують 16% DEF цілі; у Moment of Delusion — "
            "ще 8%.\n"
            "**Практичний вплив:** просте посилення всієї її шкоди, особливо після "
            "Ultimate.",
        ),
    ),
)

M3_M4 = page(
    "M3–M4",
    fields=(
        field("M3 — Delulu", SKILL_LEVELS),
        field(
            "M4 — Mechanical Angel",
            "Коли Aria викликає Abloom, вона отримує 4 Energy і 70 Decibels; не "
            "частіше ніж раз на 10 с.\n"
            "**Практичний вплив:** частіші EX Special Attack і швидший Ultimate.",
        ),
    ),
)

M5_M6 = page(
    "M5–M6",
    fields=(
        field("M5 — Tears in the Rain", SKILL_LEVELS),
        field(
            "M6 — Construct's Dream",
            "На початку бою Aria отримує 1 200 Decibels (в Investigation Zone — раз "
            "на 180 с). Moment of Delusion більше не закінчується, а посилений "
            "Basic Attack: Perfect Pitch і Ultimate завдають +40% Ether DMG. У "
            "Moment of Delusion, коли ворог потрапляє під Anomaly, Aria отримує "
            "1 стак All-Out Cheering (раз на 6 с); надлишок понад 3 стаки стає "
            "2 Fandom Power.\n"
            "**Практичний вплив:** після першого Ultimate Aria до кінця бою лишається "
            "в найсильнішому стані, і цей Ultimate настає раніше.",
        ),
    ),
)

SECTION = section(
    key="AriaMindscapeCinema",
    label="Mindscape Cinema",
    summary="Рівні Mindscape",
    pages=(M1_M2, M3_M4, M5_M6),
)
