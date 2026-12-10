"""Aria: combat mechanics section (how her kit works together).

Sources: Fandom skill pages of Aria (Basic Attacks, Special Attacks, Chain
Attack, Ultimate, Core Passive, Additional Ability) and the in-game tutorial
"[Character Intro] Aria"; multipliers at skill Lv.12, Abloom at Core Skill F.
"""

from embeds.wiki.characters.sections import section

from .common import IMAGE_MECHANICS, field, page

PLAY_STYLE = page(
    "Стиль гри",
    "Aria — Ether Anomaly DPS, чий ігровий процес обертається навколо трьох елементів:",
    fields=(
        field(
            "Fandom Power",
            "Сфери, які Aria створює на полі атаками; вони миттєво підвищують "
            "заряд її Basic Attack: Perfect Pitch.",
        ),
        field(
            "Abloom",
            "Головне джерело шкоди: заряд III Perfect Pitch по ворогу під "
            "Attribute Anomaly завдає додаткову шкоду цієї Anomaly.",
        ),
        field(
            "Moment of Delusion",
            "Стан після Ultimate (до 15 с): посилений заряд III, стаки "
            "All-Out Cheering і +50 ATK усьому загону.",
        ),
        field(
            "Спрощений бойовий цикл:",
            "1. Basic Attack: Sweet Melody до 4-го удару, потім Special Attack: "
            "Full-Sugar Electronica - No Ice — по 1 Fandom Power.\n"
            "2. EX Special Attack: Fall Into Delusion → Instantly Hooked — по 3 "
            "Fandom Power за влучання.\n"
            "3. Маючи 2+ Fandom Power, затиснути Basic Attack: швидкий заряд III "
            "Perfect Pitch.\n"
            "4. Бити ним ворога під Anomaly (від Aria чи союзників), щоб викликати Abloom.\n"
            "5. Chain Attack дає ще 4 Fandom Power.\n"
            "6. Ultimate → Moment of Delusion: витратити All-Out Cheering на "
            "посилені заряди III.\n"
            "7. Повторити цикл.",
        ),
    ),
    image=IMAGE_MECHANICS,
)

FANDOM_POWER = page(
    "Fandom Power і Perfect Pitch",
    "Fandom Power — сфери на полі, а Basic Attack: Perfect Pitch — заряджена "
    "атака, яка їх поглинає.",
    fields=(
        field(
            "Як з'являється Fandom Power",
            "- 4-й удар Basic Attack: Sweet Melody — 1;\n"
            "- Special Attack: Full-Sugar Electronica - No Ice — 1;\n"
            "- кожен EX Special Attack при влучанні — 3;\n"
            "- Chain Attack: Dream Collab — 4;\n"
            "- активація Ether Veil — 4 (Additional Ability, не частіше ніж раз на 1 с);\n"
            "- кожен невитрачений стак All-Out Cheering — 2.",
        ),
        field(
            "Заряд Perfect Pitch",
            "Затисніть Basic Attack: до трьох рівнів заряду; атака спрацьовує, "
            "коли ви відпустите кнопку або заряд досягне максимуму. Кожна "
            "поглинута Fandom Power одразу дає +1 рівень заряду і +10% Ether "
            "Anomaly Buildup наступному Perfect Pitch (до 2 стаків). Під час "
            "заряду Anti-Interrupt вищий, а отримана шкода −40%.",
        ),
        field(
            "Швидкий заряд III",
            "Після 4-го удару Sweet Melody, No Ice, EX Special Attack, заряду III, "
            "Quick Assist, Chain Attack або Ultimate затисніть Basic Attack: "
            "2 Fandom Power одразу запускають заряд III.",
        ),
        field("Рівні заряду (Lv.12)", "I — 363%\nII — 415.1%\nIII — 550%", inline=True),
        field(
            "Чому заряд III",
            "Лише його удар викликає Abloom, а в Moment of Delusion він "
            "посилюється до 642.1%.",
            inline=True,
        ),
    ),
)

ABLOOM = page(
    "Abloom і Moment of Delusion",
    "Abloom — додаткова шкода від Anomaly, Moment of Delusion — стан після "
    "Ultimate, у якому Aria найсильніша.",
    fields=(
        field(
            "Abloom: умова",
            "Важкий удар заряду III Perfect Pitch по ворогу під Ether, Electric, "
            "Fire, Physical, Ice або Wind Anomaly. Не потребує власної шкали "
            "Anomaly: працює й з Anomaly союзників.",
        ),
        field(
            "Abloom: шкода (Core Skill F)",
            "Ще один екземпляр Attribute Anomaly DMG: частка від шкоди "
            "початкової Anomaly за кожні 10 початкової Anomaly Mastery.\n"
            "Ether — 27.5% · Fire — 35.7% · Electric — 14.3%\n"
            "Ice — 3.6% · Physical — 2.5% · Wind — 1.4%\n"
            "Якщо ціль у Stun, частка зростає ще на 50%.",
        ),
        field(
            "Moment of Delusion",
            "Ultimate: 100% Energy вводить Aria в цей стан до 15 с:\n"
            "- 3 стаки All-Out Cheering; під час заряду кожен стак дає +2 рівні заряду;\n"
            "- заряд III Perfect Pitch замінюється посиленою версією;\n"
            "- Ether Veil: Delusion Reprise — +50 ATK усьому загону на 30 с;\n"
            "- невитрачені стаки на вході й виході перетворюються на 2 Fandom Power кожен.",
        ),
        field(
            "Практичний вплив",
            "Abloom б'є тим сильніше, чим вища Anomaly Mastery, тож Aria любить "
            "загони, де Anomaly на ворогові тримається постійно, а Stun "
            "союзника посилює її ще більше.",
        ),
    ),
)

SECTION = section(
    key="AriaCombatMechanics",
    label="Бойові механіки",
    summary="Особливості бою",
    pages=(PLAY_STYLE, FANDOM_POWER, ABLOOM),
)
