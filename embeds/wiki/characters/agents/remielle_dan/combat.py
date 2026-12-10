"""Remielle: combat mechanics section (how her kit works together).

Sources: Fandom pages Lumiflux, Core Passive, Additional Ability, Special
Attack: Ode to Dawn - Radiant Turn, Assist: Flower & Feather Dance and the
Basic Attack pages; values at skill Lv.12 and Core Skill F.
"""

from embeds.wiki.characters.sections import section

from .common import IMAGE_MECHANICS_1, IMAGE_MECHANICS_2, IMAGE_MECHANICS_3, field, page

PLAY_STYLE = page(
    "Стиль гри",
    "Remielle — Anomaly-агент, який здебільшого б'ється поза полем і робить "
    "Attribute Anomaly союзників сильнішими. Її кіт тримається на чотирьох "
    "елементах:",
    fields=(
        field(
            "Lumiflux і Refringe",
            "Її атаки накладають Lumiflux Buildup; Anomaly, що спрацьовує на такому "
            "ворогові, стає Refringed і завдає більше шкоди.",
        ),
        field(
            "Floating Radiance",
            "Ресурс (максимум 120). На повній шкалі Remielle може перейти в Phase Flow.",
        ),
        field(
            "Phase Flow",
            "Стан, у якому Remielle сама атакує поза полем, поки витрачається "
            "Floating Radiance.",
        ),
        field(
            "Voidflare і Luminize",
            "Refringe дає Voidflare (до 3); її сильні атаки перетворюють їх на "
            "шкоду Attribute Anomaly — Luminize.",
        ),
        field(
            "Спрощений бойовий цикл:",
            "1. Basic Attack накопичити 120 Floating Radiance; EX Special Attack "
            "накладає Lumiflux Buildup.\n"
            "2. Після Special Attack затиснути Special Attack (Stance Shift) і змінити "
            "агента — Remielle входить у Phase Flow (+18% DMG загону на 60 с).\n"
            "3. Союзники викликають Anomaly на ворогах з Lumiflux Buildup — Refringe "
            "дає Voidflare.\n"
            "4. Після 3 Refringe (або коли Floating Radiance скінчиться і є Voidflare) "
            "повернути Remielle: вона виходить з Assist: Flower & Feather Dance "
            "(Luminize).\n"
            "5. Затиснути Basic Attack: Fleeting Grace — ще Luminize і знову повна "
            "Floating Radiance.\n"
            "6. Повторити цикл.",
        ),
    ),
    image=IMAGE_MECHANICS_1,
)

LUMIFLUX = page(
    "Lumiflux і Refringe",
    "Lumiflux — новий атрибут без власного типу шкоди та без власної Anomaly.",
    fields=(
        field(
            "Attribute Flux",
            "На початку бою атрибут Remielle підлаштовується під базовий атрибут "
            "наступного агента в загоні, і її Lumiflux DMG рахується як шкода цього "
            "атрибуту. Приклад: загін Remielle + Piper — вона завдає Physical DMG.",
        ),
        field(
            "Lumiflux Buildup",
            "Lumiflux DMG не накопичує Anomaly Buildup. Натомість окремі навички "
            "напряму накладають Lumiflux Buildup:\n"
            "- 4-й удар Basic Attack: Leap — 1;\n"
            "- EX Special Attack: Ode to Dawn — 2;\n"
            "- Chain Attack: Interwoven Dance Steps — 2;\n"
            "- частина атак у стані Phase Flow.",
        ),
        field(
            "Refringe",
            "Якщо ворог має Lumiflux Buildup і от-от отримає Anomaly, ця Anomaly стає "
            "Refringed: її Anomaly Effect Strength зростає залежно від Refringe "
            "Coefficient того, хто наклав Lumiflux Buildup, тож уся шкода Anomaly "
            "збільшується.",
        ),
        field(
            "Refringe Coefficient",
            "0.02% від Anomaly Proficiency Remielle; +10%, якщо в загоні 3 Anomaly "
            "агенти (з M2 — ще +20%).",
        ),
        field(
            "Prismatic (Additional Ability)",
            "Разом з Lumiflux Buildup Remielle накладає Prismatic: атаки загону по "
            "такому ворогу мають +15% Anomaly Buildup Rate (ще 8 с після зняття).",
        ),
    ),
    image=IMAGE_MECHANICS_2,
)

PHASE_FLOW = page(
    "Floating Radiance і Phase Flow",
    "Floating Radiance — ресурс Remielle (максимум **120**), який живить її "
    "бій поза полем.",
    fields=(
        field(
            "Як накопичується",
            "- Basic Attack: Leap — 5 / 5 / 15 / 35 за удари 1–4;\n"
            "- Basic Attack: Solo Dance — 30;\n"
            "- Rainbow's End і Fleeting Grace — 120 після завершення.",
        ),
        field(
            "Вхід у Phase Flow",
            "На 120 Floating Radiance затисніть Special Attack після Special або EX "
            "Special Attack (Stance Shift) і змініть агента. Якщо Special/EX влучає "
            "по Stunned ворогу, достатньо змінити агента під час атаки. Без зміни "
            "агента Remielle просто б'є вниз і приземляється.",
        ),
        field(
            "Що відбувається",
            "- загін отримує +18% DMG на 60 с (Lv.12);\n"
            "- Remielle сама атакує поза полем і накладає Lumiflux Buildup;\n"
            "- Floating Radiance поступово витрачається;\n"
            "- збережені Voidflare зникають на вході;\n"
            "- повернути Remielle можна лише через Chain Attack.",
        ),
        field(
            "Вихід",
            "Після 3 Refringe за один Phase Flow або якщо Floating Radiance скінчилась "
            "і є хоча б 1 Voidflare, звичайна зміна знову доступна: Remielle "
            "заходить з Assist: Flower & Feather Dance. Phase Flow також завершується "
            "без Floating Radiance або поза боєм.",
        ),
    ),
    image=IMAGE_MECHANICS_3,
)

VOIDFLARE = page(
    "Voidflare і Luminize",
    "Voidflare — заряди, які Remielle отримує від Refringe, а Luminize — шкода, "
    "якою вона їх реалізує.",
    fields=(
        field(
            "Voidflare",
            "Коли Remielle викликає Refringe через союзника, вона отримує Voidflare, "
            "сила якого залежить від посиленої Anomaly Effect Strength цієї Anomaly. "
            "Зберігаються 3 останні.",
        ),
        field(
            "Luminize",
            "Після влучання Assist: Flower & Feather Dance, Ultimate, Rainbow's End "
            "або Fleeting Grace Remielle завдає Attribute Anomaly DMG за силою всіх "
            "збережених Voidflare. Множник навички зростає ще на 0.2% за кожну "
            "одиницю Anomaly Proficiency (Core Skill F).",
        ),
        field(
            "Множники Luminize (Lv.12)",
            "Rainbow's End — 160%\nFleeting Grace — 320%\n"
            "Flower & Feather Dance — 320%\nUltimate — 336%",
            inline=True,
        ),
        field(
            "Коли Voidflare зникають",
            "Після Rainbow's End або Fleeting Grace і на вході в Phase Flow. Assist "
            "і Ultimate їх не витрачають.",
            inline=True,
        ),
        field(
            "Luminous Reflection",
            "Assist: Flower & Feather Dance і Chain Attack дають Luminous Reflection: "
            "наступна Rainbow's End стає сильнішою Fleeting Grace.",
        ),
    ),
)

SECTION = section(
    key="RemielleCombatMechanics",
    label="Бойові механіки",
    summary="Особливості бою",
    pages=(PLAY_STYLE, LUMIFLUX, PHASE_FLOW, VOIDFLARE),
)
