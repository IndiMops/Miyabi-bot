"""Ellen Joe: skills section, one page per standard ZZZ skill category.

Sources: Fandom skill pages of Ellen (Category:Ellen Joe Skills); DMG
multipliers at skill Lv.12 (Daze for Defensive Assist, which deals no DMG).
Potential Vision (AP) skills are described in the combat mechanics section.
"""

from embeds.wiki.characters.sections import section

from .common import field, page

BASIC_ATTACK = page(
    "Basic Attack",
    "Звичайна серія та посилена серія за заряди Flash Freeze.",
    fields=(
        field(
            "Basic Attack: Saw Teeth Trimming",
            "До 3 ударів, Physical DMG. Повторні натискання або утримання на "
            "3-му ударі подовжують атаку.\n"
            "**Lv.12:** 98.3% / 222.2% / 595.4%.",
        ),
        field(
            "Basic Attack: Flash Freeze Trimming",
            "Поки активний Flash Freeze: до 3 ударів по ворогах попереду, Ice "
            "DMG, кожен удар витрачає 1 заряд. Утримання на 3-му ударі "
            "подовжує атаку.\n"
            "**Lv.12:** 199.7% / 368.8% / 993.4%.",
        ),
        field(
            "Flash Freeze",
            "Діє, поки в Ellen є Flash Freeze Charge (до 6): Basic Attack і "
            "Dash Attack витрачають заряди на велику Ice DMG.\n"
            "*Докладніше — у «Бойових механіках».*",
        ),
    ),
)

DODGE = page(
    "Dodge",
    "Ухилення, ривок Roaming і атаки з них.",
    fields=(
        field(
            "Dodge: Vortex",
            "Швидкий ривок-ухилення з невразливістю. Perfect Dodge дає Quick "
            "Charge (до 5 с або до одного Arctic Ambush).",
        ),
        field(
            "Dash: Roaming Hunt",
            "Затиснути або двічі натиснути Dodge: стан Roaming — швидкий рух, "
            "яким керує стік. Коротка невразливість на старті.",
        ),
        field(
            "Dash Attack: Arctic Ambush",
            "Basic Attack у Roaming. Натискання — обертальний удар і Swift "
            "Scissors (+1 заряд); утримання — Charged Scissors (+3 заряди, по "
            "Frozen ворогу завжди Shatter). Ice DMG, невразливість.\n"
            "**Lv.12:** обертальний 125%, Swift 255.2%, Charged 316.6%.",
        ),
        field(
            "Dash Attack: Monstrous Wave / Cold Snap",
            "Basic Attack під час ухилення: ривок з ударом. Без Flash Freeze — "
            "Monstrous Wave (Physical DMG), з ним — Cold Snap (Ice DMG, 1 заряд).\n"
            "**Lv.12:** 154% / 292%.",
        ),
        field(
            "Dodge Counter: Reef Rock",
            "Basic Attack після Perfect Dodge: прорив крізь ворогів з ріжучим "
            "ударом, Ice DMG, невразливість.\n"
            "**Lv.12:** 305.5%.",
        ),
    ),
)

ASSIST = page(
    "Assist",
    "Ellen має Defensive Assist: парирування замість ухилення.",
    fields=(
        field(
            "Quick Assist: Shark Sentinel",
            "Assist, коли активного персонажа підкинуто: прорив з ріжучим "
            "ударом, Ice DMG, невразливість. Зі стіком — одразу входить у "
            "Roaming. Дає Quick Charge (до 5 с або до одного Arctic Ambush).\n"
            "**Lv.12:** 243.2%.",
        ),
        field(
            "Defensive Assist: Wavefront Impact",
            "Assist перед ударом ворога по активному персонажу: парирує атаку й "
            "завдає великого Daze, невразливість.\n"
            "**Lv.12 Daze:** Light — 407.7%, Heavy — 514.4%, Chain — 250.4%.",
        ),
        field(
            "Assist Follow-Up: Shark Cruiser",
            "Basic Attack після Defensive Assist: ривок з ударами, Ice DMG, "
            "невразливість. Повторні натискання або утримання подовжують атаку.\n"
            "**Lv.12:** 876.8%.",
        ),
    ),
)

SPECIAL_ATTACK = page(
    "Special Attack",
    "Обидва EX Special Attack дають 1 Flash Freeze Charge за влучання, після "
    "них можна одразу зробити 3-й удар Basic Attack.",
    fields=(
        field(
            "Special Attack: Drift",
            "Швидкий удар хвостом попереду, Ice DMG, підвищений Anti-Interrupt.\n"
            "**Lv.12:** 101.1%.",
        ),
        field(
            "EX Special Attack: Tail Swipe",
            "Потужний удар хвостом, велика Ice DMG, невразливість.\n"
            "**Lv.12:** 754.5%.",
        ),
        field(
            "EX Special Attack: Sharknami",
            "Після Tail Swipe, якщо вистачає Energy: серія потужних ударів "
            "попереду, велика Ice DMG, невразливість.\n"
            "**Lv.12:** 1106.6%.",
        ),
    ),
)

CHAIN_ULTIMATE = page(
    "Chain Attack / Ultimate",
    "Найсильніші атаки Ellen.",
    fields=(
        field(
            "Chain Attack: Avalanche",
            "Удар згори з крижаною бурею, велика Ice DMG, невразливість.\n"
            "**Lv.12:** 1589.9%.",
        ),
        field(
            "Ultimate: Endless Winter",
            "За максимального Decibel Rating: удар згори, крижана буря й "
            "потужний удар ножицями, велика Ice DMG, невразливість.\n"
            "**Lv.12:** 3781.7%.",
        ),
    ),
)

CORE_SKILL = page(
    "Core Skill",
    fields=(
        field(
            "Core Passive: Sharp-Toothed",
            "Charged Scissors в Arctic Ambush і удари Flash Freeze Trimming за "
            "заряди отримують бонус CRIT DMG: від 50% до 100% на Core Skill F.",
        ),
        field(
            "Additional Ability: Rising Storm",
            "**Умова:** у загоні є ще один агент з тим самим атрибутом (Ice) "
            "або з тієї ж фракції (Victoria Housekeeping Co.).\n"
            "Кожна Ice DMG Ellen підвищує її наступну Ice DMG на 3% на 10 с, до "
            "10 стаків (до +30%); повторні спрацювання оновлюють тривалість.",
        ),
        field(
            "Бонуси Core Skill F",
            "+75 Base ATK і +14,4% CRIT Rate (тричі по +25 ATK і +4,8% CRIT Rate).",
        ),
    ),
)

SECTION = section(
    key="EllenSkills",
    label="Навички",
    summary="Набір навичок",
    pages=(BASIC_ATTACK, DODGE, ASSIST, SPECIAL_ATTACK, CHAIN_ULTIMATE, CORE_SKILL),
)
