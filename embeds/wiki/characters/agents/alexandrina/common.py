"""Shared look of Rina's pages: color, icons, author and footer.

The icons are temporary Fandom links (official in-game assets); move them to
Cloudinary later, like Alice's.
"""

from collections.abc import Sequence
from typing import Any

import discord

from embeds.general import LinkedEmbed, add_default_footer, add_fields
from utils.config import Config
from utils.misc import HEXtoColor

# Electric attribute color (config.json -> bot.color.attribute_colors).
COLOR = Config.PUBLIC.bot.color.attribute_colors.electric
ICON_URL = (
    "https://static.wikia.nocookie.net/zenless-zone-zero/images/a/a8/"
    "Agent_Alexandrina_Sebastiane_Icon.png/revision/latest?cb=20251124022537"
)
AUTHOR_ICON_URL = (
    "https://static.wikia.nocookie.net/zenless-zone-zero/images/c/c6/"
    "Message_Alexandrina_Sebastiane_Icon.png/revision/latest?cb=20240909120114"
)
WIKI_URL = "https://zenless-zone-zero.fandom.com/wiki/Alexandrina_Sebastiane"



def decorate(embed: discord.Embed) -> discord.Embed:
    """Apply the shared Rina author, thumbnail, and project footer."""
    embed.set_author(
        name="Александріна Себастьян",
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
