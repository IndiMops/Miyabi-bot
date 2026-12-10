import discord
from discord import app_commands
from discord.ext import commands

from embeds.wiki.characters import current_characters
from utils.logger import logger
from views.nav import build_navigation_level


class CharactersCommand(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    async def agent_autocomplete(
        self,
        interaction: discord.Interaction,
        current: str,
    ) -> list[app_commands.Choice[str]]:
        return [
            app_commands.Choice(
                name=route.display_name,
                value=route.key,
            )
            for route in current_characters().routes.search(current)
        ]

    @app_commands.command(
        name="characters",
        description="Get information about characters.",
    )
    @app_commands.describe(
        agent="Почніть вводити ім'я агента для швидкого переходу.",
    )
    @app_commands.autocomplete(
        agent=agent_autocomplete,
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    async def characters(
        self,
        interaction: discord.Interaction,
        agent: str | None = None,
    ):
        # One snapshot per interaction: the content may be reloaded meanwhile
        # (cogs/core/wiki_sync.py), but this menu keeps the tree it opened.
        snapshot = current_characters()
        history = ["Main"]

        if agent is not None:
            route = snapshot.routes.find(agent)

            if route is None:
                await interaction.response.send_message(
                    f"Сторінку агента `{agent}` не знайдено. "
                    "Скористайтеся підказками autocomplete.",
                    ephemeral=True,
                )
                return

            history = route.history

        embed, view = build_navigation_level(
            history,
            snapshot.tree,
            "Виберіть елемент персонажа...",
            {},
        )

        await interaction.response.send_message(
            embed=embed,
            view=view,
            ephemeral=True,
        )
        view.bind_to_interaction(interaction)


async def setup(bot: commands.Bot):
    await bot.add_cog(CharactersCommand(bot))
    logger.info("Characters command cog loaded.")
