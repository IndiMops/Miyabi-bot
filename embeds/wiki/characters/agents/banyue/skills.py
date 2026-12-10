"""Banyue: skills section, one page per standard ZZZ skill category.

Sources: Fandom skill pages of Banyue (Category:Banyue Skills); multipliers at
skill Lv.12 from Skill Calc (Daze where a skill deals no DMG), all base and
growth values cross-checked with Prydwen. Banyue's DMG multipliers scale off
Sheer Force, not ATK.
"""

from embeds.wiki.characters.sections import section

from .common import field, page

BASIC_ATTACK = page(
    "Basic Attack",
    "Дві звичайні серії ударів і заряджений вхід у Visage of Wrath.",
    fields=(
        field(
            "Basic Attack: Towering Peaks",
            "До 4 ударів уперед на кнопку Basic Attack, Fire DMG. Під час серії "
            "підвищено Interrupt Level; 1–4 удари відкривають гілки EX Special "
            "Attack.\n"
            "**Lv.12:** 79.2% / 100.4% / 203.6% / 232.9%.",
        ),
        field(
            "Basic Attack: Majestic Summit",
            "Друга серія — до 4 ударів на кнопку Special Attack, Fire DMG, "
            "підвищений Anti-Interrupt Level. Теж відкриває гілки EX.\n"
            "**Lv.12:** 105.6% / 140.8% / 271.9% / 184.8%.",
        ),
        field(
            "Basic Attack: Immolate",
            "Поза Visage of Wrath і від 120 Wrathful Fires — затиснути Basic "
            "Attack: Fire DMG навколо Banyue і вхід у Visage of Wrath.\n"
            "**Lv.12:** 221.7%.",
        ),
        field(
            "Basic Attack: Inflame",
            "Поза боєм, при HP понад 50% і менш ніж 120 Wrathful Fires — "
            "затиснути Basic Attack: Banyue витрачає HP (не нижче 50% Max HP) на "
            "Wrathful Fires; на 120 одразу входить у Visage of Wrath. Один шанс "
            "після виходу на поле (в Investigation Zone — раз на 180 с).",
        ),
    ),
)

WRATH_ATTACKS = page(
    "Basic Attack: Visage of Wrath",
    "Завершальні атаки циклу Visage of Wrath.",
    fields=(
        field(
            "Basic Attack: Crushing Peaks",
            "У Visage of Wrath після двох різних EX Special Attack (через гілки "
            "або комбінації) — затиснути Basic Attack: Banyue кидає намистини, "
            "що сковують ворогів, і завдає великої Fire DMG, потім автоматично "
            "виконує Toppling Mountain. Невразливість.\n"
            "**Lv.12:** 756.7%.",
        ),
        field(
            "Basic Attack: Toppling Mountain",
            "У Visage of Wrath — затиснути Basic Attack: витрачає 120 Wrathful "
            "Fires і жбурляє у ворога величезну гору, велика Fire DMG. Після "
            "атаки Banyue виходить із Visage of Wrath. Невразливість.\n"
            "**Lv.12:** 1739.9%.",
        ),
    ),
)

DODGE = page(
    "Dodge",
    "Звичайне ухилення, парирування на полі та відскок для комбінацій.",
    fields=(
        field("Dodge: Overcome Peaks", "Швидкий ривок-ухилення з невразливістю."),
        field(
            "Dodge: Immovable Mountain",
            "Dodge під час атаки без руху стіка: захисна стійка. Удар ворога "
            "парирується і накопичує Daze; удар у момент активації — Perfect "
            "Block. Невразливість під час успішного парирування.\n"
            "**Lv.12 Daze:** 143.7%.",
        ),
        field(
            "Dodge: Battle Cry",
            "Пів оберту стіка + Dodge: відскок назад із провокацією ворогів, "
            "невразливість. Після EX Special Attack дозволяє ввести комбінацію "
            "наступного EX.",
        ),
        field(
            "Dash Attack: Scattering Sands",
            "Basic Attack під час ухилення (або затиснути під час Battle Cry): "
            "кидок намистин уперед, Fire DMG; далі — 2-й удар Towering Peaks або "
            "Majestic Summit.\n"
            "**Lv.12:** 80.4%.",
        ),
        field(
            "Dodge Counter: Stoneburst",
            "Після Perfect Dodge (Basic Attack після Overcome Peaks або затиснути "
            "після Battle Cry): удар уперед, Fire DMG, невразливість; далі — 3-й "
            "удар однієї із серій.\n"
            "**Lv.12:** 390.7%.",
        ),
    ),
)

ASSIST = page(
    "Assist",
    "Banyue має Defensive Assist, а його парирування Immovable Mountain теж "
    "відкриває Assist Follow-Up.",
    fields=(
        field(
            "Quick Assist: Batholith",
            "Assist, коли активного персонажа підкинуто: серія атак по ворогах "
            "попереду, Fire DMG, невразливість.\n"
            "**Lv.12:** 147.1%.",
        ),
        field(
            "Defensive Assist: Iron Bastion",
            "Assist перед ударом ворога по активному персонажу: парирує атаку й "
            "завдає великого Daze, невразливість. Дає +4 Wrathful Fires.\n"
            "**Lv.12 Daze:** Light — 407.7%, Heavy — 514.4%, Chain — 250.4%.",
        ),
        field(
            "Assist Follow-Up: Lofty Ascent",
            "Basic Attack після Defensive Assist: ривок уперед з атакою, Fire DMG, "
            "невразливість.\n"
            "**Lv.12:** 483.6%.",
        ),
        field(
            "Assist Follow-Up: Pierce Heavens",
            "Basic Attack після успішного парирування Immovable Mountain: ривок "
            "уперед з атакою, Fire DMG, невразливість.\n"
            "**Lv.12:** 443.8%.",
        ),
    ),
)

SPECIAL_ATTACK = page(
    "Special Attack",
    "Звичайного Special Attack немає: усі шість атак — EX Special Attack за "
    "Adrenaline, з невразливістю. Як їх викликати — у «Бойових механіках».",
    fields=(
        field(
            "EX Special Attack: Lion's Roar",
            "Звукова хвиля вперед, Fire DMG.\n**Adrenaline:** 20. **Lv.12:** 307.7%.",
            inline=True,
        ),
        field(
            "EX Special Attack: Mountain Tremor",
            "Кидок гори, Fire DMG.\n**Adrenaline:** 20. **Lv.12:** 342.9%.",
            inline=True,
        ),
        field(
            "EX Special Attack: One's Path",
            "Кидок намистин, Fire DMG.\n**Adrenaline:** 20. **Lv.12:** 325.2%.",
            inline=True,
        ),
        field(
            "EX Special Attack: Earth Shaker",
            "Серія ударів об землю, Fire DMG.\n**Adrenaline:** 20. **Lv.12:** 510%.",
            inline=True,
        ),
        field(
            "EX Special Attack: Lion's Roar - Wrath",
            "Потужна звукова хвиля; лише під час One's Path.\n"
            "**Adrenaline:** 40. **Lv.12:** 600.4%.",
            inline=True,
        ),
        field(
            "EX Special Attack: Mountain Tremor - Wrath",
            "Ще більша гора; лише під час Earth Shaker.\n"
            "**Adrenaline:** 40. **Lv.12:** 650.6%.",
            inline=True,
        ),
        field(
            "Cancel",
            "Нова комбінація перериває поточний EX; у вікні Perfect Interrupt це "
            "Perfect Cancel. У Visage of Wrath з Mountain's Might EX не коштують "
            "Adrenaline (1 Mountain's Might, +10 Adrenaline).",
        ),
    ),
)

CHAIN_ULTIMATE = page(
    "Chain Attack / Ultimate",
    "Найсильніші атаки Banyue; обидві можуть одразу перевести його у Visage of "
    "Wrath.",
    fields=(
        field(
            "Chain Attack: Blazing Wrath",
            "Велика атака по області попереду, велика Fire DMG, невразливість.\n"
            "**Особливість:** понад 120 Wrathful Fires — після атаки вхід у "
            "Visage of Wrath.\n"
            "**Lv.12:** 1121.9%.",
        ),
        field(
            "Ultimate: The World Trembles",
            "За максимального Decibel Rating: велика атака по області попереду, "
            "велика Fire DMG, невразливість.\n"
            "**Особливість:** понад 120 Wrathful Fires — після атаки вхід у "
            "Visage of Wrath.\n"
            "**Lv.12:** 3197.8%.",
        ),
    ),
)

CORE_SKILL = page(
    "Core Skill",
    fields=(
        field(
            "Core Passive: One With the Mountains",
            "- кожна одиниця Max HP дає 0.1 Sheer Force; уся Fire DMG Banyue — "
            "Sheer DMG, що ігнорує DEF і рахується від Sheer Force;\n"
            "- на виході на поле +60 Adrenaline (в Investigation Zone — раз на 180 с);\n"
            "- Wrathful Fires (до 150), Visage of Wrath і 4 Mountain's Might — "
            "докладно в «Бойових механіках»;\n"
            "- EX Special Attack або Assist Follow-Up на 30 с дає Sheer Force, Fire "
            "DMG і CRIT DMG: від +150 / 18% / 18% до +300 / 36% / 36% на Core "
            "Skill F.",
        ),
        field(
            "Additional Ability: Mountain's Zenith",
            "**Умова:** у загоні є Support або Stun агент.\n"
            "У Visage of Wrath кожен EX Special Attack за Mountain's Might (через "
            "гілку Basic Attack або комбінацію) дає стак Vidyaraja: +5% Fire DMG, "
            "до 3 стаків, 8 с (повторне отримання оновлює тривалість).",
        ),
        field(
            "Бонуси Core Skill F",
            "+14.4% CRIT Rate і +75 Base ATK (тричі по +4.8% CRIT Rate і +25 ATK).",
        ),
    ),
)

SECTION = section(
    key="BanyueSkills",
    label="Навички",
    summary="Набір навичок",
    pages=(
        BASIC_ATTACK,
        WRATH_ATTACKS,
        DODGE,
        ASSIST,
        SPECIAL_ATTACK,
        CHAIN_ULTIMATE,
        CORE_SKILL,
    ),
)
