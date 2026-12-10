"""Shared look of Ellen Joe's pages: color, icons, images, author and footer."""

from collections.abc import Sequence
from typing import Any

import discord

from embeds.general import LinkedEmbed, add_default_footer, add_fields
from utils.misc import HEXtoColor

# Ice attribute color (config.json -> bot.color.attribute_colors.ice).
COLOR = "66C7FF"

_FANDOM = "https://static.wikia.nocookie.net/zenless-zone-zero/images"

# Icons stay unscaled (small files).
ICON_URL = f"{_FANDOM}/e/ed/Agent_Ellen_Joe_Icon.png/revision/latest?cb=20251215071723"
AUTHOR_ICON_URL = f"{_FANDOM}/3/32/Message_Ellen_Joe_Icon.png/revision/latest?cb=20240909120310"
WIKI_URL = "https://zenless-zone-zero.fandom.com/wiki/Ellen_Joe"

# Official art from Fandom, scaled down so Discord loads it quickly.
IMAGE_AGENT_RECORD = (
    f"{_FANDOM}/5/59/Agent_Ellen_Joe_Agent_Record_3.png"
    "/revision/latest/scale-to-width-down/800?cb=20231117091622"
)
IMAGE_MECHANICS_INTRO = (
    f"{_FANDOM}/8/80/Agent_Mechanics_Intro_Ellen_Joe_1.png"
    "/revision/latest/scale-to-width-down/800?cb=20240921024645"
)
IMAGE_POTENTIAL_VISION = (
    f"{_FANDOM}/a/a2/Potential_Vision_Ellen_Joe.png"
    "/revision/latest/scale-to-width-down/1280?cb=20260105162634"
)
IMAGE_MINDSCAPE = (
    f"{_FANDOM}/c/c5/Mindscape_Ellen_Joe_Full.png"
    "/revision/latest/scale-to-width-down/1280?cb=20240711034944"
)
IMAGE_PORTRAIT = (
    f"{_FANDOM}/e/e3/Agent_Ellen_Joe_Portrait.png"
    "/revision/latest/scale-to-width-down/800?cb=20241007222138"
)


def decorate(embed: discord.Embed) -> discord.Embed:
    """Apply the shared Ellen author, thumbnail, and project footer."""
    embed.set_author(
        name="Еллен Джо",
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
