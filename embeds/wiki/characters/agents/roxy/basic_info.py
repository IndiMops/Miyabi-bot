"""Roxy: basic info section (overview and stats).

Sources: Fandom "Roxy Ifrita Pryce" (Agent Infobox, Featured section, Core
Skill Enhancement), the "Cindernight Respite" page (Exclusive Channel),
"Crimson Moon Casket", and Module:CentralData/Agents (rank, attribute,
specialty, attack type, base HP/ATK/DEF and growth).
HP/ATK/DEF at Lv.60 are calculated from the module and match
zzz.gachabase.net; CRIT DMG, Anomaly stats and Energy Regen come from
zzz.gachabase.net only. Base Impact is left out: gachabase shows 78 in an
early 3.2 data build and 100 in later builds.
"""

from embeds.wiki.characters.sections import section

from .common import field, page

OVERVIEW = page(
    "Огляд",
    "Roxy Ifrita Pryce — керуюча Flint Workshop, близька подруга та права рука "
    "Claret Flint, голови родини Flint. Вона асистентка, домоправителька й "
    "майстриня-ковалиня в одній особі, яка працює так багато, що про неї "
    "складають нічні легенди Vyrium.\n\n"
    "У бою Roxy — Wind Stun агент з величезною труною-молотом. Вона витрачає "
    "Energy на керований смерч Whirlwind, перетворює її на Wind Energy і Eyes "
    "of the Storm, а їх детонація створює вітрові бурі з великим Daze. Крім "
    "того, вона підсилює CRIT DMG загону через Windswept і Contamination.",
    fields=(
        field("Ранг:", "<:Icon_AgentRank_S:1530870923085742111>", inline=True),
        field("Атрибут:", "Вітер (Wind)", inline=True),
        field("Спеціалізація:", "Stun", inline=True),
        field("Фракція:", "Flint Workshop", inline=True),
        field("Тип атаки:", "Strike", inline=True),
        field("Бойова роль:", "Stun, бафер CRIT DMG", inline=True),
        field("Реліз:", "<t:1790769600:D> (версія 3.2)", inline=True),
        field(
            "Отримання:",
            "Лімітований агент, Exclusive Channel «Cindernight Respite»",
            inline=True,
        ),
        field(
            "Ексклюзивний W-Engine:",
            "[Crimson Moon Casket](https://zenless-zone-zero.fandom.com/wiki/Crimson_Moon_Casket)",
            inline=True,
        ),
    ),
    image=(
        "https://static.wikia.nocookie.net/zenless-zone-zero/images/c/c8/"
        "Mindscape_Roxy_Ifrita_Pryce_Full.png/revision/latest/scale-to-width-down/1280?cb=20260930225521"
    ),
)

STATS = page(
    "Характеристики",
    "*Рівень 60, Core Skill F, без W-Engine і Drive Discs.*",
    fields=(
        field(
            "⠀",
            "- HP: 8 418\n- ATK: 741\n- DEF: 641\n"
            "- CRIT Rate: 19.4%\n- CRIT DMG: 50%",
            inline=True,
        ),
        field(
            "⠀",
            "- Anomaly Mastery: 110\n- Anomaly Proficiency: 63\n"
            "- PEN Ratio: 0%\n- Energy Regen: 1.2",
            inline=True,
        ),
        field(
            "Технічна примітка",
            "Core Skill F сумарно дає **+75 Base ATK** і **+14.4% CRIT Rate** "
            "(тричі по +25 ATK і +4.8% CRIT Rate). Без нього на 60 рівні: "
            "ATK 666 і CRIT Rate 5%.\n"
            "*Тому одні бази показують 666 ATK, а інші — 741: перша рахує чистий "
            "рівень, друга враховує Core Skill.*",
        ),
        field(
            "Energy Regen → ATK та Impact",
            "Core Passive перетворює початковий Energy Regen понад 1.2 на ATK та "
            "Impact: кожні 0.01 дають +5 ATK (до +960) і +0.4 Impact (до +76.8). "
            "Тому реальні ATK та Impact Roxy залежать від спорядження з Energy Regen.",
        ),
    ),
)

SECTION = section(
    key="RoxyBasicInfo",
    label="Основна інформація",
    summary="Огляд персонажа",
    pages=(OVERVIEW, STATS),
)
