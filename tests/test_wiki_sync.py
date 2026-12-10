"""Tests for the bot reading the wiki database (plan tasks D3, D8)."""

import os
import shutil
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from cogs.core.wiki_sync import WikiSync
from embeds.wiki.characters import current_characters, install_characters
from embeds.wiki.characters.content import BUNDLED_SOURCE
from wiki.loader import WikiContent, load_content
from wiki.storage.db import create_db_engine
from wiki.storage.migrate import upgrade
from wiki.storage.repository import WikiRepository
from wiki.storage.schema import State
from wiki.storage.source import (
    DatabaseContentSource,
    DatabaseSettings,
    SourceUnavailable,
)

_TEMPLATE_DIR = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
TEMPLATE = Path(_TEMPLATE_DIR.name) / "template.sqlite3"
EMPTY_TEMPLATE = Path(_TEMPLATE_DIR.name) / "empty.sqlite3"
BUNDLED = load_content()


def setUpModule() -> None:
    upgrade(EMPTY_TEMPLATE)  # migrated, no content
    upgrade(TEMPLATE)
    engine = create_db_engine(TEMPLATE)
    try:
        WikiRepository(engine).import_content(BUNDLED)
    finally:
        engine.dispose()


def tearDownModule() -> None:
    _TEMPLATE_DIR.cleanup()


def restore_bundled_content() -> None:
    install_characters(BUNDLED, BUNDLED_SOURCE)


class DatabaseCase(unittest.TestCase):
    """A writable copy of the template database plus a read-only source on it."""

    template = TEMPLATE
    state = State.PUBLISHED

    def setUp(self) -> None:
        directory = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "wiki.sqlite3"
        shutil.copy(self.template, self.path)
        self.writer_engine = create_db_engine(self.path)
        self.addCleanup(self.writer_engine.dispose)
        self.writer = WikiRepository(self.writer_engine)
        self.source = DatabaseContentSource(DatabaseSettings(self.path, self.state))
        self.addCleanup(self.source.close)
        self.addCleanup(restore_bundled_content)

    def change_aria_draft(self, summary: str = "Змінений опис Арії.") -> None:
        aria = self.writer.get_agent("Aria").model_copy(update={"list_summary": summary})
        self.writer.save_agent(aria, author="tester")


class ContentSwapTests(unittest.TestCase):
    def tearDown(self) -> None:
        restore_bundled_content()

    def test_install_switches_tree_and_routes_together(self) -> None:
        without_hugo = WikiContent(
            BUNDLED.attributes, tuple(a for a in BUNDLED.agents if a.key != "Hugo")
        )
        installed = install_characters(without_hugo, "test")
        self.assertIs(current_characters(), installed)
        self.assertIsNone(installed.routes.find("Hugo"))
        self.assertNotIn("Hugo", installed.tree.nodes)
        self.assertEqual(installed.source, "test")

    def test_broken_content_keeps_the_current_one(self) -> None:
        before = current_characters()
        alice = next(a for a in BUNDLED.agents if a.key == "Alice")
        clash = alice.model_copy(  # a valid tree, but with Alice's aliases
            update={
                "key": "AliceCopy",
                "name": "Копія Аліси",
                "sections": [
                    s.model_copy(update={"key": "AliceCopy" + s.key.removeprefix("Alice")})
                    for s in alice.sections
                ],
            }
        )
        broken = WikiContent(BUNDLED.attributes, (*BUNDLED.agents, clash))
        with self.assertRaises(ValueError):
            install_characters(broken, "broken")
        self.assertIs(current_characters(), before)


class SettingsTests(unittest.TestCase):
    def test_not_configured_without_wiki_database(self) -> None:
        with mock.patch.dict(os.environ, {"WIKI_DATABASE": ""}):
            self.assertIsNone(DatabaseSettings.from_env())

    def test_published_is_the_default_state(self) -> None:
        with mock.patch.dict(os.environ, {"WIKI_DATABASE": "data/wiki.sqlite3", "WIKI_CONTENT_STATE": ""}):
            self.assertEqual(
                DatabaseSettings.from_env(), DatabaseSettings(Path("data/wiki.sqlite3"), State.PUBLISHED)
            )

    def test_draft_state_and_invalid_values(self) -> None:
        env = {"WIKI_DATABASE": "data/wiki.sqlite3", "WIKI_CONTENT_STATE": "Draft"}
        with mock.patch.dict(os.environ, env):
            self.assertEqual(DatabaseSettings.from_env().state, State.DRAFT)
        with mock.patch.dict(os.environ, {**env, "WIKI_CONTENT_STATE": "live"}), self.assertRaises(ValueError):
            DatabaseSettings.from_env()


class SourceTests(DatabaseCase):
    def test_load_returns_the_content_and_its_version(self) -> None:
        loaded = self.source.load()
        self.assertEqual(loaded.result.content, BUNDLED)
        self.assertEqual(loaded.version, self.source.version())

    def test_published_source_ignores_draft_changes(self) -> None:
        version = self.source.version()
        self.change_aria_draft()
        self.assertEqual(self.source.version(), version)
        self.assertEqual(self.source.load().result.content, BUNDLED)

    def test_missing_file(self) -> None:
        source = DatabaseContentSource(DatabaseSettings(self.path.with_name("missing.sqlite3"), State.PUBLISHED))
        with self.assertRaises(SourceUnavailable):
            source.version()

    def test_database_without_the_schema(self) -> None:
        plain = self.path.with_name("plain.sqlite3")
        sqlite3.connect(plain).close()
        source = DatabaseContentSource(DatabaseSettings(plain, State.PUBLISHED))
        self.addCleanup(source.close)
        with self.assertRaisesRegex(SourceUnavailable, "schema"):
            source.version()


class DraftSourceTests(DatabaseCase):
    state = State.DRAFT

    def test_draft_source_sees_unpublished_changes(self) -> None:
        version = self.source.version()
        self.change_aria_draft()
        self.assertEqual(self.source.version(), version + 1)
        aria = next(a for a in self.source.load().result.content.agents if a.key == "Aria")
        self.assertEqual(aria.list_summary, "Змінений опис Арії.")


class EmptyDatabaseTests(DatabaseCase):
    template = EMPTY_TEMPLATE

    def test_no_content_yet(self) -> None:
        with self.assertRaisesRegex(SourceUnavailable, "no published content"):
            self.source.load()


class WikiSyncTests(unittest.IsolatedAsyncioTestCase):
    state = State.DRAFT

    def setUp(self) -> None:
        DatabaseCase.setUp(self)  # same fixtures as the source tests
        self.cog = WikiSync(mock.MagicMock(), source=self.source)

    change_aria_draft = DatabaseCase.change_aria_draft
    template = TEMPLATE

    async def asyncTearDown(self) -> None:
        self.cog.poll.cancel()

    async def test_without_a_database_the_bundled_content_stays(self) -> None:
        with mock.patch.dict(os.environ, {"WIKI_DATABASE": ""}):
            cog = WikiSync(mock.MagicMock())
        before = current_characters()
        await cog.cog_load()
        self.assertIs(current_characters(), before)
        self.assertFalse(cog.poll.is_running())

    async def test_startup_loads_the_database_and_starts_polling(self) -> None:
        await self.cog.cog_load()
        self.assertIn("database", current_characters().source)
        self.assertEqual(self.cog.loaded_version, self.source.version())
        self.assertTrue(self.cog.poll.is_running())

    async def test_reload_only_when_the_version_changes(self) -> None:
        self.assertTrue(await self.cog.refresh())
        self.assertFalse(await self.cog.refresh())

        self.change_aria_draft()
        self.assertTrue(await self.cog.refresh())
        aria = current_characters().routes.find("Aria")
        self.assertIsNotNone(aria)
        page = current_characters().tree.get_embed("EtherCharacters")
        self.assertIn("Змінений опис Арії.", [field.value for field in page.fields])

    async def test_unavailable_database_keeps_content_and_logs_once(self) -> None:
        await self.cog.refresh()
        loaded = current_characters()
        self.source.close()
        self.path.unlink()
        with mock.patch("cogs.core.wiki_sync.logger") as logger:
            self.assertFalse(await self.cog.refresh())
            self.assertFalse(await self.cog.refresh())
        self.assertIs(current_characters(), loaded)
        self.assertEqual(logger.warning.call_count, 1)

    async def test_a_version_that_fails_to_install_is_not_retried(self) -> None:
        await self.cog.refresh()
        loaded = current_characters()
        self.change_aria_draft()
        with (
            mock.patch("cogs.core.wiki_sync.install_characters", side_effect=ValueError("broken")),
            mock.patch("cogs.core.wiki_sync.logger") as logger,
            mock.patch.object(self.source, "load", wraps=self.source.load) as load,
        ):
            self.assertFalse(await self.cog.refresh())
            self.assertFalse(await self.cog.refresh())  # same version: no new attempt
        self.assertEqual(load.call_count, 1)
        self.assertEqual(logger.opt.call_count, 1)
        self.assertIs(current_characters(), loaded)

        self.change_aria_draft("Ще одна правка.")
        self.assertTrue(await self.cog.refresh())  # a new version is tried again

    async def test_problems_are_logged_and_the_rest_loads(self) -> None:
        with self.writer_engine.begin() as connection:
            connection.exec_driver_sql(
                "UPDATE agents SET attribute = 'water' WHERE key = 'Hugo' AND state = 'draft'"
            )
            connection.exec_driver_sql("UPDATE meta SET value = value + 1 WHERE name = 'version.draft'")
        with mock.patch("cogs.core.wiki_sync.logger") as logger:
            self.assertTrue(await self.cog.refresh())
        self.assertIsNone(current_characters().routes.find("Hugo"))
        self.assertIsNotNone(current_characters().routes.find("Ellen"))
        self.assertTrue(any("Hugo" in str(call) for call in logger.warning.call_args_list))


if __name__ == "__main__":
    unittest.main()
