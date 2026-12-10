"""Rina: basic info section (overview and stats).

Sources: Fandom "Alexandrina Sebastiane" (Agent Infobox, Availability,
Featured, Core Skill Enhancement) and Module:CentralData/Agents (rank,
attribute, specialty, attack type, base HP/ATK/DEF and growth).
HP/ATK/DEF at Lv.60 are calculated from the module and match
zzz.gachabase.net; Impact, CRIT, Anomaly stats and Energy Regen come from
zzz.gachabase.net only (Impact and Anomaly Proficiency also match Sportskeeda).
"""

from embeds.wiki.characters.sections import section

from .common import field, page

OVERVIEW = page(
    "Огляд",
    "Alexandrina Sebastiane, або просто Rina, — головна покоївка та найдосвідченіша "
    "працівниця Victoria Housekeeping Co. Бездоганна, граційна й шляхетна, вона "
    "дуже дбає про те, яке враження справляє на інших.\n\n"
    "У бою Rina не б'є сама: вона командує двома Bangboo, "
    "Drusilla та Anastella. Поки вони в бою, увесь загін отримує PEN Ratio, а "
    "поруч з іншим Electric агентом або колегою з Victoria Housekeeping Rina ще "
    "й подовжує Shock і підсилює Electric DMG загону.",
    fields=(
        field("Ранг:", "<:Icon_AgentRank_S:1530870923085742111>", inline=True),
        field("Атрибут:", "<:Icon_Electric:1422213503967690817> Електричний", inline=True),
        field("Спеціалізація:", "Support", inline=True),
        field("Фракція:", "Victoria Housekeeping Co.", inline=True),
        field("Тип атаки:", "Strike", inline=True),
        field("Бойова роль:", "Support (PEN Ratio, Electric DMG)", inline=True),
        field("Реліз:", "<t:1720094400:D> (версія 1.0)", inline=True),
        field(
            "Отримання:",
            "Стандартний агент: постійний Signal Search «Star-Studded Cast» і "
            "кожен Exclusive Channel",
            inline=True,
        ),
        field(
            "Ексклюзивний W-Engine:",
            "[Weeping Cradle](https://zenless-zone-zero.fandom.com/wiki/Weeping_Cradle)",
            inline=True,
        ),
    ),
    image=(
        "https://static.wikia.nocookie.net/zenless-zone-zero/images/8/8d/"
        "Alexandrina_Sebastiane_Character_Sheet.png/revision/latest/scale-to-width-down/1280?cb=20250225043508"
    ),
)

STATS = page(
    "Характеристики",
    "*Рівень 60, Core Skill F, без W-Engine і Drive Discs.*",
    fields=(
        field(
            "⠀",
            "- HP: 8 609\n- ATK: 717\n- DEF: 600\n- Impact: 83\n"
            "- CRIT Rate: 5%\n- CRIT DMG: 50%",
            inline=True,
        ),
        field(
            "⠀",
            "- Anomaly Mastery: 93\n- Anomaly Proficiency: 92\n"
            "- PEN Ratio: 14.4%\n- Energy Regen: 1.2",
            inline=True,
        ),
        field(
            "Технічна примітка",
            "Core Skill F сумарно дає **+75 Base ATK** і **+14.4% PEN Ratio** "
            "(тричі по +25 ATK і +4.8% PEN Ratio). Без нього на 60 рівні: "
            "ATK 642 і PEN Ratio 0%.\n"
            "*Тому одні бази показують 642 ATK, а інші — 717: перша рахує чистий "
            "рівень, друга враховує Core Skill.*",
        ),
    ),
    image=(
        "https://static.wikia.nocookie.net/zenless-zone-zero/images/8/8e/"
        "Agent_Alexandrina_Sebastiane_Agent_Record.png/revision/latest?cb=20231110044139"
    ),
)

SECTION = section(
    key="AlexandrinaBasicInfo",
    label="Основна інформація",
    summary="Огляд персонажа",
    pages=(OVERVIEW, STATS),
)
