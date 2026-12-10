"""Shared look of Roxy's pages: color, icons, author and footer.

The icons are temporary Fandom links (official in-game assets); move them to
Cloudinary later, like Alice's.
"""

from collections.abc import Sequence
from typing import Any

import discord

from embeds.general import LinkedEmbed, add_default_footer, add_fields
from utils.config import Config
from utils.misc import HEXtoColor

COLOR = Config.PUBLIC.bot.color.attribute_colors.wind
ICON_URL = (
    "https://static.wikia.nocookie.net/zenless-zone-zero/images/d/db/"
    "Agent_Roxy_Ifrita_Pryce_Icon.png/revision/latest?cb=20260911000009"
)
AUTHOR_ICON_URL = (
    "https://static.wikia.nocookie.net/zenless-zone-zero/images/3/3f/"
    "Message_Roxy_Ifrita_Pryce_Icon.png/revision/latest?cb=20260930225749"
)
WIKI_URL = "https://zenless-zone-zero.fandom.com/wiki/Roxy_Ifrita_Pryce"


def decorate(embed: discord.Embed) -> discord.Embed:
    """Apply the shared Roxy author, thumbnail, and project footer."""
    embed.set_author(
        name="Роксі Іфріта Прайс",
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
