"""Export the code-defined /characters agents to wiki data files (plan task C4).

Reads the agent packages in embeds/wiki/characters/agents/ through the built
embeds (the menu, the routes and each package's SECTIONS) and writes one
`wiki/content/agents/<key>.json` per agent. The result is verified by
rebuilding every page with `wiki.builder` and comparing it to the original
embed, so the migration cannot silently lose content.

Usage (from the repository root):
    python scripts/export_wiki_agents.py            # check only
    python scripts/export_wiki_agents.py --write    # check and write the files
"""

import argparse
import importlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from embeds.wiki.characters.menu import AGENT_EMBEDS, CharactersMainEmbeds
from embeds.wiki.characters.routes import AGENT_ROUTES
from utils.config import Config
from wiki.builder import AgentMenu
from wiki.loader import AGENTS_DIR, check_agents
from wiki.models import Agent

CATEGORY_ATTRIBUTES = {
    "PhysicalCharacters": "physical",
    "FireCharacters": "fire",
    "IceCharacters": "ice",
    "ElectricCharacters": "electric",
    "EtherCharacters": "ether",
    "WindCharacters": "wind",
    "LumifluxCharacters": "lumiflux",
}
_NUMBER = re.compile(r" — \d+/\d+$")


def _package(embed_cls) -> object:
    return importlib.import_module(embed_cls.__module__)


def _page_name(title: str, label: str, count: int) -> str:
    prefix = f"{label}: "
    if not title.startswith(prefix):
        raise ValueError(f"Unexpected page title {title!r} for section {label!r}")
    name = title[len(prefix):]
    return _NUMBER.sub("", name) if count > 1 else name


def _page(embed, label: str, count: int) -> dict:
    data: dict = {"name": _page_name(embed.title, label, count)}
    if embed.description:
        data["description"] = embed.description
    if embed.fields:
        data["fields"] = [
            {"name": f.name, "value": f.value, **({"inline": True} if f.inline else {})}
            for f in embed.fields
        ]
    if embed.image and embed.image.url:
        data["image"] = embed.image.url
    links = getattr(embed, "links", ())
    if links:
        data["links"] = [{"label": label_, "url": url} for label_, url in links]
    return data


def _hex(colour) -> str:
    return f"#{colour.value:06X}"


def _list_entry(category: str, key: str) -> tuple[str, str, str | None]:
    """Label, summary and emoji of an agent in its attribute's list page."""
    child = next(c for c in CharactersMainEmbeds.get_children(category) if c["value"] == key)
    label, emoji = child["label"], child.get("emoji")
    page = CharactersMainEmbeds.get_embed(category)
    candidates = [f for f in page.fields if f.name.endswith(label) or label in f.name]
    if len(candidates) != 1:
        raise ValueError(f"Cannot find the list field of {key} in {category}")
    return label, candidates[0].value, emoji


def export_agent(route) -> dict:
    embed_cls = AGENT_EMBEDS[route.key]
    package = _package(embed_cls)
    first = package.SECTIONS[0].pages[0]
    attribute = CATEGORY_ATTRIBUTES[route.category_key]
    colour = _hex(first.colour)
    attribute_colour = "#" + Config.PUBLIC.bot.color.attribute_colors[attribute].lstrip("#").upper()
    list_label, list_summary, list_emoji = _list_entry(route.category_key, route.key)

    data: dict = {
        "key": route.key,
        "name": route.display_name,
        "attribute": attribute,
        "aliases": list(route.aliases),
    }
    if colour != attribute_colour:
        data["color"] = colour
    data["author_name"] = first.author.name
    for key, value in (
        ("author_icon_url", first.author.icon_url),
        ("thumbnail_url", first.thumbnail.url if first.thumbnail else None),
        ("wiki_url", first.author.url),
    ):
        if value:
            data[key] = value
    data["list_label"] = list_label
    data["list_summary"] = list_summary
    if list_emoji:
        data["list_emoji"] = list_emoji
    data["placeholder"] = embed_cls.get_placeholder("Main", "Оберіть розділ персонажа...")
    data["sections"] = [
        {
            "key": section.key,
            "label": section.label,
            "summary": section.summary,
            "pages": [_page(page, section.label, len(section.pages)) for page in section.pages],
        }
        for section in package.SECTIONS
    ]
    return data


def _comparable(embed) -> dict:
    data = embed.to_dict()
    data["links"] = list(getattr(embed, "links", ()))
    return data


def verify(route, agent: Agent) -> None:
    """Every rebuilt page must equal the original embed."""
    embed_cls = AGENT_EMBEDS[route.key]
    menu = AgentMenu(agent)
    for section in _package(embed_cls).SECTIONS:
        rebuilt = menu.get_pages(section.key)
        if len(rebuilt) != len(section.pages):
            raise AssertionError(f"{section.key}: page count differs")
        for old, new in zip(section.pages, rebuilt):
            if _comparable(old) != _comparable(new):
                raise AssertionError(f"{section.key}: page {old.title!r} differs")
    if menu.get_children("Main") != embed_cls.get_children("Main"):
        raise AssertionError(f"{route.key}: section tabs differ")


def export_all() -> dict[str, dict]:
    exported = {}
    for route in AGENT_ROUTES:
        data = export_agent(route)
        agent = Agent.model_validate(data)
        verify(route, agent)
        exported[route.key] = data
    check_agents(Agent.model_validate(data) for data in exported.values())
    return exported


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--write", action="store_true", help="write wiki/content/agents/*.json")
    args = parser.parse_args()

    exported = export_all()
    print(f"Verified {len(exported)} agents: {', '.join(exported)}")
    if args.write:
        AGENTS_DIR.mkdir(parents=True, exist_ok=True)
        for key, data in exported.items():
            path = AGENTS_DIR / f"{key.lower()}.json"
            path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(f"Wrote {path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
