"""Remielle: skills section, one page per standard ZZZ skill category.

Sources: Fandom skill pages of Remielle Dan (Skill Infobox and Skill Scaling);
DMG multipliers at skill Lv.12 (Daze for Defensive Assist, which deals no DMG).
"""

from embeds.wiki.characters.sections import section

from .common import field, page

BASIC_ATTACK = page(
    "Basic Attack",
    "Уся шкода Remielle — Lumiflux DMG (атрибут бере від наступного агента в загоні).",
    fields=(
        field(
            "Basic Attack: Leap",
            "До 4 ударів уперед. Влучання дають Floating Radiance (5 / 5 / 15 / 35), "
            "4-й удар накладає 1 Lumiflux Buildup.\n"
            "**Lv.12:** 63.1% / 109.5% / 169% / 501.6%.",
        ),
        field(
            "Basic Attack: Solo Dance",
            "Затиснути Basic Attack: удар по області попереду, +30 Floating Radiance.\n"
            "**Lv.12:** 193.3%.",
        ),
        field(
            "Basic Attack: Rainbow's End",
            "Затиснути Basic Attack, коли є Voidflare: потужна атака по великій "
            "області. Дає 120 Floating Radiance, запускає Luminize і витрачає всі "
            "Voidflare.\n"
            "**Lv.12:** 390.8%, Luminize — 160%.",
        ),
        field(
            "Basic Attack: Fleeting Grace",
            "Посилена Rainbow's End у стані Luminous Reflection (після Assist: Flower "
            "& Feather Dance або Chain Attack). Ті самі ефекти, більша шкода.\n"
            "**Lv.12:** 1194.5%, Luminize — 320%.",
        ),
    ),
)

DODGE = page(
    "Dodge",
    "Ухилення та атаки після нього.",
    fields=(
        field("Dodge: Retreating Light", "Швидкий ривок-ухилення з невразливістю."),
        field(
            "Dash Attack: Keen Light",
            "Basic Attack під час ухилення: швидкий удар уперед.\n**Lv.12:** 78.6%.",
        ),
        field(
            "Dodge Counter: Mirrored Shadow",
            "Basic Attack після Perfect Dodge: потужний удар по цілі, невразливість.\n"
            "**Lv.12:** 429%.",
        ),
    ),
)

ASSIST = page(
    "Assist",
    "Remielle має Defensive Assist і окремий Assist для повернення з Phase Flow.",
    fields=(
        field(
            "Quick Assist: Featherglow Rebirth",
            "Коли активного агента підкинуто: удар по цілі, невразливість.\n"
            "**Lv.12:** 65.5%.",
        ),
        field(
            "Defensive Assist: Fleeting Light",
            "Парирує атаку ворога й завдає великого Daze, невразливість.\n"
            "**Lv.12 Daze:** Light — 407.7%, Heavy — 514.4%, Chain — 250.4%.",
        ),
        field(
            "Assist Follow-Up: Awakening Glimmer",
            "Basic Attack після Defensive Assist: серія ударів по цілі, невразливість.\n"
            "**Lv.12:** 762.8%.",
        ),
        field(
            "Assist: Flower & Feather Dance",
            "Вихід на поле з атакою по великій області (автоматично після Phase Flow). "
            "Коштує 40 Floating Radiance, але безкоштовна, якщо її лишилося 90 або "
            "менше. Дає Luminous Reflection, подовжує Stun ворога на 3 с (раз за "
            "Stun), запускає Luminize, невразливість.\n"
            "**Lv.12:** 907.8%, Luminize — 320%.",
        ),
    ),
)

SPECIAL_ATTACK = page(
    "Special Attack",
    "Звичайна атака, EX і вхід у Phase Flow.",
    fields=(
        field(
            "Special Attack: Sliver of Light",
            "Дальня атака вперед.\n**Lv.12:** 100.5%.",
        ),
        field(
            "EX Special Attack: Ode to Dawn",
            "Потужна атака по великій області, накладає 2 Lumiflux Buildup, "
            "невразливість. Якщо на вході в бій у Remielle менше 60 Energy, вона "
            "відновлюється до 60 (в Investigation Zone — раз на 180 с).\n"
            "**Energy:** 60. **Lv.12:** 1443.1%.",
        ),
        field(
            "Special Attack: Ode to Dawn - Radiant Turn",
            "На 120 Floating Radiance: затиснути Special Attack після Special/EX "
            "(Stance Shift) і змінити агента — Remielle входить у Phase Flow, загін "
            "отримує +18% DMG на 60 с.\n"
            "**Lv.12:** 329.7%.\n"
            "*Докладніше — у «Бойових механіках».*",
        ),
    ),
)

CHAIN_ULTIMATE = page(
    "Chain Attack / Ultimate",
    "Найсильніші атаки Remielle.",
    fields=(
        field(
            "Chain Attack: Interwoven Dance Steps",
            "Серія атак по великій області попереду, невразливість. Дає Luminous "
            "Reflection і після завершення накладає 2 Lumiflux Buildup. Це єдиний "
            "спосіб вивести Remielle на поле під час Phase Flow.\n"
            "**Lv.12:** 1570.6%.",
        ),
        field(
            "Ultimate: Dazzling Curtain Call",
            "За максимального Decibel Rating: атака по великій області попереду, "
            "невразливість. Після влучання запускає Luminize.\n"
            "**Lv.12:** 4019.4%, Luminize — 336%.",
        ),
    ),
)

CORE_SKILL = page(
    "Core Skill",
    fields=(
        field(
            "Core Passive: Temporal Patterns = Stilled Colors",
            "- Refringe Coefficient = 0.02% від Anomaly Proficiency; +10%, якщо в "
            "загоні 3 Anomaly агенти;\n"
            "- Refringe через союзника дає Voidflare (зберігаються 3 останні);\n"
            "- Flower & Feather Dance, Ultimate, Rainbow's End і Fleeting Grace "
            "запускають Luminize: Attribute Anomaly DMG за силою Voidflare;\n"
            "- множник Luminize зростає на 0.1–0.2% за кожну одиницю Anomaly "
            "Proficiency (0.2% на Core Skill F);\n"
            "- Voidflare зникають на вході в Phase Flow і після Rainbow's End / "
            "Fleeting Grace.",
        ),
        field(
            "Additional Ability: Invitation to Bloom",
            "**Умова:** у загоні є ще Anomaly агент або агент з тієї ж фракції.\n"
            "- за 1 / 2 / 3 Anomaly агентів у загоні: на вході в бій ATK усього "
            "загону +6% / 12% / 40% від початкового ATK Remielle (до 1 600), а її "
            "Daze у Phase Flow +6% / 12% / 35%;\n"
            "- разом з Lumiflux Buildup накладає Prismatic: +15% Anomaly Buildup Rate "
            "загону по цілі (ще 8 с після зняття).",
        ),
        field(
            "Бонуси Core Skill F",
            "+75 Base ATK і +54 Anomaly Proficiency (тричі по +25 ATK і +18 AP).",
        ),
    ),
)

SECTION = section(
    key="RemielleSkills",
    label="Навички",
    summary="Набір навичок",
    pages=(BASIC_ATTACK, DODGE, ASSIST, SPECIAL_ATTACK, CHAIN_ULTIMATE, CORE_SKILL),
)
