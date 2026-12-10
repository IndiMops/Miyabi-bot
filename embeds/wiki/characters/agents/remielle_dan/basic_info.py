"""Remielle: basic info section (overview and stats).

Sources: Fandom (Remielle Dan infobox, Module:CentralData/Agents, Featured
section, Paradise Regained). Lv.60 HP/ATK/DEF are computed from the module and
match the Fandom stats table; Impact, Anomaly Mastery, Anomaly Proficiency and
Energy Regen come from gachabase (AP cross-checked with allthings.how).
"""

from embeds.wiki.characters.sections import section

from .common import IMAGE_CHARACTER_REVEAL, IMAGE_PORTRAIT, field, page

OVERVIEW = page(
    "Огляд",
    "Remielle Dan — одна з перших семи, хто отримав титул Void Hunter, колишній "
    "Lieutenant Colonel "
    "Guard of Staves, а тепер учасниця таємної організації Covenant of Dayat. "
    "Її титул — «Void Hunter: Temporal Lumiflux».\n\n"
    "У бою вона — Anomaly-агент першого атрибуту Lumiflux: її шкода бере "
    "атрибут наступного агента в загоні, вона посилює Anomaly союзників через "
    "Refringe і може воювати поза полем у стані Phase Flow.",
    fields=(
        field("Ранг:", "<:Icon_AgentRank_S:1530870923085742111>", inline=True),
        field("Атрибут:", "Lumiflux", inline=True),
        field(
            "Спеціалізація:",
            "<:Icon_Anomaly:1530871749804036136> Аномалія",
            inline=True,
        ),
        field("Фракція:", "Covenant of Dayat", inline=True),
        field("Тип атаки:", "Slash", inline=True),
        field("Бойова роль:", "Anomaly, підсилення Anomaly загону", inline=True),
        field("Реліз:", "<t:1785326400:D> (версія 3.1)", inline=True),
        field(
            "Отримання:",
            "Лімітований агент, Exclusive Channel «Paradise Regained»",
            inline=True,
        ),
        field(
            "Ексклюзивний W-Engine:",
            "[Ode of Resurrected Wings]"
            "(https://zenless-zone-zero.fandom.com/wiki/Ode_of_Resurrected_Wings)",
            inline=True,
        ),
    ),
    image=IMAGE_PORTRAIT,
)

STATS = page(
    "Характеристики",
    "*Характеристики на 60 рівні з повністю відкритим Core Skill F, без "
    "W-Engine і Drive Discs.*",
    fields=(
        field(
            "⠀",
            "- HP: 7 482\n- ATK: 823\n- DEF: 600\n- Impact: 83\n"
            "- CRIT Rate: 5%\n- CRIT DMG: 50%",
            inline=True,
        ),
        field(
            "⠀",
            "- Anomaly Mastery: 115\n- Anomaly Proficiency: 170\n"
            "- PEN Ratio: 0%\n- Energy Regen: 1,2",
            inline=True,
        ),
        field(
            "Технічна примітка",
            "Без бонусів Core Skill на 60 рівні: ATK 748 і Anomaly Proficiency 116.\n\n"
            "Core Skill F сумарно надає:\n- +75 Base ATK\n- +54 Anomaly Proficiency.\n\n"
            "*Тому в одних базах видно 748 ATK і 116 AP, а в інших — 823 ATK і 170 AP.*",
        ),
    ),
    image=IMAGE_CHARACTER_REVEAL,
)

SECTION = section(
    key="RemielleBasicInfo",
    label="Основна інформація",
    summary="Огляд персонажа",
    pages=(OVERVIEW, STATS),
)
