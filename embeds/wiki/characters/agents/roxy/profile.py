"""Roxy: profile section (lore and other non-combat information).

Sources: Roxy's Fandom pages (Agent Infobox, Lore: Profile, Agent Intel,
Impressions, Trivia; outfit page "Midnight Craft"; Media; the "Flint
Workshop" faction page). The video links are the official Zenless Zone Zero
YouTube channel (checked via oEmbed); the HoYoLAB link is the official Agent
Record post cited on her Lore page. Big story spoilers are left out.
"""

from embeds.wiki.characters.sections import section

from .common import field, page

BIOGRAPHY = page(
    "Біографія",
    "Roxy Ifrita Pryce — керуюча Flint Workshop на острові Vyrium і друга "
    "людина в майстерні після Claret Flint, голови родини Flint. Вона походить "
    "з бічної гілки родини: старші ще змалку відправили її до Claret, щоб "
    "здобути прихильність майбутньої голови. Та Roxy давно перестала бути "
    "чиїмсь інструментом — Claret єдина ніколи не бачила в ній «інструмент».\n\n"
    "Roxy — асистентка, домоправителька й та, хто розгрібає наслідки сміливих "
    "задумів Claret. Вона працює так довго, що її блідість і червоні очі "
    "породили міську легенду про нічну постать на вулицях Vyrium. Сама себе "
    "вважає просто працьовитою людиною поруч зі справжніми геніями, хоча як "
    "майстриня Porcelloy має власну славу.\n\n"
    "Колись Roxy пережила важку аварію, і тепер її серце — протез із "
    "Porcelloy. Вона завжди спокійна й ефективна: за її словами, «міледі "
    "створює достатньо проблем», щоб навчитися не панікувати.",
    image=(
        "https://static.wikia.nocookie.net/zenless-zone-zero/images/e/e8/"
        "Agent_Roxy_Ifrita_Pryce_Portrait.png/revision/latest/scale-to-width-down/800?cb=20260910144945"
    ),
)

PERSONAL_DATA = page(
    "Особисті дані",
    fields=(
        field("Повне ім'я", "Roxy Ifrita Pryce", inline=True),
        field("Стать", "Жіноча", inline=True),
        field("Зріст", "144 см", inline=True),
        field("День народження", "29 грудня", inline=True),
        field("Фракція", "Flint Workshop (Roscaelifer)", inline=True),
        field("Посада", "Керуюча Flint Workshop, асистентка Claret Flint", inline=True),
        field("Родина", "Бічна гілка родини Flint", inline=True),
        field("Спеціалізація", "Ковальство, Porcelloy", inline=True),
    ),
)

VOICE_AND_OUTFITS = page(
    "Озвучення та костюми",
    fields=(
        field("Китайська", "Liu Yilei (刘一蕾)", inline=True),
        field("Англійська", "Bryn Apprill", inline=True),
        field("Японська", "Chinatsu Akasaki (赤﨑千夏)", inline=True),
        field("Корейська", "Lee Bo-yong (이보용)", inline=True),
        field("Костюми", "**Midnight Craft** — стандартний."),
    ),
)

MEDIA = page(
    "Медіа",
    "Офіційні відео й матеріали про Roxy — кнопки під повідомленням.",
    fields=(
        field(
            "Відео Zenless Zone Zero",
            "**Agent Record** — коротке представлення агента.\n"
            "**Character Teaser** «Clockwork Knight» — сюжетний ролик.\n"
            "**Character Demo** «A Mysterious Coffin Bearer» — демонстрація бою.\n"
            "**For Display Only** — короткий ролик з Roxy.",
        ),
        field("HoYoLAB", "Офіційний пост Agent Record з представленням Roxy."),
    ),
    links=(
        ("Agent Record", "https://www.youtube.com/watch?v=md_60gES_EE"),
        ("Character Teaser", "https://www.youtube.com/watch?v=s-y-Vc1dVkU"),
        ("Character Demo", "https://www.youtube.com/watch?v=w088eYNQW4w"),
        ("For Display Only", "https://www.youtube.com/watch?v=cLZKnu-zjhc"),
        ("HoYoLAB", "https://www.hoyolab.com/article/46175449"),
    ),
)

SECTION = section(
    key="RoxyProfile",
    label="Профіль",
    summary="Історія та дані",
    pages=(BIOGRAPHY, PERSONAL_DATA, VOICE_AND_OUTFITS, MEDIA),
)
