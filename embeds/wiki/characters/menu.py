import datetime
from typing import ClassVar

import discord

from utils.config import Config
from utils.misc import HEXtoColor

from .agents import (
    AlexandrinaEmbed,
    AliceEmbed,
    AriaEmbed,
    BanyueEmbed,
    EllenEmbed,
    RemielleEmbed,
    RoxyEmbed,
)
from .routes import (
    ALEXANDRINA_ROUTE,
    ALICE_ROUTE,
    ARIA_ROUTE,
    BANYUE_ROUTE,
    ELLEN_ROUTE,
    REMIELLE_ROUTE,
    ROXY_ROUTE,
)

# Agent key -> embed class; each agent's main page and sections are attached
# to the tree below.
AGENT_EMBEDS = {
    ALICE_ROUTE.key: AliceEmbed,
    ALEXANDRINA_ROUTE.key: AlexandrinaEmbed,
    ARIA_ROUTE.key: AriaEmbed,
    BANYUE_ROUTE.key: BanyueEmbed,
    ELLEN_ROUTE.key: EllenEmbed,
    REMIELLE_ROUTE.key: RemielleEmbed,
    ROXY_ROUTE.key: RoxyEmbed,
}

# Labels of the "back to this attribute's agents" button on agent pages.
ATTRIBUTE_SHORTCUT_LABELS = {
    "PhysicalCharacters": "До фізичних агентів",
    "FireCharacters": "До вогняних агентів",
    "IceCharacters": "До крижаних агентів",
    "ElectricCharacters": "До електричних агентів",
    "EtherCharacters": "До ефірних агентів",
    "WindCharacters": "До вітряних агентів",
    "LumifluxCharacters": "До люміфлюкс-агентів",
}


def _footer(embed: discord.Embed) -> discord.Embed:
    return embed.set_footer(
        text=f"Mops Storage © 2020-{datetime.datetime.now().year} Всі права захищено • {Config.PUBLIC.dev.website}",
        icon_url=Config.PUBLIC.bot.assets.avatar,
    )


def _attribute_page(title: str, description: str, field_name: str, agents) -> discord.Embed:
    """List page of one attribute; `agents` is a list of (name, summary)."""
    embed = _footer(
        discord.Embed(
            title=title,
            description=description,
            color=HEXtoColor(Config.PUBLIC.bot.color.default),
        )
    ).add_field(name=field_name, value="Оберіть агента в меню нижче.", inline=False)
    for name, summary in agents:
        embed.add_field(name=name, value=summary, inline=False)
    return embed


class CharactersMainEmbeds:
    # An exception to the generic navigation: Back and the agent shortcuts are
    # buttons under the select instead of select options (views/nav.py).
    NAV_CONTROLS_AS_BUTTONS = True

    Main_placeholder = "Оберіть атрибут агента..."
    Main = discord.Embed(
        title="Агенти Zenless Zone Zero: Хто вони такі?",
        description="Агенти — це досвідчені найманці, що спеціалізуються на винищенні Ефіріалів у Холлоу. У Zenless Zone Zero вони є головними дійовими персонажами, якими Ви керуєте в бою. Кожен Агент має унікальні бойові стилі, навички та історію, що допомагають йому ефективно боротися з ворогами та розкривати таємниці Нового Еріду.",
        color=HEXtoColor(Config.PUBLIC.bot.color.default)
    )
    Main.set_thumbnail(
        url="https://static.wikia.nocookie.net/zenless-zone-zero/images/0/0a/Icon_Agents.png/"
    )
    Main.set_image(
        url="https://res.cloudinary.com/z5ozewii/image/upload/v1794582840/8ac5568d973c9381ae29c2798dc34a97_jd5pyz.jpg"
    )
    _footer(Main)

    Main_children: ClassVar[list[dict[str, str]]] = [
        {"label": "Фізичні агенти", "value": "PhysicalCharacters",
            "emoji": "<:Icon_Physical:1422213096117764116>"},
        {"label": "Вогняні агенти", "value": "FireCharacters",
            "emoji": "<:Icon_Fire:1422213479208845332>"},
        {"label": "Крижані агенти", "value": "IceCharacters",
            "emoji": "<:Icon_Ice:1422213464071475302>"},
        {"label": "Електричні агенти", "value": "ElectricCharacters",
            "emoji": "<:Icon_Electric:1422213503967690817>"},
        {"label": "Ефірні агенти", "value": "EtherCharacters",
            "emoji": "<:Icon_Ether:1422213491674189937>"},
        {"label": "Вітряні агенти", "value": "WindCharacters"},
        {"label": "Люміфлюкс-агенти", "value": "LumifluxCharacters"},
    ]

    PhysicalCharacters = discord.Embed(
        title="Фізичні агенти",
        description="Фізичні агенти спеціалізуються на ближньому бою та використовують фізичні атаки для знищення ворогів. Вони відомі своєю витривалістю та здатністю завдавати значної шкоди в бою.",
        color=HEXtoColor(Config.PUBLIC.bot.color.default)
    ).set_thumbnail(
        url="https://res.cloudinary.com/z5ozewii/image/upload/v1794583182/Icon_Physical_ytljtg.png"
    ).set_image(
        url="https://res.cloudinary.com/z5ozewii/image/upload/c_limit,w_1536,q_auto,f_webp/v1794583115/Christmas_2023_Artwork_qboriq.png"
    ).add_field(
        name="Агенти фізичного атрибуту",
        value="Оберіть агента в меню нижче.",
        inline=False
    ).add_field(
        name="<:Agent_Alice_Thymefield_Icon:1422224006219698248> Аліса",
        value="Відкриває демонстраційні сторінки огляду, навичок і збірки.",
        inline=False
    )
    _footer(PhysicalCharacters)
    PhysicalCharacters_children: ClassVar[list[dict[str, str]]] = [
        {
            "label": "Аліса",
            "value": ALICE_ROUTE.key,
            "emoji": "<:Agent_Alice_Thymefield_Icon:1422224006219698248>"
        }
    ]
    PhysicalCharacters_placeholder = "Оберіть фізичного агента..."

    FireCharacters = _attribute_page(
        "Вогняні агенти",
        "Вогняні агенти завдають Fire DMG і накопичують Fire Anomaly Buildup, "
        "що викликає Burn: ворог певний час отримує безперервну Fire DMG, а "
        "Burn на ворогах, вразливих до вогню, може переривати їхні дії.",
        "Агенти вогняного атрибуту",
        [("Баньюе", ("Rupture DPS: Sheer DMG, Wrathful Fires і серії EX Special "
                    "Attack у Visage of Wrath."))],
    )
    FireCharacters_children: ClassVar[list[dict[str, str]]] = [{"label": "Баньюе", "value": BANYUE_ROUTE.key}]
    FireCharacters_placeholder = "Оберіть вогняного агента..."

    IceCharacters = _attribute_page(
        "Крижані агенти",
        "Крижані агенти завдають Ice DMG і накопичують Ice Attribute Anomaly. "
        "Вона викликає Freeze, що знерухомлює ворога й завершується ударом "
        "Shatter, та Frostbite, що підвищує CRIT DMG, який отримує ціль.",
        "Агенти крижаного атрибуту",
        [("Еллен Джо", ("Ice DPS з Victoria Housekeeping Co.: накопичує заряди "
                       "Flash Freeze і витрачає їх на потужні крижані удари ножицями."))],
    )
    IceCharacters_children: ClassVar[list[dict[str, str]]] = [{"label": "Еллен Джо", "value": ELLEN_ROUTE.key}]
    IceCharacters_placeholder = "Оберіть крижаного агента..."

    ElectricCharacters = _attribute_page(
        "Електричні агенти",
        "Електричні агенти завдають Electric DMG і накладають на ворогів Shock.",
        "Агенти електричного атрибуту",
        [("Александріна Себастьян (Rina)",
          "Support: PEN Ratio для загону, Shock і Electric DMG.")],
    )
    ElectricCharacters_children: ClassVar[list[dict[str, str]]] = [
        {"label": "Александріна Себастьян", "value": ALEXANDRINA_ROUTE.key}
    ]
    ElectricCharacters_placeholder = "Оберіть електричного агента..."

    EtherCharacters = _attribute_page(
        "Ефірні агенти",
        "Ефірні агенти завдають Ether DMG і накопичують Ether Anomaly, що "
        "викликає Corruption.",
        "Агенти ефірного атрибуту",
        [("Арія", ("Ether Anomaly DPS з Angels of Delusion: Fandom Power, "
                  "Abloom і Moment of Delusion."))],
    )
    EtherCharacters_children: ClassVar[list[dict[str, str]]] = [{"label": "Арія", "value": ARIA_ROUTE.key}]
    EtherCharacters_placeholder = "Оберіть ефірного агента..."

    WindCharacters = _attribute_page(
        "Вітряні агенти",
        "Агенти атрибута Wind накладають Windswept: він перериває дії ворога й "
        "підсилює Wind DMG по ньому. Перша шкода іншого атрибута під Windswept "
        "викликає Contamination — тоді посилюється й шкода цього атрибута.",
        "Агенти вітряного атрибуту",
        [("Роксі Іфріта Прайс", ("Wind Stun агент Flint Workshop: смерч, Eyes "
                                "of the Storm і бафф CRIT DMG загону."))],
    )
    WindCharacters_children: ClassVar[list[dict[str, str]]] = [{"label": "Роксі Іфріта Прайс", "value": ROXY_ROUTE.key}]
    WindCharacters_placeholder = "Оберіть вітряного агента..."

    LumifluxCharacters = _attribute_page(
        "Люміфлюкс-агенти",
        "Lumiflux не має власного типу шкоди: агент цього атрибута завдає "
        "шкоди атрибутом наступного агента в загоні. Його атаки не накопичують "
        "Anomaly Buildup, зате накладають Lumiflux Buildup, і Anomaly союзників "
        "на такому ворогові стає Refringed — сильнішою.",
        "Агенти атрибута Lumiflux",
        [("Ремієль Дан", ("Anomaly-агентка, що посилює Anomaly союзників через "
                         "Refringe і б'ється поза полем у Phase Flow."))],
    )
    LumifluxCharacters_children: ClassVar[list[dict[str, str]]] = [{"label": "Ремієль Дан", "value": REMIELLE_ROUTE.key}]
    LumifluxCharacters_placeholder = "Оберіть агента Lumiflux..."

    @classmethod
    def get_embed(cls, key: str) -> discord.Embed:
        return getattr(cls, key)

    @classmethod
    def get_children(cls, key: str) -> list[str]:
        return getattr(cls, f"{key}_children", [])

    @classmethod
    def get_pages(cls, key: str):
        return getattr(cls, f"{key}_pages", None)

    @classmethod
    def get_placeholder(cls, key: str, fallback: str) -> str:
        return getattr(cls, f"{key}_placeholder", fallback)

    @classmethod
    def get_shortcuts(cls, history: list[str]) -> list[dict]:
        """Extra buttons on an agent's pages: back to its attribute list and
        to the attribute menu (views/nav.py). Other levels get none."""
        if len(history) < 3 or history[2] not in AGENT_EMBEDS:
            return []
        category = history[1]
        emoji = next(
            (child.get("emoji") for child in cls.Main_children if child["value"] == category),
            None,
        )
        return [
            {
                "label": ATTRIBUTE_SHORTCUT_LABELS[category],
                "history": ["Main", category],
                "emoji": emoji,
            },
            {"label": "До стихій", "history": ["Main"]},
        ]


def _attach(key: str, value) -> None:
    if hasattr(CharactersMainEmbeds, key):
        raise ValueError(f"Duplicate character tree key {key!r}")
    setattr(CharactersMainEmbeds, key, value)


# Attach every agent's main page and sections to the shared character
# navigation contract (views/nav.py).
for _agent_key, _agent_embed in AGENT_EMBEDS.items():
    _attach(_agent_key, _agent_embed.get_embed("Main"))
    _attach(f"{_agent_key}_children", _agent_embed.get_children("Main"))
    _attach(f"{_agent_key}_pages", _agent_embed.get_pages("Main"))
    _attach(
        f"{_agent_key}_placeholder",
        _agent_embed.get_placeholder("Main", "Оберіть розділ персонажа..."),
    )
    for _agent_section in _agent_embed.get_children("Main"):
        _section_key = _agent_section["value"]
        _attach(_section_key, _agent_embed.get_embed(_section_key))
        _attach(f"{_section_key}_pages", _agent_embed.get_pages(_section_key))
del _agent_key, _agent_embed, _agent_section, _section_key
