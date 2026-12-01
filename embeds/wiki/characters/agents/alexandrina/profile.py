"""Rina: profile section (lore and other non-combat information).

Sources: Rina's Fandom pages (Agent Infobox, Lore: Agent Intel, Impressions,
Trivia; Change History for the English voice actor change; outfit page
"Head Maid's Perfection"; Media). The video links are the official Zenless
Zone Zero YouTube channel (checked via oEmbed); the HoYoLAB link is the
official introduction cited on her Lore page. Big story spoilers are left out.
"""

from embeds.wiki.characters.sections import section

from .common import field, page

BIOGRAPHY = page(
    "Біографія",
    "Rina — головна покоївка Victoria Housekeeping Co. і найдосвідченіша "
    "працівниця компанії. Її родина має значний вплив у цій сфері: усі її "
    "члени служили покоївками чи дворецькими в найвпливовіших людей. Частину "
    "навичок дворецького в Rina перейняв Von Lycaon.\n\n"
    "Rina завжди бездоганна з голови до ніг, шляхетна й лагідно усміхнена; для "
    "неї дуже важливо, яке враження вона справляє. Навіть із найскладнішими "
    "клієнтами вона тримається професійно, хоча Drusilla іноді прямо каже те, "
    "що Rina насправді думає.\n\n"
    "Її постійно супроводжують два Bangboo: давня помічниця Drusilla, яка "
    "добре розуміє справжні думки Rina, і новенька Anastella, з якої Drusilla "
    "любить кепкувати. Улюблене хобі Rina — кулінарія, але її страви здатні "
    "витримати лише одиниці.",
    image=(
        "https://static.wikia.nocookie.net/zenless-zone-zero/images/1/1b/"
        "Agent_Alexandrina_Sebastiane_Introduction.png/revision/latest/scale-to-width-down/800?cb=20231110043719"
    ),
)

PERSONAL_DATA = page(
    "Особисті дані",
    fields=(
        field("Повне ім'я", "Alexandrina Sebastiane", inline=True),
        field("Прізвисько", "Rina", inline=True),
        field("Стать", "Жіноча", inline=True),
        field("Вид", "Людина", inline=True),
        field("Зріст", "173 см", inline=True),
        field("День народження", "23 вересня", inline=True),
        field("Фракція", "Victoria Housekeeping Co.", inline=True),
        field("Професія", "Головна покоївка", inline=True),
        field("Помічники", "Bangboo Drusilla та Anastella", inline=True),
    ),
    image=(
        "https://static.wikia.nocookie.net/zenless-zone-zero/images/4/40/"
        "Agent_Alexandrina_Sebastiane_Portrait.png/revision/latest?cb=20240707002357"
    ),
)

VOICE_AND_OUTFITS = page(
    "Озвучення та костюми",
    fields=(
        field("Китайська", "Zhang Ruoyu (张若瑜)", inline=True),
        field("Англійська", "Morgan Lauré", inline=True),
        field("Японська", "Satomi Arai (新井里美)", inline=True),
        field("Корейська", "Lee Eun-jo (이은조)", inline=True),
        field(
            "Зміна озвучення",
            "У версії 1.7 англійську акторку змінили: раніше Rina озвучувала "
            "Crystal Lee ([Voice Actor Reveal](https://www.youtube.com/watch?v=ejDxtes4GF4)).",
        ),
        field("Костюми", "**Head Maid's Perfection** — стандартний."),
    ),
)

MEDIA = page(
    "Медіа",
    "Офіційні відео й матеріали про Rina — кнопки під повідомленням.",
    fields=(
        field(
            "Відео Zenless Zone Zero",
            "**Character Demo** «Rules for Wanderers Lost» — демонстрація бою.\n"
            "**«Ah... Oh, d—don't look at me...»** — відео до календарних шпалер "
            "(Rina та Corin).\n"
            "**Victoria Housekeeping Co.'s Mystery Gift** — ролик з Lycaon і Rina.",
        ),
        field(
            "Офіційні сторінки",
            "**Official Page** — сторінка агента на сайті гри.\n"
            "**HoYoLAB** — офіційне представлення Rina.",
        ),
    ),
    links=(
        ("Character Demo", "https://www.youtube.com/watch?v=vUEUNAzts-0"),
        ("Calendar Wallpaper", "https://www.youtube.com/watch?v=t_DVoDWvhIk"),
        ("Mystery Gift", "https://www.youtube.com/watch?v=FBVWhewzLdI"),
        ("Official Page", "https://zenless.hoyoverse.com/en-us/character?id=113612"),
        ("HoYoLAB", "https://www.hoyolab.com/article/22882127"),
    ),
)

SECTION = section(
    key="AlexandrinaProfile",
    label="Профіль",
    summary="Історія та дані",
    pages=(BIOGRAPHY, PERSONAL_DATA, VOICE_AND_OUTFITS, MEDIA),
)
