"""Aria: basic info section (overview and stats).

Sources: Fandom (Agent Infobox, Module:CentralData/Agents, rendered stats and
Featured sections, Core Skill Enhancement); Impact, Anomaly Mastery, Anomaly
Proficiency, and Energy Regen from gachabase (single source).
"""

from embeds.wiki.characters.sections import section

from .common import IMAGE_CONCEPT, IMAGE_PORTRAIT, field, page

OVERVIEW = page(
    "Огляд",
    "Aria — головна вокалістка й обличчя ідол-гурту Angels of Delusion. За "
    "яскравим сценічним образом ховається A-H0L0 Type Intelligent Tactical "
    "Construct, створений для бою, який понад усе хоче дарувати людям надію "
    "своїм голосом.\n\n"
    "У бою вона — Ether Anomaly DPS: збирає на полі Fandom Power, заряджає "
    "Basic Attack: Perfect Pitch і завершальним ударом викликає Abloom — "
    "додаткову шкоду від будь-якої Attribute Anomaly на ворогові. Ultimate "
    "переводить її в стан Moment of Delusion і підсилює ATK усього загону.",
    fields=(
        field("Ранг:", "<:Icon_AgentRank_S:1530870923085742111>", inline=True),
        field("Атрибут:", "<:Icon_Ether:1422213491674189937> Ефір", inline=True),
        field("Спеціалізація:", "<:Icon_Anomaly:1530871749804036136> Аномалія", inline=True),
        field("Фракція:", "Angels of Delusion", inline=True),
        field("Тип атаки:", "Strike", inline=True),
        field("Бойова роль:", "Anomaly DPS", inline=True),
        field("Реліз:", "4 березня 2026 (версія 2.6)", inline=True),
        field(
            "Отримання:",
            "Лімітований агент, Exclusive Channel «Neon Angel»",
            inline=True,
        ),
        field(
            "Ексклюзивний W-Engine:",
            "[Angel in the Shell](https://zenless-zone-zero.fandom.com/wiki/Angel_in_the_Shell)",
            inline=True,
        ),
    ),
    image=IMAGE_CONCEPT,
)

STATS = page(
    "Характеристики",
    "*Характеристики на 60 рівні з повністю відкритим Core Skill F, без W-Engine і Drive Discs.*",
    fields=(
        field(
            "⠀",
            "- HP: 7 749\n- ATK: 863\n- DEF: 619\n- Impact: 87\n- CRIT Rate: 5%\n- CRIT DMG: 50%",
            inline=True,
        ),
        field(
            "⠀",
            "- Anomaly Mastery: 151\n- Anomaly Proficiency: 116\n- PEN Ratio: 0%\n- Energy Regen: 1,2",
            inline=True,
        ),
        field(
            "Технічна примітка",
            "Без Core Skill на 60 рівні: Base ATK 788 і Anomaly Mastery 115. "
            "Core Skill F додає +75 Base ATK і +36 Anomaly Mastery, тому бази "
            "показують або 788 ATK, або 863.\n"
            "Core Passive у бою додатково дає +90 Anomaly Proficiency на Core "
            "Skill F (+45 на базовому рівні); у таблиці цього бонусу немає.",
        ),
    ),
    image=IMAGE_PORTRAIT,
)

SECTION = section(
    key="AriaBasicInfo",
    label="Основна інформація",
    summary="Огляд персонажа",
    pages=(OVERVIEW, STATS),
)
