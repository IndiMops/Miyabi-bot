"""Rina: combat mechanics section (how her kit works together).

Sources: Fandom skill pages of Rina (Core Passive, Additional Ability, Basic
Attacks, EX Special Attack, Ultimate, Awakened Potential skills), the
Mindscape and Potential Vision sections of her page, and the Fandom
"Potential Vision" page. The PEN Ratio examples are arithmetic on the Core
Passive formula, not separate source data.
"""

from embeds.wiki.characters.sections import section

from .common import field, page

PLAY_STYLE = page(
    "Стиль гри",
    "Rina — Support, який підсилює весь загін через своїх Bangboo, Drusilla та "
    "Anastella. Сама вона майже не б'є: усі атаки виконують вони за її командою.",
    fields=(
        field(
            "Головний ресурс",
            "Окремої шкали немає. Ключова умова — Drusilla та Anastella мають бути "
            "**відправлені в атаку**: лише тоді діє бафф PEN Ratio з Core Passive.",
        ),
        field(
            "Джерела користі",
            "- PEN Ratio для всього загону (Core Passive);\n"
            "- +3 с до Shock і +10% Electric DMG загону (Additional Ability);\n"
            "- Energy для союзників після Ultimate;\n"
            "- з Potential Vision — ATK і DEF для загону.",
        ),
        field(
            "Простий бойовий цикл",
            "1. Basic Attack: Whack the Dimwit — відправити Drusilla та Anastella "
            "в атаку, бафф PEN Ratio вмикається.\n"
            "2. EX Special Attack: Dimwit Disappearing Trick (60 Energy).\n"
            "3. Ultimate: The Queen's Attendants, коли Decibel Rating максимальний: "
            "союзники отримують Energy.\n"
            "4. Перемкнутися на основного DPS, поки Bangboo ще не повернулися.\n"
            "5. Повернутися до Rina й знову відправити їх в атаку.",
        ),
        field(
            "Примітка",
            "*Basic Attack: Shoo the Fool повертає обох Bangboo до Rina, а коли "
            "повернулися обидві, бафф Core Passive зникає.*",
        ),
    ),
    image=(
        "https://static.wikia.nocookie.net/zenless-zone-zero/images/8/81/"
        "Mindscape_Alexandrina_Sebastiane_Full.png/revision/latest/scale-to-width-down/1280?cb=20240711035152"
    ),
)

BANGBOO_BUFF = page(
    "Drusilla, Anastella та PEN Ratio",
    "Головна механіка Rina: поки її Bangboo в бою, загін пробиває захист ворогів "
    "краще.",
    fields=(
        field(
            "Як увімкнути",
            "Накажіть Drusilla або Anastella атакувати (Basic Attack, Dash Attack, "
            "Special Attack, EX Special Attack тощо). Атаки Bangboo не збивають "
            "лічильник комбо Basic Attack, навіть якщо Rina тим часом робить "
            "щось інше.",
        ),
        field(
            "Бафф Core Passive",
            "Увесь загін (разом із Rina) отримує PEN Ratio: **25% від PEN Ratio "
            "Rina + 12%** (на Core Skill F), максимум **30%**. Ефект зникає, коли "
            "обидві Bangboo повертаються до Rina.",
        ),
        field(
            "Приклади (розрахунок)",
            "- PEN Ratio Rina 14.4% (лише Core Skill F): +15.6% загону;\n"
            "- максимум 30% досягається при 72% PEN Ratio у Rina.",
        ),
        field(
            "Shock і Electric DMG",
            "**Умова:** у загоні є ще один Electric агент або агент Victoria "
            "Housekeeping Co. (Additional Ability).\n"
            "- Shock від будь-кого із загону триває на 3 с довше;\n"
            "- поки на полі є ворог під Shock, Electric DMG усього загону +10%.",
        ),
        field(
            "Практичний вплив",
            "Збирайте Rina PEN Ratio й тримайте Bangboo в атаці якомога довше: "
            "від цього залежить і її власна шкода, і бафф для DPS.",
        ),
    ),
)

POTENTIAL_VISION = page(
    "Potential Vision",
    "Rina має Potential Vision «Big Cleanup» (I–VI). Кожен рівень потребує "
    "Potential Silhouette: Rina ×1.",
    fields=(
        field(
            "Big Cleanup I",
            "Відкриває Basic Attack: Morning Cleanup і Midnight Cleanup. Після EX "
            "Special Attack, Chain Attack або Ultimate Rina на 13 с входить у стан "
            "**Spotless**: кожні 2.5 с Bangboo атакує ворога й дає 1 стак "
            "**Fright** (до 6). На 6 стаках наступна атака стає Midnight Cleanup "
            "і витрачає всі стаки. Обидві атаки оновлюють таймер повернення "
            "Bangboo.",
        ),
        field(
            "Big Cleanup II–VI",
            "Відкриває та посилює Awakened Potential: Perfect Service: +1.6% PEN "
            "Ratio; поки діє бафф Core Passive, загін отримує ATK і DEF за кожен "
            "1% PEN Ratio Rina (максимум 576 ATK і 468 DEF).\n"
            "II: 3 ATK / 2.5 DEF · III: 4.2 / 3.5 · IV: 5.5 / 4.5 · "
            "V: 6.7 / 5.5 · VI: 8 / 6.5",
        ),
        field(
            "Де взяти Potential Silhouette",
            "Logistics Shop за Daily Performance: 1 000 за штуку, 6 000 за всі "
            "шість рівнів.",
        ),
        field(
            "Практичний вплив",
            "Spotless тримає Bangboo в бою без зайвих команд, а отже й бафф PEN "
            "Ratio; Perfect Service робить PEN Ratio Rina ще й джерелом ATK для "
            "всього загону.",
        ),
    ),
    image=(
        "https://static.wikia.nocookie.net/zenless-zone-zero/images/a/a3/"
        "Potential_Vision_Alexandrina_Sebastiane.png/revision/latest/scale-to-width-down/1280?cb=20260904073210"
    ),
)

SECTION = section(
    key="AlexandrinaCombatMechanics",
    label="Бойові механіки",
    summary="Особливості бою",
    pages=(PLAY_STYLE, BANGBOO_BUFF, POTENTIAL_VISION),
)
