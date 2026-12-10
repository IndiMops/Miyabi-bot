"""Tests for the wiki data models and the loader (plan task C1)."""

import json
import tempfile
import unittest
from pathlib import Path

from pydantic import ValidationError

from wiki.loader import WikiDataError, check_agents, load_agent, load_agents
from wiki.models import Agent, Page, Section, pages_label

FIXTURE = Path(__file__).resolve().parent / "fixtures" / "wiki_agent.json"


def fixture_data() -> dict:
    return json.loads(FIXTURE.read_text(encoding="utf-8"))


def make_agent(**changes) -> Agent:
    return Agent.model_validate({**fixture_data(), **changes})


class ModelValidationTests(unittest.TestCase):
    def test_fixture_is_valid(self) -> None:
        agent = load_agent(FIXTURE)
        self.assertEqual(agent.key, "Tester")
        self.assertEqual(len(agent.sections), 2)

    def test_unknown_keys_are_rejected(self) -> None:
        with self.assertRaises(ValidationError):
            make_agent(nickname="typo")

    def test_section_needs_pages(self) -> None:
        with self.assertRaises(ValidationError):
            Section(key="X", label="X", summary="X", pages=[])

    def test_empty_page_is_rejected(self) -> None:
        with self.assertRaises(ValidationError):
            Page(name="Порожня")

    def test_discord_limits(self) -> None:
        with self.assertRaises(ValidationError):
            Page(name="P", description="x" * 4097)
        with self.assertRaises(ValidationError):
            Page(name="P", fields=[{"name": "n", "value": "v"}] * 26)
        with self.assertRaises(ValidationError):
            Page(name="P", description="d", links=[{"label": "l", "url": "https://a.b"}] * 6)
        with self.assertRaises(ValidationError):
            Page(name="P", fields=[{"name": "n", "value": "v" * 1025}])

    def test_images_must_be_stable_https(self) -> None:
        with self.assertRaises(ValidationError):
            Page(name="P", image="http://example.com/a.png")
        with self.assertRaises(ValidationError):
            Page(name="P", image="https://media.discordapp.net/attachments/1/2/a.png")

    def test_tab_description_limit(self) -> None:
        with self.assertRaises(ValidationError):
            Section(key="X", label="X", summary="s" * 95, pages=[{"name": "P", "description": "d"}])

    def test_keys_must_be_identifiers(self) -> None:
        with self.assertRaises(ValidationError):
            make_agent(key="Bad Key")

    def test_duplicate_section_keys(self) -> None:
        data = fixture_data()
        data["sections"][1]["key"] = data["sections"][0]["key"]
        with self.assertRaises(ValidationError):
            Agent.model_validate(data)

    def test_pages_label_plural(self) -> None:
        self.assertEqual(
            [pages_label(n) for n in (1, 2, 5, 11, 21, 22)],
            ["1 сторінка", "2 сторінки", "5 сторінок", "11 сторінок", "21 сторінка", "22 сторінки"],
        )


class LoaderTests(unittest.TestCase):
    def test_duplicate_keys_and_terms_across_agents(self) -> None:
        agent = make_agent()
        with self.assertRaises(WikiDataError):
            check_agents([agent, agent])
        other = make_agent(key="Other", name="Інша", aliases=["Тест"], sections=[
            {**fixture_data()["sections"][0], "key": "OtherBasicInfo"}
        ])
        with self.assertRaises(WikiDataError):
            check_agents([agent, other])

    def test_invalid_file_names_the_path(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "broken.json"
            path.write_text('{"key": "X"}', encoding="utf-8")
            with self.assertRaises(WikiDataError) as context:
                load_agents(Path(directory))
            self.assertIn("broken.json", str(context.exception))

    def test_repository_content_loads(self) -> None:
        # Every committed data file must be valid (the directory may be empty).
        load_agents()


if __name__ == "__main__":
    unittest.main()
