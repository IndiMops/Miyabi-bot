"""Tests for the wiki database: schema, migrations, repository, CLI (plan tasks D1, D2)."""

import os
import shutil
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from alembic import command
from alembic.autogenerate import compare_metadata
from alembic.runtime.migration import MigrationContext
from sqlmodel import SQLModel

from embeds.wiki.characters.menu import build_main_page
from wiki.loader import CONTENT_DIR, WikiDataError, read_content
from wiki.models import Attribute
from wiki.registry import NavTree, Node
from wiki.storage.__main__ import main as cli
from wiki.storage.backup import backup_database
from wiki.storage.db import create_db_engine, database_path
from wiki.storage.files import write_content
from wiki.storage.migrate import (
    alembic_config,
    current_revision,
    head_revision,
    upgrade,
)
from wiki.storage.repository import ConflictError, NotFoundError, WikiRepository
from wiki.storage.schema import State

_TEMPLATE_DIR = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
TEMPLATE = Path(_TEMPLATE_DIR.name) / "template.sqlite3"
JSON_CONTENT = read_content()


def setUpModule() -> None:
    # One migrated database with the repository content; every test copies it.
    upgrade(TEMPLATE)
    engine = create_db_engine(TEMPLATE)
    try:
        WikiRepository(engine).import_content(JSON_CONTENT)
    finally:
        engine.dispose()


def tearDownModule() -> None:
    _TEMPLATE_DIR.cleanup()


class DatabaseTestCase(unittest.TestCase):
    """A fresh copy of the template database per test."""

    def setUp(self) -> None:
        directory = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(directory.cleanup)
        self.directory = Path(directory.name)
        self.path = self.directory / "wiki.sqlite3"
        shutil.copy(TEMPLATE, self.path)
        self.engine = create_db_engine(self.path)
        self.addCleanup(self.engine.dispose)
        self.repo = WikiRepository(self.engine)

    def count(self, table: str) -> int:
        with self.engine.connect() as connection:
            return connection.exec_driver_sql(f"SELECT COUNT(*) FROM {table}").scalar_one()

    def sql(self, statement: str) -> None:
        with self.engine.begin() as connection:
            connection.exec_driver_sql(statement)


def tree_dump(content) -> dict:
    tree = NavTree(Node(embed=build_main_page(), placeholder="Оберіть атрибут агента..."), content)
    dump = {}
    for key, node in tree.nodes.items():
        dump[key] = {
            "embed": node.embed.to_dict(),
            "children": node.children,
            "pages": [(page.to_dict(), getattr(page, "links", ())) for page in node.pages or []],
            "placeholder": node.placeholder,
        }
    return dump


class MigrationTests(unittest.TestCase):
    def test_migrations_match_the_models(self) -> None:
        engine = create_db_engine(TEMPLATE, read_only=True)
        try:
            with engine.connect() as connection:
                context = MigrationContext.configure(
                    connection, opts={"render_as_batch": True, "compare_type": True}
                )
                self.assertEqual(compare_metadata(context, SQLModel.metadata), [])
            self.assertEqual(current_revision(engine), head_revision())
        finally:
            engine.dispose()

    def test_downgrade_and_upgrade_again(self) -> None:
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as directory:
            path = Path(directory) / "wiki.sqlite3"
            upgrade(path)
            engine = create_db_engine(path)
            try:
                command.downgrade(alembic_config(engine), "base")
                self.assertIsNone(current_revision(engine))
                command.upgrade(alembic_config(engine), "head")
                self.assertEqual(current_revision(engine), head_revision())
            finally:
                engine.dispose()

    def test_database_path_comes_from_the_environment(self) -> None:
        with mock.patch.dict(os.environ, {"WIKI_DATABASE": "/srv/wiki/content.sqlite3"}):
            self.assertEqual(database_path(), Path("/srv/wiki/content.sqlite3"))
        with mock.patch.dict(os.environ, {"WIKI_DATABASE": ""}):
            self.assertEqual(database_path(), Path("data") / "wiki.sqlite3")


class ImportExportTests(DatabaseTestCase):
    def test_both_states_load_exactly_the_json_content(self) -> None:
        for state in State:
            with self.subTest(state=state):
                result = self.repo.load_content(state)
                self.assertEqual(result.content, JSON_CONTENT)
                self.assertEqual(result.problems, [])

    def test_navigation_tree_from_the_database_equals_the_json_tree(self) -> None:
        self.assertEqual(
            tree_dump(self.repo.load_content(State.PUBLISHED).content), tree_dump(JSON_CONTENT)
        )

    def test_export_reproduces_the_committed_files(self) -> None:
        target = self.directory / "export"
        write_content(self.repo.export_content(), target)
        for source in [CONTENT_DIR / "attributes.json", *sorted((CONTENT_DIR / "agents").glob("*.json"))]:
            with self.subTest(file=source.name):
                exported = target / source.relative_to(CONTENT_DIR)
                self.assertEqual(exported.read_bytes(), source.read_bytes())

    def test_export_prune_removes_stale_agent_files(self) -> None:
        target = self.directory / "export"
        (target / "agents").mkdir(parents=True)
        (target / "agents" / "gone.json").write_text("{}", encoding="utf-8")
        write_content(self.repo.export_content(), target, prune=True)
        self.assertFalse((target / "agents" / "gone.json").exists())

    def test_import_needs_replace_when_the_database_has_content(self) -> None:
        with self.assertRaises(WikiDataError):
            self.repo.import_content(JSON_CONTENT)
        self.repo.import_content(JSON_CONTENT, replace=True)
        self.assertEqual(self.repo.load_content(State.PUBLISHED).content, JSON_CONTENT)
        # The history keeps both imports.
        self.assertEqual([r.action for r in self.repo.history("agent", "Aria")], ["import", "import"])

    def test_draft_only_import_publishes_nothing(self) -> None:
        self.repo.import_content(JSON_CONTENT, replace=True, publish=False)
        self.assertEqual(len(self.repo.load_content(State.DRAFT).content.agents), len(JSON_CONTENT.agents))
        self.assertEqual(self.repo.load_content(State.PUBLISHED).content.agents, ())


class DraftAndPublishTests(DatabaseTestCase):
    def changed_aria(self, summary: str = "Новий опис для списку."):
        return self.repo.get_agent("Aria").model_copy(update={"list_summary": summary})

    def test_saving_a_draft_keeps_the_published_version(self) -> None:
        draft_version = self.repo.version(State.DRAFT)
        published_version = self.repo.version(State.PUBLISHED)

        revision = self.repo.save_agent(self.changed_aria(), author="tester")

        self.assertEqual(revision, 2)
        self.assertEqual(self.repo.get_agent("Aria").list_summary, "Новий опис для списку.")
        self.assertNotEqual(self.repo.get_agent("Aria", State.PUBLISHED).list_summary, "Новий опис для списку.")
        self.assertEqual(self.repo.version(State.DRAFT), draft_version + 1)
        self.assertEqual(self.repo.version(State.PUBLISHED), published_version)
        status = next(s for s in self.repo.statuses() if s.key == "Aria")
        self.assertTrue(status.has_unpublished_changes)

    def test_publish_copies_the_draft(self) -> None:
        self.repo.save_agent(self.changed_aria(), author="tester")
        published_version = self.repo.version(State.PUBLISHED)

        self.repo.publish_agent("Aria", author="tester")

        self.assertEqual(self.repo.get_agent("Aria", State.PUBLISHED), self.repo.get_agent("Aria"))
        self.assertEqual(self.repo.version(State.PUBLISHED), published_version + 1)
        status = next(s for s in self.repo.statuses() if s.key == "Aria")
        self.assertFalse(status.has_unpublished_changes)

    def test_a_stale_draft_revision_is_a_conflict(self) -> None:
        self.repo.save_agent(self.changed_aria("Перша правка."), author="first", expected_revision=1)
        with self.assertRaises(ConflictError):
            self.repo.save_agent(self.changed_aria("Друга правка."), author="second", expected_revision=1)
        self.assertEqual(self.repo.get_agent("Aria").list_summary, "Перша правка.")

    def test_invalid_data_changes_nothing(self) -> None:
        version = self.repo.version(State.DRAFT)
        pages = self.count("pages")
        clash = self.repo.get_agent("Aria").model_copy(update={"aliases": ["Аліса"]})  # Alice's alias
        with self.assertRaises(WikiDataError):
            self.repo.save_agent(clash, author="tester")
        unknown = self.repo.get_agent("Aria").model_copy(update={"attribute": "water"})
        with self.assertRaises(WikiDataError):
            self.repo.save_agent(unknown, author="tester")
        self.assertEqual(self.repo.get_agent("Aria"), self.repo.get_agent("Aria", State.PUBLISHED))
        self.assertEqual(self.repo.version(State.DRAFT), version)
        self.assertEqual(self.count("pages"), pages)

    def test_publishing_needs_the_attribute_published(self) -> None:
        water = Attribute(
            key="water",
            label="Водяні агенти",
            description="Тестовий атрибут.",
            list_heading="Агенти водяного атрибута",
            placeholder="Оберіть водяного агента...",
            shortcut_label="До водяних агентів",
        )
        self.repo.save_attribute(water, author="tester")
        agent = self.repo.get_agent("Aria").model_copy(
            update={"key": "Tester", "name": "Тестер", "aliases": [], "attribute": "water",
                    "sections": [s.model_copy(update={"key": "Tester" + s.key[4:]})
                                 for s in self.repo.get_agent("Aria").sections]}
        )
        self.repo.save_agent(agent, author="tester")
        with self.assertRaises(WikiDataError):
            self.repo.publish_agent("Tester", author="tester")

        self.repo.publish_attribute("water", author="tester")
        self.repo.publish_agent("Tester", author="tester")
        published = self.repo.load_content(State.PUBLISHED).content
        self.assertIn("Tester", [a.key for a in published.agents])
        self.assertEqual(published.attributes[-1].key, "water")

    def test_unpublish_and_delete_an_agent(self) -> None:
        pages = self.count("pages")
        aria_pages = sum(len(s.pages) for s in self.repo.get_agent("Aria").sections)

        self.repo.unpublish_agent("Aria", author="tester")
        self.assertNotIn("Aria", [a.key for a in self.repo.load_content(State.PUBLISHED).content.agents])
        self.assertEqual(self.count("pages"), pages - aria_pages)

        self.repo.delete_agent("Aria", author="tester")
        with self.assertRaises(NotFoundError):
            self.repo.get_agent("Aria")
        self.assertEqual(self.count("pages"), pages - 2 * aria_pages)
        self.assertEqual(self.repo.history("agent", "Aria")[0].action, "delete")

    def test_an_attribute_in_use_cannot_be_unpublished_or_deleted(self) -> None:
        with self.assertRaises(WikiDataError):
            self.repo.unpublish_attribute("ether", author="tester")
        with self.assertRaises(WikiDataError):
            self.repo.delete_attribute("ether", author="tester")

    def test_reorder_attributes(self) -> None:
        keys = [a.key for a in self.repo.load_content(State.DRAFT).content.attributes]
        self.repo.reorder_attributes(list(reversed(keys)), author="tester")
        self.assertEqual(
            [a.key for a in self.repo.load_content(State.DRAFT).content.attributes], list(reversed(keys))
        )
        self.assertEqual([a.key for a in self.repo.load_content(State.PUBLISHED).content.attributes], keys)
        with self.assertRaises(WikiDataError):
            self.repo.reorder_attributes(keys[:-1], author="tester")


class HistoryTests(DatabaseTestCase):
    def test_every_change_is_recorded_and_can_be_restored(self) -> None:
        original = self.repo.get_agent("Ellen")
        self.repo.save_agent(original.model_copy(update={"list_summary": "Перша."}), author="a")
        self.repo.save_agent(original.model_copy(update={"list_summary": "Друга."}), author="b")

        history = self.repo.history("agent", "Ellen")
        self.assertEqual([r.action for r in history], ["save", "save", "import"])
        self.assertEqual([r.author for r in history[:2]], ["b", "a"])

        revision = self.repo.restore(history[-1].id, author="c")
        self.assertEqual(revision, 4)
        self.assertEqual(self.repo.get_agent("Ellen"), original)


class TolerantLoadTests(DatabaseTestCase):
    def test_a_clashing_agent_is_left_out(self) -> None:
        self.sql("UPDATE agents SET attribute = 'water' WHERE key = 'Hugo' AND state = 'published'")
        with self.assertRaises(WikiDataError):
            self.repo.load_content(State.PUBLISHED)
        result = self.repo.load_content(State.PUBLISHED, strict=False)
        self.assertNotIn("Hugo", [a.key for a in result.content.agents])
        self.assertEqual(len(result.content.agents), len(JSON_CONTENT.agents) - 1)
        self.assertTrue(any("Hugo" in problem for problem in result.problems))

    def test_an_invalid_agent_is_left_out(self) -> None:
        self.sql(
            "UPDATE pages SET name = '' WHERE id = (SELECT p.id FROM pages p "
            "JOIN sections s ON p.section_id = s.id JOIN agents a ON s.agent_id = a.id "
            "WHERE a.key = 'Roxy' AND a.state = 'draft' LIMIT 1)"
        )
        result = self.repo.load_content(State.DRAFT, strict=False)
        self.assertNotIn("Roxy", [a.key for a in result.content.agents])
        self.assertTrue(any("Roxy" in problem for problem in result.problems))


class BackupTests(DatabaseTestCase):
    def test_backup_keeps_the_newest_copies(self) -> None:
        target = self.directory / "backups"
        for _ in range(3):
            latest = backup_database(self.path, target, keep=2)
        self.assertEqual(len(list(target.glob("wiki-*.sqlite3"))), 2)
        connection = sqlite3.connect(latest)
        try:
            agents = connection.execute("SELECT COUNT(*) FROM agents WHERE state = 'published'").fetchone()[0]
        finally:
            connection.close()
        self.assertEqual(agents, len(JSON_CONTENT.agents))


class CliTests(unittest.TestCase):
    def test_upgrade_import_status_export_backup(self) -> None:
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as directory:
            root = Path(directory)
            database = str(root / "wiki.sqlite3")
            with mock.patch("builtins.print"):
                self.assertEqual(cli(["--database", database, "upgrade"]), 0)
                self.assertEqual(cli(["--database", database, "import"]), 0)
                self.assertEqual(cli(["--database", database, "status"]), 0)
                self.assertEqual(cli(["--database", database, "export", "--to", str(root / "out")]), 0)
                self.assertEqual(
                    cli(["--database", database, "backup", "--to", str(root / "backups")]), 0
                )
            with mock.patch("sys.stderr"):
                self.assertEqual(cli(["--database", database, "import"]), 1)  # needs --replace
            self.assertEqual(
                (root / "out" / "agents" / "alice.json").read_bytes(),
                (CONTENT_DIR / "agents" / "alice.json").read_bytes(),
            )

    def test_commands_need_an_existing_database(self) -> None:
        with (
            tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as directory,
            self.assertRaises(SystemExit),
        ):
            cli(["--database", str(Path(directory) / "missing.sqlite3"), "status"])


if __name__ == "__main__":
    unittest.main()
