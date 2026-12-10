"""Ellen Joe: basic info section (overview and stats).

Sources: Fandom `Ellen Joe` (Agent Infobox, Featured, Core Skill Enhancement),
`Module:CentralData/Agents` (rank, attribute, specialty, attack type, base
stats), `Mellow Waveride` (Exclusive Channel). Lv.60 stats cross-checked with
gachabase (938 ATK / 19.4% CRIT Rate with Core Skill) and Game8 (863 ATK
without it).
"""

from embeds.wiki.characters.sections import section

from .common import IMAGE_AGENT_RECORD, field, page

OVERVIEW = page(
    "Огляд",
    "Ellen Joe — найновіша покоївка Victoria Housekeeping Co., Thiren-акула, "
    "яка паралельно навчається в школі New Eridu. Вона лінива, вічно сонна й "
    "не любить нічого, що забирає сили, але з підтримкою команди здатна "
    "показати грізну міць.\n\n"
    "У бою Ellen — Ice DPS, що б'є гігантськими ножицями. Вона накопичує "
    "заряди Flash Freeze зарядженими ривками й EX Special Attack, а потім "
    "витрачає їх на потужні крижані Basic Attack.",
    fields=(
        field("Ранг:", "<:Icon_AgentRank_S:1530870923085742111>", inline=True),
        field("Атрибут:", "<:Icon_Ice:1422213464071475302> Крижаний", inline=True),
        field("Спеціалізація:", "Attack", inline=True),
        field("Фракція:", "Victoria Housekeeping Co.", inline=True),
        field("Тип атаки:", "Slash", inline=True),
        field("Бойова роль:", "Ice DPS", inline=True),
        field("Реліз:", "<t:1720094400:D> (версія 1.0)", inline=True),
        field(
            "Отримання:",
            "Лімітований агент, Exclusive Channel «Mellow Waveride»",
            inline=True,
        ),
        field(
            "Ексклюзивний W-Engine:",
            "[Deep Sea Visitor](https://zenless-zone-zero.fandom.com/wiki/Deep_Sea_Visitor)",
            inline=True,
        ),
    ),
    image=IMAGE_AGENT_RECORD,
)

STATS = page(
    "Характеристики",
    "*Характеристики на 60 рівні з повністю відкритим Core Skill F, без "
    "W-Engine і Drive Discs.*",
    fields=(
        field(
            "⠀",
            "- HP: 7 673\n- ATK: 938\n- DEF: 606\n- Impact: 93\n"
            "- CRIT Rate: 19,4%\n- CRIT DMG: 50%",
            inline=True,
        ),
        field(
            "⠀",
            "- Anomaly Mastery: 94\n- Anomaly Proficiency: 93\n"
            "- PEN Ratio: 0%\n- Energy Regen: 1,2",
            inline=True,
        ),
        field(
            "Технічна примітка",
            "Без бонусів Core Skill на 60 рівні: ATK 863 і CRIT Rate 5%.\n\n"
            "Core Skill F сумарно надає:\n"
            "- +75 Base ATK;\n"
            "- +14,4% CRIT Rate.\n\n"
            "*Тому в одних базах видно 863 ATK і 5% CRIT Rate, а в інших — "
            "938 ATK і 19,4%: друга цифра враховує Core Skill.*",
        ),
    ),
)

SECTION = section(
    key="EllenBasicInfo",
    label="Основна інформація",
    summary="Огляд персонажа",
    pages=(OVERVIEW, STATS),
)
