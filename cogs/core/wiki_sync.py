"""Keeps the /characters content in sync with the wiki database (plan tasks D3, D8).

Without `WIKI_DATABASE` the cog does nothing and the bot shows the bundled
JSON content. With it, the cog loads the database while the bot starts (before
it is ready) and then checks the content version every minute; it reloads only
when the version changed. Publishing in the admin panel therefore reaches the
bot within a minute, without a restart.

If the database cannot be used (missing file, other schema, no content yet,
read error), the bot keeps the content it already shows and logs the reason
once; it logs again when the reason changes or the database recovers.
"""

import asyncio

from discord.ext import commands, tasks

from embeds.wiki.characters import current_characters, install_characters
from utils.logger import logger
from wiki.storage.source import (
    DatabaseContentSource,
    DatabaseSettings,
    SourceUnavailable,
)

POLL_INTERVAL_SECONDS = 60


class WikiSync(commands.Cog):
    def __init__(self, bot: commands.Bot, source: DatabaseContentSource | None = None) -> None:
        self.bot = bot
        if source is None:
            settings = DatabaseSettings.from_env()
            source = DatabaseContentSource(settings) if settings else None
        self.source = source
        self.loaded_version: int | None = None
        # A version whose content could not be installed is not retried until
        # the database changes again (no error every minute).
        self._failed_version: int | None = None
        self._issue: str | None = None

    async def cog_load(self) -> None:
        if self.source is None:
            logger.info("Wiki content: bundled JSON (WIKI_DATABASE is not set)")
            return
        await self.refresh()
        self.poll.start()

    async def cog_unload(self) -> None:
        self.poll.cancel()
        if self.source is not None:
            self.source.close()

    @tasks.loop(seconds=POLL_INTERVAL_SECONDS)
    async def poll(self) -> None:
        await self.refresh()

    @poll.before_loop
    async def before_poll(self) -> None:
        # cog_load already loaded the content; the first check is a minute later.
        await asyncio.sleep(POLL_INTERVAL_SECONDS)

    async def refresh(self) -> bool:
        """Reload the content if the database version changed; return whether it did."""
        source = self.source
        if source is None:
            return False
        version: int | None = None
        try:
            version = await asyncio.to_thread(source.version)
            if version in (self.loaded_version, self._failed_version):
                return False
            loaded = await asyncio.to_thread(source.load)
            install_characters(
                loaded.result.content, f"{source.description}, version {loaded.version}"
            )
        except SourceUnavailable as error:
            self._report(str(error))
            return False
        except Exception as error:  # noqa: BLE001 - a broken update must never stop the bot
            self._failed_version = version
            logger.opt(exception=error).error(
                f"Wiki content version {version} could not be loaded; "
                f"keeping {current_characters().source}"
            )
            return False

        self.loaded_version = loaded.version
        content = loaded.result.content
        logger.info(
            f"Wiki content loaded from {source.description}, version {loaded.version}: "
            f"{len(content.attributes)} attributes, {len(content.agents)} agents"
        )
        for problem in loaded.result.problems:
            logger.warning(f"Wiki content: left out {problem}")
        self._issue = None
        self._failed_version = None
        return True

    def _report(self, issue: str) -> None:
        if issue == self._issue:
            return
        self._issue = issue
        logger.warning(
            f"Wiki database unavailable ({issue}); keeping {current_characters().source}"
        )


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(WikiSync(bot))
    logger.info("Wiki sync cog loaded.")
