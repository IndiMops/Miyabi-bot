"""Roxy: combat mechanics section (how her kit works together).

Sources: Fandom skill pages of Roxy (Core Passive, Additional Ability, EX
Special Attacks, Special Attack: Forgive Me for Not Seeing You Off, Eye of the
Storm, Ultimate), multipliers at skill Lv.12, and the Fandom "Wind" attribute
page / "Attribute Anomaly: Wind" and "Vortex" tutorials. The rotation is a
summary of the skill texts, not a separate source.
"""

from embeds.wiki.characters.sections import section

from .common import field, page

PLAY_STYLE = page(
    "Стиль гри",
    "Roxy — Wind Stun агент: вона оглушує ворогів смерчем і вітровими бурями, а "
    "потім підсилює загін, поки ворог під Stun.",
    fields=(
        field(
            "Головний ресурс",
            "**Energy** → **Wind Energy** (до 3): кожні 25 витраченої Energy дають "
            "1 Wind Energy. Wind Energy перетворюється на **Eyes of the Storm** — "
            "вітрові «міни», детонація яких створює бурі.",
        ),
        field(
            "Джерела Daze і шкоди",
            "- смерч у стані Whirlwind (EX Special Attack);\n"
            "- Miniature та Giant Windstorm після детонації Eyes of the Storm;\n"
            "- Assist Follow-Up, Chain Attack і Ultimate.",
        ),
        field(
            "Простий бойовий цикл",
            "1. Накопичити Energy; на початку бою Additional Ability дає +40 Energy.\n"
            "2. EX Special Attack: Don't Catch a Chill — затиснути EX, увійти в "
            "Whirlwind і вести смерч по ворогах.\n"
            "3. Після Whirlwind автоматично спрацьовує Kindly Rest in Peace: уся "
            "Wind Energy стає Eyes of the Storm.\n"
            "4. Коли Eyes of the Storm і Wind Energy разом ≥ 3, Roxy сама кидає "
            "молот (Forgive Me for Not Seeing You Off) і детонує їх: 3 одночасно — "
            "Giant Windstorm.\n"
            "5. Ultimate за повного Decibel Rating дає ще 1 Wind Energy.\n"
            "6. Після Stun — Chain Attack і перемикання на основного DPS.",
        ),
        field(
            "Примітка",
            "*Energy Regen для Roxy — головний стат: він живить цикл і через Core "
            "Passive додає ATK та Impact.*",
        ),
    ),
    image=(
        "https://static.wikia.nocookie.net/zenless-zone-zero/images/a/a3/"
        "Agent_Mechanics_Intro_Roxy_1.png/revision/latest/scale-to-width-down/800?cb=20260927041745"
    ),
)

WIND_ENERGY = page(
    "Wind Energy та Eye of the Storm",
    "Як Energy перетворюється на вітрові бурі.",
    fields=(
        field(
            "Wind Energy",
            "Максимум **3**. +1 за кожні 25 витраченої Energy (зокрема в стані "
            "Whirlwind, який витрачає 30 Energy за секунду) і +1 після Ultimate: "
            "Requiem for the Night-Burial.",
        ),
        field(
            "Eye of the Storm",
            "EX Special Attack: Kindly Rest in Peace витрачає всю Wind Energy: за "
            "кожну одиницю — додатковий вибух (52.5% на Lv.12) і 1 Eye of the Storm "
            "на місці Roxy.\n"
            "- одночасно до **9**; зайвий детонує найстаріший;\n"
            "- сам детонує через 30 с;\n"
            "- будь-яка детонація — вибух по області (104.9% на Lv.12).",
        ),
        field(
            "Детонація молотом",
            "Special Attack: Forgive Me for Not Seeing You Off спрацьовує сам, коли "
            "Eyes of the Storm на полі та Wind Energy разом ≥ 3. Молот детонує до 3 "
            "Eyes of the Storm одночасно:\n"
            "- менше 3 — Miniature Windstorm з кожного (104.9% DMG і 27.6% Daze за "
            "секунду, Lv.12);\n"
            "- рівно 3 — один Giant Windstorm (417.4% DMG і 106.9% Daze за секунду, "
            "Lv.12).",
        ),
        field(
            "Практичний вплив",
            "Найкраще збирати 3 Eyes of the Storm і детонувати їх разом: один Giant "
            "Windstorm сильніший за три Miniature (417.4% проти 3 × 104.9% DMG і "
            "106.9% проти 3 × 27.6% Daze за секунду).",
        ),
    ),
    image=(
        "https://static.wikia.nocookie.net/zenless-zone-zero/images/f/f0/"
        "Agent_Mechanics_Intro_Roxy_2.png/revision/latest/scale-to-width-down/800?cb=20260927041743"
    ),
)

WINDSWEPT = page(
    "Windswept, Contamination і баффи загону",
    "Wind Anomaly та підсилення, які Roxy дає загону.",
    fields=(
        field(
            "Windswept і Contamination",
            "Накопичення Wind Anomaly накладає **Windswept**: перериває дії ворога, "
            "завдає великої Wind DMG і підсилює пряму Wind DMG по ньому. Перша шкода "
            "іншого атрибута під Windswept викликає **Contamination** цього "
            "атрибута — тоді підсилюється і він. Додаткова Anomaly на ворогові з "
            "Windswept замість Disorder викликає **Vortex**.",
        ),
        field(
            "Cleanse і бафф CRIT DMG",
            "Влучання Forgive Me for Not Seeing You Off по ворогу з Windswept "
            "викликає **Cleanse** — Contamination повертається до початкового "
            "стану. Коли хтось у загоні викликає Contamination або Cleanse, увесь "
            "загін на 50 с отримує бафф для Wind DMG і DMG атрибута Contamination:\n"
            "- не-Armorer: +0.4% CRIT DMG за кожен 1% CRIT Rate Roxy (до +40% на "
            "Core Skill F);\n"
            "- Armorer: +0.2% Laceration DMG за 1% CRIT Rate (до +20%).",
        ),
        field(
            "Additional Ability: Porcelloy Heart",
            "**Умова:** у загоні є ще Attack, Rupture або Armorer агент.\n"
            "- Stun DMG Multiplier ворога +30%, Stun триває на 2 с довше;\n"
            "- під Windswept пряма Wind DMG і DMG атрибута Contamination +8%;\n"
            "- Windswept від загону триває на 20 с довше.",
        ),
        field(
            "Практичний вплив",
            "Roxy найкраще працює з DPS, що б'є не лише Wind: Contamination їхнього "
            "атрибута одразу вмикає бафф CRIT DMG. Для нього їй потрібен високий "
            "CRIT Rate.",
        ),
    ),
)

SECTION = section(
    key="RoxyCombatMechanics",
    label="Бойові механіки",
    summary="Особливості бою",
    pages=(PLAY_STYLE, WIND_ENERGY, WINDSWEPT),
)
