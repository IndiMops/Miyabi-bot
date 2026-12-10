"""Banyue: combat mechanics section (how his kit works together).

Sources: Fandom skill pages of Banyue (Core Passive, Additional Ability, Basic
Attacks, EX Special Attacks, Cancel, Dodge: Battle Cry), the Adrenaline and
Sheer Force pages; multipliers at skill Lv.12. Kit summary cross-checked with
the Prydwen review.
"""

from embeds.wiki.characters.sections import section

from .common import IMAGE_MECHANICS_1, IMAGE_MECHANICS_2, field, page

PLAY_STYLE = page(
    "Стиль гри",
    "Banyue — Rupture DPS, який б'є з поля. Його кит тримається на трьох "
    "елементах:",
    fields=(
        field(
            "Adrenaline та EX Special Attack",
            "Замість Energy Rupture-агенти витрачають Adrenaline. Banyue не має "
            "звичайного Special Attack: його EX Special Attack обираються "
            "гілками Basic Attack або комбінаціями кнопок.",
        ),
        field(
            "Wrathful Fires",
            "Унікальний ресурс (до 150). Від 120 Banyue може увійти в Visage of "
            "Wrath.",
        ),
        field(
            "Visage of Wrath",
            "Посилений стан: 4 Mountain's Might роблять EX Special Attack "
            "безкоштовними, а завершують цикл Crushing Peaks і Toppling Mountain.",
        ),
        field(
            "Спрощений бойовий цикл:",
            "1. Накопичити Wrathful Fires: EX Special Attack, парирування "
            "Immovable Mountain, Perfect Dodge, Defensive Assist.\n"
            "2. На 120+ затиснути Basic Attack — Immolate, вхід у Visage of Wrath.\n"
            "3. Витратити 4 Mountain's Might на різні EX Special Attack (або "
            "затиснути Special Attack для автоматичної серії).\n"
            "4. Після двох різних EX затиснути Basic Attack — Crushing Peaks, "
            "далі автоматично Toppling Mountain.\n"
            "5. Повторити, найкраще — під час Stun ворога.",
        ),
        field(
            "Примітка",
            "*Chain Attack і Ultimate теж переводять Banyue у Visage of Wrath, "
            "якщо в нього понад 120 Wrathful Fires.*",
        ),
    ),
    image=IMAGE_MECHANICS_1,
)

WRATH = page(
    "Wrathful Fires і Visage of Wrath",
    "Wrathful Fires — ресурс Banyue, а Visage of Wrath — стан, у якому він "
    "його розряджає.",
    fields=(
        field(
            "Як накопичуються Wrathful Fires",
            "- 0.5 за кожну витрачену одиницю Adrenaline;\n"
            "- +4 за Defensive Assist;\n"
            "- +4 за парирування Dodge: Immovable Mountain (+6 за Perfect Block), "
            "не частіше ніж раз на 1 с;\n"
            "- +4 за Perfect Dodge, не частіше ніж раз на 1 с.\n"
            "Максимум — 150. У Visage of Wrath ресурс не накопичується.",
        ),
        field(
            "Вхід у Visage of Wrath",
            "Від 120 Wrathful Fires: Basic Attack: Immolate (затиснути Basic "
            "Attack), Chain Attack або Ultimate. Поза боєм Basic Attack: Inflame "
            "перетворює HP (до 50% Max HP) на Wrathful Fires — один раз після "
            "виходу на поле.",
        ),
        field(
            "Mountain's Might",
            "На вході — 4 заряди. Поки вони є, EX Special Attack не коштує "
            "Adrenaline: витрачає 1 заряд і відновлює 10 Adrenaline. Затиснутий "
            "Special Attack запускає чотири різні EX і Toppling Mountain у "
            "фіксованому порядку.",
        ),
        field(
            "Фінал",
            "Після двох різних EX Special Attack — Crushing Peaks (Lv.12: 756.7%), "
            "що автоматично переходить у Toppling Mountain (1739.9%, витрачає "
            "120 Wrathful Fires). Після Toppling Mountain стан завершується, "
            "залишок Mountain's Might згорає.",
        ),
        field(
            "Бонуси Core Passive",
            "Кожен EX Special Attack або Assist Follow-Up на 30 с дає +300 Sheer "
            "Force, +36% Fire DMG і +36% CRIT DMG (Core Skill F). Additional "
            "Ability додає стаки Vidyaraja (+5% Fire DMG, до 3).",
        ),
    ),
    image=IMAGE_MECHANICS_2,
)

INPUTS = page(
    "EX Special Attack і Cancel",
    "Кожен EX Special Attack має гілку з Basic Attack і швидку комбінацію "
    "кнопок. **BA** — Basic Attack, **SP** — Special Attack.",
    fields=(
        field(
            "Гілки з Basic Attack",
            "- Towering Peaks (BA), 1–2 удар + SP → **Lion's Roar**;\n"
            "- Towering Peaks, 3–4 удар + SP → **Earth Shaker**;\n"
            "- Majestic Summit (SP), 1–2 удар + BA → **Mountain Tremor**;\n"
            "- Majestic Summit, 3–4 удар + BA → **One's Path**.\n"
            "Після Assist Follow-Up, Dodge Counter або Quick Assist: затиснути SP "
            "— Earth Shaker, затиснути BA — One's Path.",
        ),
        field(
            "Швидкі комбінації",
            "BA BA SP — Lion's Roar\nSP SP BA — Mountain Tremor\n"
            "SP BA SP — One's Path\nBA SP BA — Earth Shaker\n"
            "Працюють під час EX Special Attack, Immolate, Chain Attack, "
            "Ultimate, Assist Follow-Up, Dodge Counter і Quick Assist.",
        ),
        field(
            "Wrath-версії",
            "Під час One's Path: BA BA SP → **Lion's Roar - Wrath**.\n"
            "Під час Earth Shaker: SP SP BA → **Mountain Tremor - Wrath**.\n"
            "Коштують 40 Adrenaline замість 20 і б'ють приблизно вдвічі сильніше.",
        ),
        field(
            "Cancel і Perfect Cancel",
            "Нова комбінація перериває поточний EX Special Attack. Переривання "
            "у вікні Perfect Interrupt — це Perfect Cancel; пізніше переривання "
            "не скасовує ефект перерваної атаки. У Visage of Wrath з Mountain's "
            "Might Perfect Cancel виконати легше.",
        ),
        field(
            "Dodge: Battle Cry",
            "Пів оберту стіка + Dodge: відскок назад із провокацією ворогів, "
            "невразливість. Після будь-якого EX Special Attack із Battle Cry можна "
            "одразу ввести комбінацію наступного EX.",
        ),
    ),
)

SECTION = section(
    key="BanyueCombatMechanics",
    label="Бойові механіки",
    summary="Особливості бою",
    pages=(PLAY_STYLE, WRATH, INPUTS),
)
