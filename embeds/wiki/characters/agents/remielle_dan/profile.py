"""Remielle: profile section (lore and other non-combat information).

Sources: Remielle Dan's Fandom pages (infobox, Lore: Profile and Agent
Details, outfit pages, Media). Video links are on the official Zenless Zone
Zero YouTube channel (checked via oEmbed). Story spoilers of Season 3 and
Agent Intel 1 are left out.
"""

from embeds.wiki.characters.sections import section

from .common import IMAGE_ID, IMAGE_MINDSCAPE, IMAGE_MOONLIGHT_WHISPERS, field, page

BIOGRAPHY = page(
    "Біографія",
    "Remielle Dan — одна з першого покоління Void Hunter. Ще дитиною вона "
    "вражала здатністю швидко опановувати будь-яку науку чи навичку, дуже рано "
    "потрапила до Guard of Staves, одразу стала Lieutenant Colonel і отримала "
    "зброю Void Hunter — «Thaumiel».\n\n"
    "Разом із Colonel Beliora Vike та лідером Falkenhayn Mercenary Troupe вона "
    "відтіснила Dark Wall і після цієї битви здобула титул Void Hunter. Під час "
    "секретної операції, відомої як Day of Silence, її вважали загиблою, — "
    "проте Remielle жива й тепер діє в таємній організації Covenant of Dayat.\n\n"
    "З людьми вона завжди мила й усміхнена, любить жартома дражнити "
    "співрозмовників і легко скорочує дистанцію, але водночас тримає всіх на "
    "відстані. За цією легкістю ховається глибока самотність: Remielle опинилася "
    "поза своїм часом і багато чого в сучасному світі не знає.",
    image=IMAGE_MINDSCAPE,
)

PERSONAL_DATA = page(
    "Особисті дані",
    fields=(
        field("Повне ім'я", "Remielle Dan", inline=True),
        field("Інші імена", "Ramiel (вигадане), Remie", inline=True),
        field("Стать", "Жіноча", inline=True),
        field("Вид", "Thiren (крилата)", inline=True),
        field("Зріст", "167 см", inline=True),
        field("День народження", "14 березня", inline=True),
        field("Фракція", "Covenant of Dayat", inline=True),
        field("Належність", "Void Hunters; раніше Guard of Staves", inline=True),
        field("Звання", "Lieutenant Colonel", inline=True),
        field("Титул", "Void Hunter: Temporal Lumiflux", inline=True),
        field("Зброя", "Thaumiel", inline=True),
    ),
    image=IMAGE_ID,
)

VOICE_AND_OUTFITS = page(
    "Озвучення та костюми",
    fields=(
        field("Китайська", "Cucu (醋醋)", inline=True),
        field("Англійська", "Amber Lee Connors", inline=True),
        field("Японська", "Saori Ōnishi (大西沙織)", inline=True),
        field("Корейська", "Chae-rim (채림)", inline=True),
        field(
            "Костюми",
            "**Feathered Murmurs** — стандартний.\n"
            "**Moonlight Whispers** — платний S-костюм з Today's Outfit, разом з "
            "варіантом (Veil) ([відео](https://www.youtube.com/watch?v=K_np6nC98Ls)).\n"
            "**Seashade Pas Seul** — платний S-костюм з Today's Outfit "
            "([відео](https://www.youtube.com/watch?v=K6waHWwB4Zg)).",
        ),
    ),
    image=IMAGE_MOONLIGHT_WHISPERS,
)

MEDIA = page(
    "Медіа",
    "Офіційні відео про Remielle — кнопки під повідомленням.",
    fields=(
        field(
            "Відео Zenless Zone Zero",
            "**Agent Record** — коротке представлення агента.\n"
            "**Animated Short Film** «Day of Silence» — анімаційний ролик.\n"
            "**Character Demo** «Just Like Old Times» — демонстрація бою.\n"
            "**EP** «Two to Tango» — музичний ролик.\n"
            "**For Display Only** — короткий ролик з Remielle.",
        ),
        field(
            "Ще",
            "[Behind the Design of Remielle | ZTALK]"
            "(https://www.youtube.com/watch?v=ZDF7WGT6VZs) — про створення персонажа.",
        ),
    ),
    links=(
        ("Agent Record", "https://www.youtube.com/watch?v=bMFia8pUrBo"),
        ("Animated Short", "https://www.youtube.com/watch?v=IYD25XaDBj8"),
        ("Character Demo", "https://www.youtube.com/watch?v=ZOHQFFSFtHc"),
        ("EP", "https://www.youtube.com/watch?v=U-is5u-WYVg"),
        ("For Display Only", "https://www.youtube.com/watch?v=lFofWrLO7Zk"),
    ),
)

SECTION = section(
    key="RemielleProfile",
    label="Профіль",
    summary="Історія та дані",
    pages=(BIOGRAPHY, PERSONAL_DATA, VOICE_AND_OUTFITS, MEDIA),
)
