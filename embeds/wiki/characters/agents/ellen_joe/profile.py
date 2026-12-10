"""Ellen Joe: profile section (lore and other non-combat information).

Sources: Ellen's Fandom pages (infobox, Lore, outfit pages `Ellen
Scissorhands` and `On Campus`, `Victoria Housekeeping Co.`); the video links
are the official Zenless Zone Zero YouTube channel (checked via oEmbed), the
HoYoLAB link is the official Agent Record post. Story spoilers are left out.
"""

from embeds.wiki.characters.sections import section

from .common import IMAGE_MINDSCAPE, IMAGE_PORTRAIT, field, page

BIOGRAPHY = page(
    "Біографія",
    "Ellen Joe — Thiren-акула і наймолодша за стажем покоївка Victoria "
    "Housekeeping Co., де працює разом з Von Lycaon, Alexandrina Sebastiane "
    "(Rina) та Corin Wickes. У компанії вона відповідає за безпеку та догляд "
    "за садом.\n\n"
    "Водночас Ellen навчається в школі New Eridu і вважається там доволі "
    "популярною. Вільний час проводить зі шкільними подругами Ruby, Monna та "
    "Lynn — у караоке, Godfinger та інших місцях.\n\n"
    "Вона лінива, вічно сонна й не любить усього, що потребує зусиль, а "
    "звільнитися через клопітну роботу погрожує постійно. Та колег з Victoria "
    "Housekeeping щиро цінує, і з їхньою підтримкою стає грізною в бою. Такий "
    "стиль бою забирає багато сил, тож у роті в неї майже завжди льодяник. "
    "Ellen — єдина, хто спокійно їсть «оригінальні» страви Rina.",
    image=IMAGE_MINDSCAPE,
)

PERSONAL_DATA = page(
    "Особисті дані",
    fields=(
        field("Повне ім'я", "Ellen Joe", inline=True),
        field("Стать", "Жіноча", inline=True),
        field("Вид", "Thiren (акула)", inline=True),
        field("Зріст", "161 см", inline=True),
        field("День народження", "4 січня", inline=True),
        field("Фракція", "Victoria Housekeeping Co.", inline=True),
        field("Професія", "Покоївка", inline=True),
        field("Навчання", "Школа в New Eridu", inline=True),
        field("Спеціалізація", "Безпека, догляд за садом", inline=True),
    ),
    image=IMAGE_PORTRAIT,
)

VOICE_AND_OUTFITS = page(
    "Озвучення та костюми",
    fields=(
        field("Китайська", "Xiao Qingyuan (萧清源)", inline=True),
        field("Англійська", "Giselle Fernandez", inline=True),
        field("Японська", "Shion Wakayama (若山詩音)", inline=True),
        field("Корейська", "Lee Ji-na (이지나)", inline=True),
        field(
            "Костюми",
            "**Ellen Scissorhands** — стандартний.\n"
            "**On Campus** — платний S-костюм з Today's Outfit (шкільна форма).",
        ),
    ),
)

MEDIA = page(
    "Медіа",
    "Офіційні відео й матеріали про Ellen — кнопки під повідомленням.",
    fields=(
        field(
            "Відео Zenless Zone Zero",
            "**Character Teaser** «Oh Ellen, Please!» — сюжетний ролик.\n"
            "**Character Demo** «Uniform, Shark Tail, Scissors» — демонстрація бою.\n"
            "**EP** «Shark's Gotta Bite» — офіційний EP агента.\n"
            "**For Display Only** — короткий ролик з Ellen.",
        ),
        field("HoYoLAB", "Офіційний пост Agent Record з представленням Ellen."),
    ),
    links=(
        ("Character Teaser", "https://www.youtube.com/watch?v=eURuH5-boxo"),
        ("Character Demo", "https://www.youtube.com/watch?v=iOW8XhUce38"),
        ("EP", "https://www.youtube.com/watch?v=cK1ABiGuiG0"),
        ("For Display Only", "https://www.youtube.com/watch?v=Z989fRiG-6Q"),
        ("HoYoLAB", "https://www.hoyolab.com/article/23041359"),
    ),
)

SECTION = section(
    key="EllenProfile",
    label="Профіль",
    summary="Історія та дані",
    pages=(BIOGRAPHY, PERSONAL_DATA, VOICE_AND_OUTFITS, MEDIA),
)
