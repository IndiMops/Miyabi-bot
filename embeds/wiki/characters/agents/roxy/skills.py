"""Roxy: skills section, one page per standard ZZZ skill category.

Sources: Fandom skill pages of Roxy (Category:Roxy Ifrita Pryce Skills);
DMG and Daze multipliers at skill Lv.12 (Daze only for Defensive Assist,
which deals no DMG); Core Passive values at Core Skill F.
"""

from embeds.wiki.characters.sections import section

from .common import field, page

BASIC_ATTACK = page(
    "Basic Attack",
    "Удари труною-молотом; усі атаки Roxy завдають Wind DMG.",
    fields=(
        field(
            "Basic Attack: Do Stay a While",
            "До 4 ударів уперед, Wind DMG.\n"
            "**Lv.12 DMG:** 105.2% / 216.8% / 345.1% / 385%.\n"
            "**Lv.12 Daze:** 89% / 153.8% / 216.9% / 258.8%.",
        ),
    ),
)

DODGE = page(
    "Dodge",
    "Ухилення та атаки після нього.",
    fields=(
        field("Dodge: Excuse Me", "Швидке ухилення вбік."),
        field(
            "Dash Attack: Forgive My Rudeness",
            "Basic Attack під час ухилення: удар уперед, Wind DMG.\n"
            "**Lv.12:** 71.9% DMG, 45.5% Daze.",
        ),
        field(
            "Dodge Counter: Returned Courtesy",
            "Basic Attack після Perfect Dodge: удар по ворогах попереду, Wind DMG, "
            "невразливість.\n"
            "**Lv.12:** 784.7% DMG, 421.3% Daze.",
        ),
    ),
)

ASSIST = page(
    "Assist",
    "Roxy має Defensive Assist і може лишитися на полі після нього.",
    fields=(
        field(
            "Quick Assist: At Your Service",
            "Assist, коли активного персонажа підкинуто: удар по ворогах попереду, "
            "Wind DMG, невразливість.\n"
            "**Lv.12:** 202% DMG, 128.2% Daze.",
        ),
        field(
            "Defensive Assist: Allow Me to Assist",
            "Assist перед ударом ворога: парирує атаку й завдає великого Daze; під "
            "щільними атаками витрачає менше Assist Points. Невразливість.\n"
            "**Lv.12 Daze:** Light — 407.7%, Heavy — 514.4%, Chain — 250.4%.",
        ),
        field(
            "Assist: More Overtime?",
            "Ще раз Assist після Defensive Assist: Roxy лишається на полі й б'є "
            "ворогів попереду, Wind DMG; рахується як Basic Attack. Невразливість.\n"
            "**Lv.12:** 78.6% DMG, 99% Daze.",
        ),
        field(
            "Assist Follow-Up: Midnight Code",
            "Basic Attack після Defensive Assist: удар по ворогах попереду, Wind "
            "DMG, невразливість.\n"
            "**Lv.12:** 1223.2% DMG, 688.6% Daze.",
        ),
    ),
)

SPECIAL_ATTACK = page(
    "Special Attack",
    "Звичайний Special Attack, EX-атака зі смерчем і автоматичні атаки за Wind "
    "Energy.",
    fields=(
        field(
            "Special Attack: Much Obliged",
            "Удар уперед, Wind DMG.\n**Lv.12:** 102.6% DMG, 97.6% Daze.",
        ),
        field(
            "EX Special Attack: Don't Catch a Chill",
            "Ковзання вперед, Wind DMG. Затисніть EX під час ковзання — стан "
            "**Whirlwind**: смерч, яким керують стіком, б'є ворогів на шляху й "
            "постійно витрачає Energy. Кінчається, коли Energy вичерпано або EX "
            "відпущено без руху стіка; далі автоматично Kindly Rest in Peace. "
            "Невразливість.\n"
            "**Energy:** 25; у Whirlwind — 30 за секунду.\n"
            "**Lv.12:** ковзання 28% DMG; Whirlwind 2608.6% DMG, 695.1% Daze.",
        ),
        field(
            "EX Special Attack: Kindly Rest in Peace",
            "Після Don't Catch a Chill: витрачає всю Wind Energy на постріл вітровою "
            "гарматою, Wind DMG. За кожну Wind Energy — додатковий вибух і 1 Eye of "
            "the Storm. Невразливість.\n"
            "**Lv.12:** 63.8% DMG, 41.3% Daze; вибух — 52.5%.",
        ),
        field(
            "Special Attack: Forgive Me for Not Seeing You Off",
            "Після Kindly Rest in Peace спрацьовує сам, коли Eyes of the Storm і "
            "Wind Energy разом ≥ 3: кидок молота, Wind DMG, детонує до 3 Eyes of "
            "the Storm (Miniature або Giant Windstorm). Невразливість.\n"
            "**Lv.12:** 500.8% DMG, 106.9% Daze.\n"
            "*Докладніше — у «Бойових механіках».*",
        ),
    ),
)

CHAIN_ULTIMATE = page(
    "Chain Attack / Ultimate",
    "Найсильніші атаки Roxy.",
    fields=(
        field(
            "Chain Attack: Gale-Burial Great Hammer",
            "Потужний удар по ворогах попереду, велика Wind DMG, невразливість.\n"
            "**Lv.12:** 1805.3% DMG, 487.3% Daze.",
        ),
        field(
            "Ultimate: Requiem for the Night-Burial",
            "За максимального Decibel Rating: потужний удар по великій області "
            "попереду, велика Wind DMG, невразливість.\n"
            "**Особливість:** після завершення дає 1 Wind Energy.\n"
            "**Lv.12:** 4263.3% DMG, 1582.3% Daze.",
        ),
    ),
)

CORE_SKILL = page(
    "Core Skill",
    fields=(
        field(
            "Core Passive: Warm Night's Embrace",
            "- +1 Wind Energy за кожні 25 витраченої Energy (максимум 3);\n"
            "- початковий Energy Regen понад 1.2: кожні 0.01 дають +5 ATK (до +960) "
            "і +0.4 Impact (до +76.8);\n"
            "- Forgive Me for Not Seeing You Off по ворогу з Windswept викликає "
            "Cleanse;\n"
            "- Contamination або Cleanse від будь-кого в загоні: на 50 с загін "
            "отримує +0.4% CRIT DMG за кожен 1% CRIT Rate Roxy (до +40%), Armorer — "
            "+0.2% Laceration DMG (до +20%), для Wind DMG і DMG відповідного "
            "атрибута;\n"
            "- повторний Windswept на ворогові теж дає цей бафф.\n"
            "*Максимуми вказано для Core Skill F.*",
        ),
        field(
            "Additional Ability: Porcelloy Heart",
            "**Умова:** у загоні є ще Attack, Rupture або Armorer агент.\n"
            "- DMG Roxy +8% і ще +1.2% за кожен рівень персонажа (до +80%);\n"
            "- влучання загону: Stun DMG Multiplier ворога +30%, Stun на 2 с довше;\n"
            "- під Windswept пряма Wind DMG і DMG атрибута Contamination +8%;\n"
            "- +40 Energy на вході в бій (в Investigation Zone — раз на 180 с);\n"
            "- Windswept загону триває на 20 с довше;\n"
            "- EX Special Attack: Anomaly Buildup Rate Roxy +30% на 50 с.",
        ),
        field(
            "Бонуси Core Skill F",
            "+75 Base ATK і +14.4% CRIT Rate (тричі по +25 ATK і +4.8% CRIT Rate).",
        ),
    ),
)

SECTION = section(
    key="RoxySkills",
    label="Навички",
    summary="Набір навичок",
    pages=(BASIC_ATTACK, DODGE, ASSIST, SPECIAL_ATTACK, CHAIN_ULTIMATE, CORE_SKILL),
)
