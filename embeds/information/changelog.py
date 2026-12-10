"""The /changelog embed built from a GitHub release."""

import discord

from utils.config import Config
from utils.misc import hex_to_color
from utils.releases import Release, release_notes_to_discord

# Embed descriptions hold 4096 characters; leave room for the "…" marker.
DESCRIPTION_LIMIT = 4000


def build_changelog_embed(release: Release, *, note: str | None = None) -> discord.Embed:
    description = release_notes_to_discord(release.body, DESCRIPTION_LIMIT)
    if note:
        description = f"*{note}*\n\n{description}"
    embed = discord.Embed(
        title=f"Що нового: {release.name}",
        url=release.url,
        description=description or "Опис цього релізу порожній.",
        color=hex_to_color(Config.PUBLIC.bot.color.default),
        timestamp=release.published_at,
    )
    embed.set_footer(text="Опубліковано", icon_url=Config.PUBLIC.bot.assets.avatar)
    return embed


def build_changelog_view(release: Release) -> discord.ui.View:
    view = discord.ui.View(timeout=None)
    view.add_item(discord.ui.Button(label="Відкрити на GitHub", url=release.url, emoji="🐙"))
    return view


def build_unavailable_embed(version: str | None) -> discord.Embed:
    target = f"релізу **{version}**" if version else "релізів"
    return discord.Embed(
        title="Список змін недоступний",
        description=(
            f"Не вдалося знайти опис {target}. Спробуйте пізніше або відкрийте "
            f"[сторінку релізів]({Config.PUBLIC.bot.urls.github}/releases)."
        ),
        color=hex_to_color(Config.PUBLIC.bot.color.warn),
    )
