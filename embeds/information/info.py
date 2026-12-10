"""The /info embed and its link buttons.

The embed is built at response time from live bot data (`BotStats`); the
links come from `config.json → bot.info_links`. A link that is not available
yet (a future service) is shown as a disabled button marked «скоро».
"""

import platform
from dataclasses import dataclass
from datetime import datetime

import discord

from utils.config import Config
from utils.misc import hex_to_color

MAX_BUTTONS_PER_ROW = 5
COMING_SOON = "скоро"


@dataclass(frozen=True)
class BotStats:
    version: str  # release version without build metadata, e.g. "0.3.0"
    guild_count: int
    latency_ms: int | None  # None before the first heartbeat
    started_at: datetime | None
    command_count: int


@dataclass(frozen=True)
class InfoLink:
    label: str
    url: str
    emoji: str | None
    available: bool


def release_url(version: str) -> str:
    return f"{Config.PUBLIC.bot.urls.github}/releases/tag/v{version}"


def get_info_links() -> list[InfoLink]:
    """Links from config; `url_key` points into `bot.urls`."""
    urls = Config.PUBLIC.bot.urls
    return [
        InfoLink(
            label=link.label,
            url=urls[link.url_key],
            emoji=link.get("emoji"),
            available=bool(link.get("available", False)),
        )
        for link in Config.PUBLIC.bot.info_links
    ]


def build_info_embed(stats: BotStats) -> discord.Embed:
    bot = Config.PUBLIC.bot
    dev = Config.PUBLIC.dev
    latency = f"{stats.latency_ms} мс" if stats.latency_ms is not None else "—"
    uptime = (
        f"<t:{int(stats.started_at.timestamp())}:R>" if stats.started_at else "—"
    )

    embed = discord.Embed(
        title=bot.name,
        description=(
            "Вітаю. Я — ***Хошімі Міябі***, і цей бот служить довідником для "
            "тих, хто прагне пізнати Zenless Zone Zero."
        ),
        color=hex_to_color(bot.color.default),
    )
    embed.set_thumbnail(url=bot.assets.avatar)
    embed.set_image(url=bot.assets.banner)

    embed.add_field(
        name="Версія",
        value=(
            f"[v{stats.version}]({release_url(stats.version)})\n"
            f"оновлено <t:{bot.last_update}:R>"
        ),
    )
    embed.add_field(
        name="Розробник",
        value=f"{dev.emoji} [{dev.name}](https://discord.com/users/{dev.id})",
    )
    embed.add_field(name="Працює", value=f"з {uptime}")
    embed.add_field(name="Сервери", value=str(stats.guild_count))
    embed.add_field(name="Затримка", value=latency)
    embed.add_field(name="Команди", value=str(stats.command_count))
    embed.add_field(
        name="Технології",
        value=f"Python {platform.python_version()} · discord.py {discord.__version__}",
        inline=False,
    )
    embed.set_footer(
        text=(
            "Цей бот створено фанатами для фанатів. Він не пов’язаний із "
            "HoYoverse, усі права на гру залишаються за їх власниками."
        )
    )
    return embed


def build_info_view(links: list[InfoLink] | None = None) -> discord.ui.View:
    """Link buttons: available links first, then disabled «скоро» ones."""
    links = get_info_links() if links is None else links
    ordered = [link for link in links if link.available] + [
        link for link in links if not link.available
    ]
    view = discord.ui.View(timeout=None)
    for index, link in enumerate(ordered):
        label = link.label if link.available else f"{link.label} ({COMING_SOON})"
        view.add_item(
            discord.ui.Button(
                label=label,
                url=link.url,
                emoji=link.emoji,
                disabled=not link.available,
                row=index // MAX_BUTTONS_PER_ROW,
            )
        )
    return view
