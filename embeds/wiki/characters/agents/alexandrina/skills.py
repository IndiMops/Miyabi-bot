"""Rina: skills section, one page per standard ZZZ skill category.

Sources: Fandom skill pages of Rina (Category:Alexandrina Sebastiane Skills);
DMG multipliers at skill Lv.12. Awakened Potential skills (Potential Vision)
get their own page.
"""

from embeds.wiki.characters.sections import section

from .common import field, page

BASIC_ATTACK = page(
    "Basic Attack",
    "Усі атаки виконують Drusilla та Anastella за командою Rina.",
    fields=(
        field(
            "Basic Attack: Whack the Dimwit",
            "До 4 ударів Bangboo, Physical і Electric DMG.\n"
            "**Особливість:** інші дії Rina під час атак Bangboo не збивають "
            "лічильник комбо.\n"
            "**Lv.12:** 88% / 223.6% / 234.8% / 368.7%.",
        ),
        field(
            "Basic Attack: Shoo the Fool",
            "Затисніть Basic Attack або Special Attack: Rina кличе Bangboo назад і "
            "розкручує їх для атаки на відстані, Electric DMG. Підвищений "
            "Anti-Interrupt.\n"
            "**Особливість:** повертає Bangboo до Rina, зокрема під час Chain "
            "Attack і Ultimate.\n"
            "**Lv.12:** 630.8%.",
        ),
    ),
)

DODGE = page(
    "Dodge",
    "Ухилення та атаки після нього.",
    fields=(
        field("Dodge: Dress Adjustment", "Швидке ухилення з невразливістю."),
        field(
            "Dash Attack: Sudden Surprise",
            "Basic Attack під час ухилення: Bangboo роблять пронизливу атаку, "
            "Physical DMG.\n"
            "**Lv.12:** 210.6%.",
        ),
        field(
            "Dodge Counter: Bangboo Callback",
            "Basic Attack після Perfect Dodge: Bangboo крутяться вперед і "
            "вибухають, Electric DMG, невразливість.\n"
            "**Lv.12:** 455.3%.",
        ),
    ),
)

ASSIST = page(
    "Assist",
    "Rina має Evasive Assist: ухилення замість парирування.",
    fields=(
        field(
            "Quick Assist: Duple Meter Allemande",
            "Assist, коли активного персонажа підкинуто: Bangboo крутяться вперед і "
            "вибухають, Electric DMG, невразливість.\n"
            "**Lv.12:** 245.8%.",
        ),
        field(
            "Evasive Assist: Triple Meter Courante",
            "Assist перед ударом ворога по активному персонажу: ухиляється від "
            "атаки й активує Vital View, невразливість.",
        ),
        field(
            "Assist Follow-Up: Quadruple Meter Gavotte",
            "Basic Attack після Evasive Assist: Bangboo створюють електричний "
            "вихор, Electric DMG, невразливість.\n"
            "**Lv.12:** 699.2%.",
        ),
    ),
)

SPECIAL_ATTACK = page(
    "Special Attack",
    "Звичайна та EX-версія удару згори.",
    fields=(
        field(
            "Special Attack: Beat the Blockhead",
            "Anastella б'є згори, Electric DMG. Підвищений Anti-Interrupt.\n"
            "**Lv.12:** 122.9%.",
        ),
        field(
            "EX Special Attack: Dimwit Disappearing Trick",
            "Bangboo кілька разів б'ють згори, велика Electric DMG. Невразливість, "
            "при влучанні запускає Quick Assist.\n"
            "**Energy:** 60. **Lv.12:** 1092.7%.",
        ),
    ),
)

CHAIN_ULTIMATE = page(
    "Chain Attack / Ultimate",
    "Під час обох атак Bangboo не реагують на інші команди, але Basic Attack: "
    "Shoo the Fool повертає їх до Rina.",
    fields=(
        field(
            "Chain Attack: Code of Conduct",
            "Bangboo створюють кулю електричного поля, велика Electric DMG. "
            "Невразливість, при влучанні запускає Quick Assist.\n"
            "**Lv.12:** 2026.1%.",
        ),
        field(
            "Ultimate: The Queen's Attendants",
            "За максимального Decibel Rating: Bangboo крутяться вперед, велика "
            "Electric DMG. Невразливість, при влучанні запускає Quick Assist.\n"
            "**Особливість:** інші члени загону відновлюють 10 Energy, а наступний "
            "персонаж, що вийде на поле, — ще 20.\n"
            "**Lv.12:** 4234.2%.",
        ),
    ),
)

CORE_SKILL = page(
    "Core Skill",
    fields=(
        field(
            "Core Passive: Mini Destruction Partner",
            "Коли Rina відправляє Drusilla або Anastella в атаку, увесь загін "
            "отримує PEN Ratio: 25% від PEN Ratio Rina + 7.5–12% (12% на Core "
            "Skill F), максимум 30%. Ефект зникає, коли обидві Bangboo "
            "повертаються до Rina.",
        ),
        field(
            "Additional Ability: Banquet of Perfection",
            "**Умова:** у загоні є ще один агент з тим самим атрибутом (Electric) "
            "або з тієї ж фракції (Victoria Housekeeping Co.).\n"
            "- Shock від будь-кого із загону триває на 3 с довше;\n"
            "- поки на полі є ворог під Shock, Electric DMG усього загону +10%.",
        ),
        field(
            "Бонуси Core Skill F",
            "+14.4% PEN Ratio і +75 Base ATK (тричі по +4.8% PEN Ratio і +25 ATK).",
        ),
    ),
)

AWAKENED_POTENTIAL = page(
    "Awakened Potential",
    "Навички Potential Vision «Big Cleanup»; рівні та вартість — у «Бойових "
    "механіках».",
    fields=(
        field(
            "Basic Attack: Morning Cleanup",
            "Після EX Special Attack, Chain Attack або Ultimate Rina на 13 с входить "
            "у стан Spotless: кожні 2.5 с Drusilla або Anastella атакує ворога, "
            "Physical і Electric DMG, і дає 1 стак Fright (до 6). Оновлює таймер "
            "повернення Bangboo.\n"
            "**Lv.12:** 105.3% за кожен із 3 ударів.",
        ),
        field(
            "Basic Attack: Midnight Cleanup",
            "На 6 стаках Fright наступна Morning Cleanup витрачає всі стаки й "
            "замінюється цією атакою, Electric DMG. Оновлює таймер повернення "
            "Bangboo.\n"
            "**Lv.12:** 420.1%.",
        ),
        field(
            "Awakened Potential: Perfect Service",
            "+1.6% PEN Ratio. Поки діє бафф Core Passive, загін отримує ATK і DEF "
            "за кожен 1% PEN Ratio Rina: від 3 ATK / 2.5 DEF (II) до 8 ATK / "
            "6.5 DEF (VI), максимум 576 ATK і 468 DEF.",
        ),
    ),
)

SECTION = section(
    key="AlexandrinaSkills",
    label="Навички",
    summary="Набір навичок",
    pages=(
        BASIC_ATTACK,
        DODGE,
        ASSIST,
        SPECIAL_ATTACK,
        CHAIN_ULTIMATE,
        CORE_SKILL,
        AWAKENED_POTENTIAL,
    ),
)
