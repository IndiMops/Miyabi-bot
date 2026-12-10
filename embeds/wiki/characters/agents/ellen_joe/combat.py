"""Ellen Joe: combat mechanics section (how her kit works together).

Sources: Fandom skill pages of Ellen (Flash Freeze, Dash: Roaming Hunt, Dash
Attack: Arctic Ambush, Dodge: Vortex, Quick Assist: Shark Sentinel, EX
Special Attacks, Core Passive, Additional Ability), the Potential Vision
section of `Ellen Joe` and its (AP) skill pages, and the `Potential Vision`
page; multipliers at skill Lv.12.
"""

from embeds.wiki.characters.sections import section

from .common import IMAGE_MECHANICS_INTRO, IMAGE_POTENTIAL_VISION, field, page

PLAY_STYLE = page(
    "Стиль гри",
    "Ellen — Ice DPS, уся шкода якої тримається на зарядах Flash Freeze.",
    fields=(
        field(
            "Flash Freeze Charge",
            "Ресурс Ellen (до 6 зарядів). Поки є хоча б один, Basic Attack і "
            "Dash Attack витрачають заряди на посилені крижані удари.",
        ),
        field(
            "Roaming і Arctic Ambush",
            "Затиснутий Dodge вмикає ривок Roaming; затиснутий з нього Basic "
            "Attack — заряджений удар ножицями, головне джерело зарядів.",
        ),
        field(
            "Quick Charge",
            "Скорочує час заряджання Arctic Ambush; дають Perfect Dodge і "
            "Quick Assist.",
        ),
        field(
            "Спрощений бойовий цикл:",
            "1. Затиснути Dodge (Roaming), потім затиснути Basic Attack — "
            "Charged Scissors дає 3 заряди.\n"
            "2. Витратити заряди на Basic Attack: Flash Freeze Trimming "
            "(3 удари, 1 заряд на удар).\n"
            "3. Коли є Energy — EX Special Attack: Tail Swipe → Sharknami "
            "(+1 заряд кожен), далі одразу 3-й удар Basic Attack.\n"
            "4. Після Perfect Dodge чи Quick Assist — знову Arctic Ambush з "
            "Quick Charge.\n"
            "5. Під час Stun — Chain Attack і Ultimate.",
        ),
        field(
            "Примітка",
            "*Якщо ворог Frozen, Charged Scissors завжди викликає Shatter — "
            "Ellen добре грає з іншими крижаними агентами.*",
        ),
    ),
    image=IMAGE_MECHANICS_INTRO,
)

FLASH_FREEZE = page(
    "Flash Freeze і Arctic Ambush",
    "Flash Freeze — стан, який діє, поки в Ellen є заряди; Arctic Ambush — "
    "основний спосіб їх отримати.",
    fields=(
        field("Запас", "Максимум **6** Flash Freeze Charge."),
        field(
            "Як накопичується",
            "- Swift Scissors (натиснути Basic Attack у Roaming): +1;\n"
            "- Charged Scissors (затиснути Basic Attack у Roaming): +3;\n"
            "- EX Special Attack: Tail Swipe і Sharknami: +1 за влучання;\n"
            "- з M1 — +3 і +6 відповідно за Swift і Charged Scissors;\n"
            "- з M4 — +6, коли загін заморожує (Freeze) або станить ворога.",
        ),
        field(
            "На що витрачається",
            "- Basic Attack: Flash Freeze Trimming — 1 заряд за кожен з 3 ударів;\n"
            "- Dash Attack: Cold Snap (Basic Attack під час ухилення) — 1 заряд;\n"
            "- Basic Attack: Glacial Blade Wave (Potential Vision) — 2 заряди.",
        ),
        field(
            "Charged Scissors",
            "Під час заряджання підвищений Anti-Interrupt і на 40% менше "
            "отримуваної шкоди, сам удар — з невразливістю. По Frozen ворогу "
            "завжди викликає Shatter.\n"
            "**Lv.12:** обертальний удар 125%, Charged Scissors 316.6%.",
        ),
        field(
            "Core Passive",
            "Charged Scissors і удари Flash Freeze Trimming за заряди мають "
            "+100% CRIT DMG на Core Skill F — тому заряди варто витрачати саме "
            "так.",
        ),
    ),
)

POTENTIAL_VISION = page(
    "Potential Vision",
    "Potential Vision — система, що відкриває агенту нові вміння. Кожен рівень "
    "(до 6) потребує 1 Potential Silhouette: Ellen; Potential Silhouette "
    "купують у Logistics Shop за 1 000 Daily Performance.",
    fields=(
        field(
            "Shark's Rage I",
            "- **Basic Attack: Glacial Blade Wave** — після 3-го удару Flash "
            "Freeze Trimming, Charged Scissors, Dodge Counter чи Quick Assist "
            "Basic Attack витрачає 2 заряди на двоударну атаку (Lv.12: 461.2% "
            "+ 294.2%), невразливість.\n"
            "- **Basic Attack: Icy Blade** — після 3-го удару Flash Freeze "
            "Trimming, Sharknami, Dodge Counter і Assist Follow-Up "
            "автоматично б'є по великій області (Lv.12: 362.7% по малих, "
            "441.3% по середніх, 519.9% по великих ворогах) і дає Quick Charge.\n"
            "- **Arctic Ambush:** шкода під час заряджання скасовується, а "
            "заряд одразу завершується.\n"
            "- **Core Passive:** бонус CRIT DMG діє ще й на Chain Attack, "
            "Ultimate, Icy Blade і Glacial Blade Wave.\n"
            "- **Additional Ability:** умова розширена — підходить і Stun-агент.",
        ),
        field(
            "Shark's Rage II–VI: Permafrost Zone",
            "Кожен стак Additional Ability: Rising Storm додатково дає CRIT "
            "DMG, а на 10 стаках атаки ігнорують частину Ice RES цілі.\n"
            "II: 1.6% / 3.3% · III: 2.4% / 5% · IV: 3.2% / 6.7%\n"
            "V: 4% / 8.3% · VI: 4.8% / 10%",
        ),
    ),
    image=IMAGE_POTENTIAL_VISION,
)

SECTION = section(
    key="EllenCombatMechanics",
    label="Бойові механіки",
    summary="Особливості бою",
    pages=(PLAY_STYLE, FLASH_FREEZE, POTENTIAL_VISION),
)
