"""Shared look of Aria's pages: color, icons, images, author and footer."""

from collections.abc import Sequence
from typing import Any

import discord

from embeds.general import LinkedEmbed, add_default_footer, add_fields
from utils.misc import HEXtoColor

# Ether attribute color from config.json (bot.color.attribute_colors.ether).
COLOR = "B56CFF"

_FANDOM = "https://static.wikia.nocookie.net/zenless-zone-zero/images"

ICON_URL = f"{_FANDOM}/2/2d/Agent_Aria_Icon.png/revision/latest?cb=20260626020232"
AUTHOR_ICON_URL = f"{_FANDOM}/a/af/Message_Aria_Icon.png/revision/latest?cb=20260305043606"
WIKI_URL = "https://zenless-zone-zero.fandom.com/wiki/Aria"

# Static official art from the Fandom wiki, scaled for Discord.
IMAGE_CONCEPT = (
    f"{_FANDOM}/d/db/Angels_of_Delusion_Aria_Concept_Artwork.png"
    "/revision/latest/scale-to-width-down/1280?cb=20251212122858"
)
IMAGE_PORTRAIT = (
    f"{_FANDOM}/0/0b/Agent_Aria_Portrait.png"
    "/revision/latest/scale-to-width-down/800?cb=20260102062809"
)
IMAGE_MECHANICS = (
    f"{_FANDOM}/1/1e/Agent_Mechanics_Intro_Aria_1.png"
    "/revision/latest/scale-to-width-down/800?cb=20260228041735"
)
IMAGE_MINDSCAPE = (
    f"{_FANDOM}/8/82/Mindscape_Aria_Full.png"
    "/revision/latest/scale-to-width-down/1280?cb=20260305135514"
)
IMAGE_ROBOT_PORTRAIT = (
    f"{_FANDOM}/e/e5/Agent_Aria_%28Robot%29_Portrait.png"
    "/revision/latest/scale-to-width-down/800?cb=20260206220126"
)


def decorate(embed: discord.Embed) -> discord.Embed:
    """Apply the shared Aria author, thumbnail, and project footer."""
    embed.set_author(
        name="Арія",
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
