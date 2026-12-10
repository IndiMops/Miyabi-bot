"""Aria: skills section, one page per standard ZZZ skill category.

Sources: Fandom skill pages of Aria; DMG multipliers at skill Lv.12
(Daze for Defensive Assist, which deals no DMG). The "Coordinated" variants
of Perfect Pitch are left out: the sources do not explain when they apply.
"""

from embeds.wiki.characters.sections import section

from .common import field, page

BASIC_ATTACK = page(
    "Basic Attack",
    "Звичайна серія ударів і заряджена атака, що поглинає Fandom Power.",
    fields=(
        field(
            "Basic Attack: Sweet Melody",
            "До 4 ударів уперед, Ether DMG.\n"
            "**Особливість:** влучання 4-м ударом створює 1 Fandom Power.\n"
            "**Lv.12:** 67.3% / 144.2% / 188.4% / 388.9%.",
        ),
        field(
            "Basic Attack: Perfect Pitch",
            "Заряджена атака (затисніть Basic Attack): до трьох рівнів заряду, потім "
            "потужний удар униз перед собою, велика Ether DMG.\n"
            "**Особливість:** поглинає Fandom Power (+1 рівень заряду кожна); "
            "2 Fandom Power після певних дій одразу дають заряд III; заряд III "
            "викликає Abloom. Під час заряду −40% отриманої шкоди, під час удару "
            "невразливість.\n"
            "**Lv.12:** I — 363%, II — 415.1%, III — 550%; посилений III — 642.1%.\n"
            "*Докладніше — у «Бойових механіках».*",
        ),
    ),
)

DODGE = page(
    "Dodge",
    "Ухилення та атаки після нього не скидають лічильник серії Sweet Melody.",
    fields=(
        field("Dodge: On-Beat Precision", "Швидкий ривок-ухилення з невразливістю."),
        field(
            "Dash Attack: Silky-Smooth Combo",
            "Basic Attack під час ухилення: швидкий ривок з ударом уперед, Ether DMG.\n"
            "**Lv.12:** 92%.",
        ),
        field(
            "Dodge Counter: Slide-Shift Variation",
            "Basic Attack після Perfect Dodge: потужний удар по цілі, Ether DMG, "
            "невразливість. Після нього можна одразу продовжити 3-м ударом Sweet Melody.\n"
            "**Lv.12:** 483.2%.",
        ),
    ),
)

ASSIST = page(
    "Assist",
    "Aria має Defensive Assist: парирування замість ухилення.",
    fields=(
        field(
            "Quick Assist: Shatter Fantasy",
            "Assist, коли активного персонажа підкинуто: потужний удар по цілі, "
            "Ether DMG, невразливість. Далі можна одразу 3-й удар Sweet Melody, "
            "а з 2 Fandom Power — швидкий заряд III Perfect Pitch.\n"
            "**Lv.12:** 100.2%.",
        ),
        field(
            "Defensive Assist: Clutch Save",
            "Assist перед ударом ворога по активному персонажу: парирує атаку й "
            "завдає великого Daze, невразливість.\n"
            "**Lv.12 Daze:** Light — 407.7%, Heavy — 514.4%, Chain — 250.4%.",
        ),
        field(
            "Assist Follow-Up: Encore Song",
            "Basic Attack після Defensive Assist: потужна серія ударів по цілі, "
            "велика Ether DMG, невразливість. Після нього доступний Special "
            "Attack: Full-Sugar Electronica - No Ice.\n"
            "**Lv.12:** 727.6%.",
        ),
    ),
)

SPECIAL_ATTACK = page(
    "Special Attack",
    "Звичайний Special Attack, його швидка версія та два EX Special Attack по 40 Energy.",
    fields=(
        field(
            "Special Attack: Full-Sugar Electronica",
            "Удар ногою вперед, Ether DMG; підвищений Anti-Interrupt.\n"
            "**Lv.12:** 109.3%.",
        ),
        field(
            "Special Attack: Full-Sugar Electronica - No Ice",
            "Після 4-го удару Sweet Melody, Assist Follow-Up, Chain Attack або "
            "Ultimate: швидший удар ногою, Ether DMG, невразливість. Влучання "
            "створює 1 Fandom Power.\n"
            "**Lv.12:** 129.7%.",
        ),
        field(
            "EX Special Attack: Fall Into Delusion",
            "Потужний удар ногою, а за ним звукова хвиля, Ether DMG, невразливість. "
            "Влучання створює 3 Fandom Power.\n"
            "**Energy:** 40. **Lv.12:** 1022.7%.",
        ),
        field(
            "EX Special Attack: Instantly Hooked",
            "Продовження Fall Into Delusion: потужний удар униз перед собою, Ether "
            "DMG, невразливість. Влучання створює ще 3 Fandom Power.\n"
            "**Energy:** 40. **Lv.12:** 1089%.",
        ),
    ),
)

CHAIN_ULTIMATE = page(
    "Chain Attack / Ultimate",
    "Найсильніші атаки Aria.",
    fields=(
        field(
            "Chain Attack: Dream Collab",
            "Серія атак уперед, велика Ether DMG, невразливість. На початку "
            "створює 4 Fandom Power.\n"
            "**Lv.12:** 1632.4%.",
        ),
        field(
            "Ultimate: 100% Energy",
            "За максимального Decibel Rating: кілька потужних пострілів по цілі, "
            "велика Ether DMG, невразливість.\n"
            "**Особливість:** вводить у Moment of Delusion (до 15 с), дає 3 стаки "
            "All-Out Cheering і вмикає Ether Veil: Delusion Reprise (+50 ATK "
            "загону на 30 с).\n"
            "**Lv.12:** 3245%.",
        ),
    ),
)

CORE_SKILL = page(
    "Core Skill",
    fields=(
        field(
            "Core Passive: Innate Stage Presence",
            "- +Anomaly Proficiency: від 45 до 90 на Core Skill F;\n"
            "- важкий удар заряду III Perfect Pitch по ворогу під Ether, Electric, "
            "Fire, Physical, Ice або Wind Anomaly викликає **Abloom**: ще один "
            "екземпляр шкоди цієї Anomaly, частка від неї за кожні 10 початкової "
            "Anomaly Mastery (Core Skill F: Ether 27.5%, Fire 35.7%, Electric 14.3%, "
            "Ice 3.6%, Physical 2.5%, Wind 1.4%);\n"
            "- якщо ціль у Stun, частка зростає ще на 50%.",
        ),
        field(
            "Additional Ability: Collaborative Stage",
            "**Умова:** у загоні є Stun, Support або Anomaly агент чи агент з тієї "
            "ж фракції.\n"
            "- активація Ether Veil створює 4 Fandom Power (не частіше ніж раз на 1 с);\n"
            "- Corruption (Ether Anomaly), яку накладає будь-хто із загону, триває на 3 с довше.",
        ),
        field(
            "Бонуси Core Skill F",
            "+75 Base ATK і +36 Anomaly Mastery (тричі по +25 ATK і +12 AM).",
        ),
    ),
)

SECTION = section(
    key="AriaSkills",
    label="Навички",
    summary="Набір навичок",
    pages=(BASIC_ATTACK, DODGE, ASSIST, SPECIAL_ATTACK, CHAIN_ULTIMATE, CORE_SKILL),
)
