import aiohttp
import discord
from discord import app_commands
from discord.ext import commands, tasks

from embeds.information.changelog import (
    build_changelog_embed,
    build_changelog_view,
    build_unavailable_embed,
)
from utils.config import Config
from utils.logger import logger
from utils.misc import get_release_version
from utils.releases import Release, ReleaseCache, normalize_tag, repo_slug


def resolve_release(
    cache: ReleaseCache, requested: str | None, running_version: str
) -> tuple[Release | None, str | None]:
    """Pick the release to show and an optional note about the choice.

    Without `requested`, the release the bot is running; if that version has
    no published release yet (for example a beta build), the latest one.
    """
    if requested:
        return cache.get(requested), None
    release = cache.get(running_version)
    if release is not None:
        return release, None
    latest = cache.latest()
    if latest is None:
        return None, None
    return latest, (
        f"Для версії {normalize_tag(running_version)} ще немає опублікованого "
        f"релізу, тому показано останній."
    )


class ChangelogCommand(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot
        self.cache = ReleaseCache(repo_slug(Config.PUBLIC.bot.urls.github))
        self._session: aiohttp.ClientSession | None = None

    async def cog_load(self) -> None:
        self._session = aiohttp.ClientSession()
        self.refresh_releases.start()

    async def cog_unload(self) -> None:
        self.refresh_releases.cancel()
        if self._session is not None:
            await self._session.close()

    @tasks.loop(hours=1)
    async def refresh_releases(self) -> None:
        if self._session is not None:
            await self.cache.refresh(self._session)

    @app_commands.command(
        name="changelog",
        description="Show what's new in a bot release.",
    )
    @app_commands.describe(version="Release version, for example v0.3.0")
    async def changelog(
        self, interaction: discord.Interaction, version: str | None = None
    ) -> None:
        await interaction.response.defer(ephemeral=True)
        if not self.cache.releases and self._session is not None:
            await self.cache.refresh(self._session)

        running = get_release_version(Config.PUBLIC.bot.version)
        release, note = resolve_release(self.cache, version, running)
        if release is None:
            await interaction.followup.send(
                embed=build_unavailable_embed(normalize_tag(version) if version else None),
                ephemeral=True,
            )
            return
        await interaction.followup.send(
            embed=build_changelog_embed(release, note=note),
            view=build_changelog_view(release),
            ephemeral=True,
        )

    @changelog.autocomplete("version")
    async def version_autocomplete(
        self, interaction: discord.Interaction, current: str
    ) -> list[app_commands.Choice[str]]:
        # Reads only the in-memory cache: no HTTP request per keystroke.
        return [
            app_commands.Choice(name=release.name[:100], value=release.tag)
            for release in self.cache.search(current)
        ]


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(ChangelogCommand(bot))
    logger.info("Changelog command cog loaded.")
