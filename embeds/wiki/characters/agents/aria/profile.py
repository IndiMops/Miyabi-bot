"""Aria: profile section (lore and other non-combat information).

Sources: Aria's Fandom pages (Agent Infobox, Lore: Agent Intel, outfit pages,
Category:Videos); the video links are the official Zenless Zone Zero YouTube
channel (checked via oEmbed), the HoYoLAB link is the official Agent Record
post cited on Fandom. Big story spoilers are left out.
"""

from embeds.wiki.characters.sections import section

from .common import IMAGE_MINDSCAPE, IMAGE_ROBOT_PORTRAIT, field, page

BIOGRAPHY = page(
    "Біографія",
    "Aria — головна вокалістка й центр ідол-гурту Angels of Delusion. Яскрава "
    "й енергійна, вона заряджає теплом і силою всіх своїх фанатів — Delulus. "
    "Співу вона ніколи професійно не вчилася: спершу просто копіювала виступи "
    "своєї кумирки, співачки Cersea, яка вже пішла зі сцени, аж поки не "
    "зрозуміла, що має власний талант. А от танці їй даються важко, і фанати "
    "люблять її саме за те, що вона все одно викладається на повну.\n\n"
    "Насправді Aria — A-H0L0 Type Intelligent Tactical Construct, створений для "
    "бою. Із часом вона зненавиділа завдавати іншим болю. Колись покинуту в "
    "Hollow, її знову пробудив спів Cersea, і саме тоді в ній зародилося "
    "бажання співати. На справжню сцену Aria вийшла, коли Nangong Yu та Sunna "
    "запросили її до Angels of Delusion.\n\n"
    "Через минуле вона почувається невпевнено як конструкт: у справжній формі "
    "сором'язлива й говорить повільно, але щойно вмикає проєкцію айдола — знову "
    "стає маленьким сонцем для команди й публіки.",
    image=IMAGE_MINDSCAPE,
)

PERSONAL_DATA = page(
    "Особисті дані",
    fields=(
        field("Ім'я", "Aria", inline=True),
        field("Стать", "Жіноча", inline=True),
        field("Вид", "Intelligent Construct (A-H0L0 Type Intelligent Tactical Construct)", inline=True),
        field("Зріст", "150 см", inline=True),
        field("День народження", "7 червня", inline=True),
        field("Фракція", "Angels of Delusion", inline=True),
        field("Роль у гурті", "Головна вокалістка, центр", inline=True),
    ),
    image=IMAGE_ROBOT_PORTRAIT,
)

VOICE_AND_OUTFITS = page(
    "Озвучення та костюми",
    fields=(
        field("Китайська", "Jing Chen (静宸)", inline=True),
        field("Англійська", "Rebecca Wang", inline=True),
        field("Японська", "Kaori Maeda (前田佳織里)", inline=True),
        field("Корейська", "Cha Young-hee (차영희)", inline=True),
        field(
            "Костюми",
            "**Energetic Idol** — стандартний.\n"
            "**Discordant Note** — платний костюм з Today's Outfit "
            "([відео](https://www.youtube.com/watch?v=lH6FJeh1qHQ)).\n"
            "**Cuteness Loading** — нагорода події Angels Support Operation.",
        ),
    ),
)

MEDIA = page(
    "Медіа",
    "Офіційні відео й матеріали про Aria — кнопки під повідомленням.",
    fields=(
        field(
            "Відео Zenless Zone Zero",
            "**Agent Record** — коротке представлення агента.\n"
            "**Character Demo** «Prelude: Mechanical Desire» — демонстрація бою.\n"
            "**Aria EP** «Angel Loading...^_−☆» — музичний ролик.\n"
            "**For Display Only** — короткий ролик з Aria.",
        ),
        field("HoYoLAB", "Офіційний пост Agent Record з представленням Aria."),
    ),
    links=(
        ("Agent Record", "https://www.youtube.com/watch?v=beGhb8w1-kU"),
        ("Character Demo", "https://www.youtube.com/watch?v=eFaQVb4mneE"),
        ("Aria EP", "https://www.youtube.com/watch?v=HuW-WYjg-fA"),
        ("For Display Only", "https://www.youtube.com/watch?v=tmDwdYwm0HI"),
        ("HoYoLAB", "https://www.hoyolab.com/article/43039871"),
    ),
)

SECTION = section(
    key="AriaProfile",
    label="Профіль",
    summary="Історія та дані",
    pages=(BIOGRAPHY, PERSONAL_DATA, VOICE_AND_OUTFITS, MEDIA),
)
