"""Shared look of Remielle's pages: color, icons, author, images and footer."""

from collections.abc import Sequence
from typing import Any

import discord

from embeds.general import LinkedEmbed, add_default_footer, add_fields
from utils.config import Config
from utils.misc import HEXtoColor

COLOR = Config.PUBLIC.bot.color.attribute_colors.lumiflux

_FANDOM = "https://static.wikia.nocookie.net/zenless-zone-zero/images/"

# Icons stay unscaled (small files).
ICON_URL = _FANDOM + "c/ce/Agent_Remielle_Dan_Icon.png/revision/latest?cb=20260730003256"
AUTHOR_ICON_URL = _FANDOM + "3/32/Message_Remielle_Dan_Icon.png/revision/latest?cb=20260729184027"
WIKI_URL = "https://zenless-zone-zero.fandom.com/wiki/Remielle_Dan"

# Official art from Fandom, scaled down so Discord loads it quickly
# (landscape: 1280 px wide, portrait: 800 px wide).
IMAGE_PORTRAIT = (
    _FANDOM + "b/b1/Agent_Remielle_Dan_Portrait.png/revision/latest/"
    "scale-to-width-down/1280?cb=20260729034304"
)
IMAGE_CHARACTER_REVEAL = (
    _FANDOM + "b/bf/Season_3_-_Character_Reveal_Remielle.png/revision/latest/"
    "scale-to-width-down/1280?cb=20260527063718"
)
IMAGE_MECHANICS_1 = (
    _FANDOM + "4/46/Agent_Mechanics_Intro_Remielle_1.png/revision/latest/"
    "scale-to-width-down/800?cb=20260723051633"
)
IMAGE_MECHANICS_2 = (
    _FANDOM + "c/ce/Agent_Mechanics_Intro_Remielle_2.png/revision/latest/"
    "scale-to-width-down/800?cb=20260723051627"
)
IMAGE_MECHANICS_3 = (
    _FANDOM + "b/bb/Agent_Mechanics_Intro_Remielle_3.png/revision/latest/"
    "scale-to-width-down/800?cb=20260723051623"
)
IMAGE_MINDSCAPE = (
    _FANDOM + "1/1b/Mindscape_Remielle_Dan_Full.png/revision/latest/"
    "scale-to-width-down/1280?cb=20260731001807"
)
IMAGE_ID = (
    _FANDOM + "8/8e/ID_Remielle_Dan.png/revision/latest/"
    "scale-to-width-down/1280?cb=20260904082818"
)
IMAGE_MOONLIGHT_WHISPERS = (
    _FANDOM + "6/6f/Agent_Remielle_Dan_Moonlight_Whispers_Portrait.png/revision/latest/"
    "scale-to-width-down/1280?cb=20260729061408"
)


def decorate(embed: discord.Embed) -> discord.Embed:
    """Apply the shared Remielle author, thumbnail, and project footer."""
    embed.set_author(
        name="Ремієль Дан",
        icon_url=AUTHOR_ICON_URL,
        url=WIKI_URL,
    )
    embed.set_thumbnail(url=ICON_URL)
    return add_default_footer(embed)


def field(name: str, value: str, *, inline: bool = False) -> dict[str, Any]:
    """One embed field; full width unless `inline`."""
    return {"name": name, "value": value, "inline": inline}


def page(
    name: str,
    description: str | None = None,
    *,
    fields: Sequence[dict[str, Any]] = (),
    links: Sequence[tuple[str, str]] = (),
    image: str | None = None,
) -> discord.Embed:
    """A content page: `name` is the short page name (the section adds the full title)."""
    embed = LinkedEmbed(
        title=name,
        description=description,
        color=HEXtoColor(COLOR),
        links=links,
    )
    add_fields(embed, fields)
    if image:
        embed.set_image(url=image)
    return decorate(embed)
