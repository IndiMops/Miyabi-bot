"""Shared look of Banyue's pages: color, icons, author, images and footer."""

from collections.abc import Sequence
from typing import Any

import discord

from embeds.general import LinkedEmbed, add_default_footer, add_fields
from utils.misc import HEXtoColor

# Fire attribute color from config.json (bot.color.attribute_colors.fire).
COLOR = "FF5A45"

_FANDOM = "https://static.wikia.nocookie.net/zenless-zone-zero/images"

# Icons stay unscaled (they are small).
ICON_URL = f"{_FANDOM}/7/70/Agent_Banyue_Icon.png/revision/latest?cb=20251126110600"
AUTHOR_ICON_URL = (
    f"{_FANDOM}/e/e8/Agent_Banyue_Circle_Icon.png/revision/latest?cb=20251217205201"
)
WIKI_URL = "https://zenless-zone-zero.fandom.com/wiki/Banyue"

# Official art from Fandom, scaled so Discord loads it quickly
# (1280 px for landscape images, 800 px for portrait ones).
IMAGE_MINDSCAPE = (
    f"{_FANDOM}/e/ed/Mindscape_Banyue_Full.png/revision/latest/"
    "scale-to-width-down/1280?cb=20251217204848"
)
IMAGE_PORTRAIT = (
    f"{_FANDOM}/4/43/Agent_Banyue_Portrait.png/revision/latest/"
    "scale-to-width-down/800?cb=20251126110424"
)
IMAGE_MECHANICS_1 = (
    f"{_FANDOM}/e/ee/Agent_Mechanics_Intro_Banyue_1.png/revision/latest/"
    "scale-to-width-down/800?cb=20251212151825"
)
IMAGE_MECHANICS_2 = (
    f"{_FANDOM}/2/2b/Agent_Mechanics_Intro_Banyue_2.png/revision/latest/"
    "scale-to-width-down/800?cb=20251212151837"
)
IMAGE_WALLPAPER = (
    f"{_FANDOM}/0/03/Dynamic_Wallpaper_Banyue.png/revision/latest/"
    "scale-to-width-down/1280?cb=20260104233840"
)
IMAGE_FOOTAGE = (
    f"{_FANDOM}/9/95/Unarchived_Agent_Footage_-_Banyue_1.png/revision/latest/"
    "scale-to-width-down/800?cb=20251211051140"
)


def decorate(embed: discord.Embed) -> discord.Embed:
    """Apply the shared Banyue author, thumbnail, and project footer."""
    embed.set_author(
        name="Баньюе",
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
