"""Banyue: basic info section (overview and stats).

Sources: Fandom (Agent Infobox, Module:CentralData/Agents, Agent Promotions and
Stats, Core Skill Enhancement, Featured); HP/ATK/DEF/CRIT Rate cross-checked
with Prydwen. Impact, Anomaly Mastery, Anomaly Proficiency and Energy Regen
come from Prydwen only.
"""

from embeds.wiki.characters.sections import section

from .common import IMAGE_MINDSCAPE, IMAGE_PORTRAIT, field, page

OVERVIEW = page(
    "Огляд",
    "Banyue — Intelligent Construct і майстер бойових мистецтв, якого учні "
    "звуть «Banyue Shifu». Він тримає безіменну школу бойових мистецтв у "
    "Failume Heights, давно дружить з Yixuan із Yunkui Summit, а нині є одним "
    "із Judges Krampus Compliance Authority.\n\n"
    "У бою Banyue — Rupture DPS: уся його Fire DMG є Sheer DMG, що ігнорує DEF "
    "ворога. Він накопичує Wrathful Fires, входить у стан Visage of Wrath і "
    "розряджає серію EX Special Attack, які обирає комбінаціями кнопок, як у "
    "файтингу.",
    fields=(
        field("Ранг:", "<:Icon_AgentRank_S:1530870923085742111>", inline=True),
        field("Атрибут:", "<:Icon_Fire:1422213479208845332> Вогняний", inline=True),
        field("Спеціалізація:", "Rupture", inline=True),
        field("Фракція:", "Krampus Compliance Authority", inline=True),
        field("Тип атаки:", "Strike", inline=True),
        field("Бойова роль:", "Rupture DPS (Sheer DMG)", inline=True),
        field("Реліз:", "17 грудня 2025 (версія 2.4)", inline=True),
        field(
            "Отримання:",
            "Лімітований агент, Exclusive Channel «Through Night's Inferno»",
            inline=True,
        ),
        field(
            "Ексклюзивний W-Engine:",
            "[Wrathful Vajra](https://zenless-zone-zero.fandom.com/wiki/Wrathful_Vajra)",
            inline=True,
        ),
    ),
    image=IMAGE_MINDSCAPE,
)

STATS = page(
    "Характеристики",
    "*Характеристики на 60 рівні з повністю відкритим Core Skill F, без "
    "W-Engine і Drive Discs.*",
    fields=(
        field(
            "⠀",
            "- HP: 8 497\n- ATK: 859\n- DEF: 445\n- Impact: 95\n"
            "- CRIT Rate: 19.4%\n- CRIT DMG: 50%",
            inline=True,
        ),
        field(
            "⠀",
            "- Anomaly Mastery: 90\n- Anomaly Proficiency: 89\n"
            "- PEN Ratio: 0%\n- Energy Regen: 1.2",
            inline=True,
        ),
        field(
            "Технічна примітка",
            "Без Core Skill на 60 рівні: ATK 784 і CRIT Rate 5%. Core Skill F "
            "сумарно дає +75 Base ATK і +14.4% CRIT Rate (тричі по +25 ATK і "
            "+4.8% CRIT Rate).\n\n"
            "**Sheer Force** — головний стат Rupture: 30% ATK плюс, завдяки Core "
            "Passive, 0.1 за кожну одиницю Max HP. За цими характеристиками це "
            "приблизно 1 107 (розрахунок за формулою Fandom). PEN і PEN Ratio "
            "на Sheer DMG не впливають, а замість Energy Rupture-агенти "
            "використовують Adrenaline.",
        ),
    ),
    image=IMAGE_PORTRAIT,
)

SECTION = section(
    key="BanyueBasicInfo",
    label="Основна інформація",
    summary="Огляд персонажа",
    pages=(OVERVIEW, STATS),
)
