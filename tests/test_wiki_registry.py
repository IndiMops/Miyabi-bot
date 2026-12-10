"""Tests for the /characters node registry built from wiki data (plan task C3)."""

import unittest

import discord

from tests.test_wiki_models import make_agent
from wiki.builder import MAIN
from wiki.loader import WikiDataError, check_content, load_attributes, load_content
from wiki.models import Attribute
from wiki.registry import NavTree, Node

ETHER = {
    "key": "ether",
    "label": "Ефірні агенти",
    "description": "Опис.",
    "list_heading": "Агенти ефірного атрибуту",
    "placeholder": "Оберіть ефірного агента...",
    "shortcut_label": "До ефірних агентів",
}


def make_tree(attributes, agents) -> NavTree:
    main = Node(embed=discord.Embed(title="Main"), placeholder="Оберіть атрибут...")
    return NavTree(main, check_content(attributes, agents))


class ContentTests(unittest.TestCase):
    def test_repository_content_is_consistent(self) -> None:
        content = load_content()
        self.assertGreaterEqual(len(content.attributes), 7)
        for agent in content.agents:
            with self.subTest(agent=agent.key):
                self.assertIn(agent.attribute, {a.key for a in content.attributes})

    def test_node_key_of_attribute(self) -> None:
        self.assertEqual(Attribute(**ETHER).node_key, "EtherCharacters")

    def test_attribute_keys_are_unique(self) -> None:
        self.assertEqual(len({a.key for a in load_attributes()}), len(load_attributes()))

    def test_agent_with_unknown_attribute_is_rejected(self) -> None:
        with self.assertRaises(WikiDataError):
            check_content([Attribute(**ETHER)], [make_agent(attribute="fire")])

    def test_search_terms_must_be_unique_across_agents(self) -> None:
        first = make_agent()
        second = make_agent(
            key="Other",
            name="Інша",
            aliases=["Тест"],  # also an alias of the first agent
            sections=[{**first.sections[0].model_dump(), "key": "OtherBasicInfo"}],
        )
        with self.assertRaises(WikiDataError):
            check_content([Attribute(**ETHER)], [first, second])

    def test_agent_key_cannot_clash_with_a_menu_node(self) -> None:
        with self.assertRaises(WikiDataError):
            check_content([Attribute(**ETHER)], [make_agent(key="EtherCharacters")])


class NavTreeTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tree = make_tree([Attribute(**ETHER)], [make_agent()])

    def test_main_lists_attributes(self) -> None:
        self.assertEqual(
            self.tree.get_children(MAIN), [{"label": "Ефірні агенти", "value": "EtherCharacters"}]
        )
        self.assertEqual(self.tree.get_placeholder(MAIN, "x"), "Оберіть атрибут...")

    def test_attribute_page_lists_its_agents(self) -> None:
        page = self.tree.get_embed("EtherCharacters")
        self.assertEqual(
            [field.name for field in page.fields], ["Агенти ефірного атрибуту", "Тестова Агентка"]
        )
        self.assertEqual(
            [child["value"] for child in self.tree.get_children("EtherCharacters")], ["Tester"]
        )

    def test_agent_and_section_nodes(self) -> None:
        self.assertEqual(self.tree.get_embed("Tester").title, "Основна інформація: Огляд — 1/2")
        self.assertEqual(len(self.tree.get_pages("TesterBasicInfo")), 2)
        self.assertEqual(self.tree.get_children("TesterProfile"), [])
        self.assertIsNone(self.tree.get_pages("Unknown"))

    def test_shortcuts_only_on_agent_levels(self) -> None:
        self.assertEqual(self.tree.get_shortcuts([MAIN, "EtherCharacters"]), [])
        shortcuts = self.tree.get_shortcuts([MAIN, "EtherCharacters", "Tester", "TesterProfile"])
        self.assertEqual(
            [(s["label"], s["history"]) for s in shortcuts],
            [("До ефірних агентів", [MAIN, "EtherCharacters"]), ("До стихій", [MAIN])],
        )

    def test_empty_attribute_has_a_placeholder_note(self) -> None:
        tree = make_tree([Attribute(**ETHER)], [])
        page = tree.get_embed("EtherCharacters")
        self.assertIn("з'являться", page.fields[0].value)
        self.assertEqual(tree.get_children("EtherCharacters"), [])

    def test_controls_are_buttons(self) -> None:
        self.assertTrue(self.tree.NAV_CONTROLS_AS_BUTTONS)


if __name__ == "__main__":
    unittest.main()
