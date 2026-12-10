import math

import discord
from discord import app_commands
from discord.ext import commands

from embeds.information.info import BotStats, build_info_embed, build_info_view
from utils.config import Config
from utils.logger import logger
from utils.misc import get_release_version


def collect_stats(bot: commands.Bot) -> BotStats:
    latency = bot.latency
    return BotStats(
        version=get_release_version(Config.PUBLIC.bot.version),
        guild_count=len(bot.guilds),
        latency_ms=round(latency * 1000) if math.isfinite(latency) else None,
        started_at=getattr(bot, "started_at", None),
        command_count=len(bot.tree.get_commands()),
    )


class InfoCommand(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(name="info", description="Show information about the bot.")
    async def info(self, interaction: discord.Interaction):
        await interaction.response.send_message(
            embed=build_info_embed(collect_stats(self.bot)),
            view=build_info_view(),
            ephemeral=True,
        )


async def setup(bot: commands.Bot):
    await bot.add_cog(InfoCommand(bot))
    logger.info("Info command cog loaded.")
