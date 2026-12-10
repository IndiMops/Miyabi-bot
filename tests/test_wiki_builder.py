"""Tests for the wiki embed builder (plan task C2)."""

import unittest

from embeds.general import LinkedEmbed
from tests.test_wiki_models import FIXTURE, make_agent
from utils.config import Config
from utils.misc import hex_to_color
from wiki.builder import MAIN, AgentMenu, agent_color, build_route
from wiki.loader import load_agent


class BuilderTests(unittest.TestCase):
    def setUp(self) -> None:
        self.agent = load_agent(FIXTURE)
        self.menu = AgentMenu(self.agent)

    def test_titles_are_numbered_only_in_multi_page_sections(self) -> None:
        basic = [page.title for page in self.menu.get_pages("TesterBasicInfo")]
        self.assertEqual(
            basic, ["Основна інформація: Огляд — 1/2", "Основна інформація: Характеристики — 2/2"]
        )
        self.assertEqual(self.menu.get_embed("TesterProfile").title, "Профіль: Медіа")

    def test_page_content_author_thumbnail_footer(self) -> None:
        page = self.menu.get_embed("TesterBasicInfo")
        self.assertEqual(page.description, "Перший рядок.\n\nДругий абзац.")
        self.assertEqual([(f.name, f.inline) for f in page.fields], [("Ранг:", True), ("Атрибут:", True)])
        self.assertEqual(page.image.url, "https://example.com/overview.png")
        self.assertEqual(page.author.name, "Тестова Агентка")
        self.assertEqual(page.author.url, "https://example.com/wiki/Tester")
        self.assertEqual(page.thumbnail.url, "https://example.com/thumb.png")
        self.assertIn("Mops Storage", page.footer.text)
        self.assertLessEqual(len(page), 6000)

    def test_links_become_page_links(self) -> None:
        page = self.menu.get_embed("TesterProfile")
        self.assertIsInstance(page, LinkedEmbed)
        self.assertEqual(page.links, (("Character Demo", "https://www.youtube.com/watch?v=abc"),))

    def test_color_defaults_to_attribute(self) -> None:
        self.assertEqual(
            agent_color(self.agent),
            hex_to_color(Config.PUBLIC.bot.color.attribute_colors.ether),
        )
        self.assertEqual(agent_color(make_agent(color="#243A63")), hex_to_color("243A63"))

    def test_navigation_contract(self) -> None:
        self.assertEqual(
            [tab["value"] for tab in self.menu.get_children(MAIN)],
            ["TesterBasicInfo", "TesterProfile"],
        )
        self.assertEqual(
            self.menu.get_children(MAIN)[0]["description"], "Огляд і характеристики — 2 сторінки"
        )
        self.assertIs(self.menu.get_pages(MAIN), self.menu.get_pages("TesterBasicInfo"))
        self.assertEqual(self.menu.get_children("TesterProfile"), [])
        self.assertEqual(self.menu.get_placeholder(MAIN, "x"), self.agent.placeholder)
        self.assertEqual(self.menu.get_placeholder("TesterProfile", "x"), "x")

    def test_route(self) -> None:
        route = build_route(self.agent, "EtherCharacters")
        self.assertEqual(route.history, ["Main", "EtherCharacters", "Tester"])
        self.assertIn("Тест", route.search_terms)


if __name__ == "__main__":
    unittest.main()
