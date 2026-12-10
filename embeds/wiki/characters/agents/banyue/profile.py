"""Banyue: profile section (lore and other non-combat information).

Sources: Banyue's Fandom pages (Agent Infobox, Lore: Profile and Agent Intel,
outfit Blazestone Heart, Media); the video links are the official Zenless Zone
Zero YouTube channel (checked via oEmbed), the HoYoLAB link is the official
Agent Record post. Big story spoilers (History) are left out.
"""

from embeds.wiki.characters.sections import section

from .common import IMAGE_FOOTAGE, IMAGE_WALLPAPER, field, page

BIOGRAPHY = page(
    "Біографія",
    "Banyue — Intelligent Construct, який давно живе у Waifei й тримає школу "
    "бойових мистецтв у Failume Heights. Учні та сусіди звуть його «Banyue "
    "Shifu». Школа навіть не має назви: відкрити її колись порадила Yixuan, "
    "нинішня High Preceptor Yunkui Summit і його давня подруга.\n\n"
    "Він стриманий, шляхетний і має гостре почуття справедливості: нещадний до "
    "Ethereals, але ніколи не підніме руки на невинних. Учнів навчає суворо, "
    "проте поза школою м'який і чуйний. Його минуле — бойова машина TOPS під "
    "назвою «Purge Unit - Type Zero» — досі важить на ньому провиною.\n\n"
    "Banyue відстає від технологій і сучасних трендів: потай вчить інтернет-"
    "сленг, але плутається в ньому. Має дивну любов до всього круглого, боїться "
    "мишей і ніяковіє від компліментів. Тепер він — Judge Krampus Compliance "
    "Authority, хоча й далі очолює свою школу.",
    image=IMAGE_WALLPAPER,
)

PERSONAL_DATA = page(
    "Особисті дані",
    fields=(
        field("Ім'я", "Banyue", inline=True),
        field("Стать", "Чоловіча", inline=True),
        field("Вид", "Intelligent Construct", inline=True),
        field("Модель", "Purge Unit - Type Zero", inline=True),
        field("Зріст", "200 см", inline=True),
        field("День народження", "24 липня", inline=True),
        field("Фракція", "Krampus Compliance Authority (Judge)", inline=True),
        field("Пов'язаний з", "TOPS", inline=True),
        field("Заняття", "Майстер бойових мистецтв, голова власної школи", inline=True),
    ),
    image=IMAGE_FOOTAGE,
)

VOICE_AND_OUTFITS = page(
    "Озвучення та костюми",
    fields=(
        field("Китайська", "Liu Beichen (刘北辰)", inline=True),
        field("Англійська", "Christopher Sabat", inline=True),
        field("Японська", "Show Hayami (速水奨)", inline=True),
        field("Корейська", "Kim Sang-baek (김상백)", inline=True),
        field("Костюми", "**Blazestone Heart** — стандартний."),
    ),
)

MEDIA = page(
    "Медіа",
    "Офіційні відео й матеріали про Banyue — кнопки під повідомленням.",
    fields=(
        field(
            "Відео Zenless Zone Zero",
            "**Agent Record** — коротке представлення агента.\n"
            "**Character Demo** «Martial Arts Review» — демонстрація бою.\n"
            "**EP** «I Ask» — музичне відео агента.\n"
            "**For Display Only** — короткий ролик з Banyue.",
        ),
        field("HoYoLAB", "Офіційний пост Agent Record з представленням Banyue."),
    ),
    links=(
        ("Agent Record", "https://www.youtube.com/watch?v=OcWEmu8CsmE"),
        ("Character Demo", "https://www.youtube.com/watch?v=HUymJ5QYCAk"),
        ("EP «I Ask»", "https://www.youtube.com/watch?v=-GaV5ouXOOw"),
        ("For Display Only", "https://www.youtube.com/watch?v=GZVVrfcvx0w"),
        ("HoYoLAB", "https://www.hoyolab.com/article/41700148"),
    ),
)

SECTION = section(
    key="BanyueProfile",
    label="Профіль",
    summary="Історія та дані",
    pages=(BIOGRAPHY, PERSONAL_DATA, VOICE_AND_OUTFITS, MEDIA),
)
