"""Loading agent data files (`wiki/content/agents/*.json`)."""

import functools
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

from pydantic import TypeAdapter, ValidationError

from wiki.models import Agent, Attribute

CONTENT_DIR = Path(__file__).resolve().parent / "content"
AGENTS_DIR = CONTENT_DIR / "agents"
ATTRIBUTES_FILE = CONTENT_DIR / "attributes.json"

_ATTRIBUTES = TypeAdapter(list[Attribute])


class WikiDataError(ValueError):
    """A wiki data file is missing, malformed, or inconsistent with the others."""


def load_agent(path: Path) -> Agent:
    try:
        return Agent.model_validate_json(path.read_text(encoding="utf-8"))
    except OSError as error:
        raise WikiDataError(f"{path}: cannot read ({error})") from error
    except ValidationError as error:
        raise WikiDataError(f"{path}: invalid agent data\n{error}") from error


def check_agents(agents: Iterable[Agent]) -> list[Agent]:
    """Agent keys, section keys and search terms must be unique across agents."""
    agents = list(agents)
    seen_keys: dict[str, str] = {}
    seen_terms: dict[str, str] = {}
    for agent in agents:
        for key in (agent.key, *(section.key for section in agent.sections)):
            if key in seen_keys:
                raise WikiDataError(f"Key {key!r} of {agent.key} is already used by {seen_keys[key]}")
            seen_keys[key] = agent.key
        for term in {agent.key, agent.name, *agent.aliases}:
            normalized = " ".join(term.casefold().split())
            owner = seen_terms.get(normalized)
            if owner is not None and owner != agent.key:
                raise WikiDataError(f"Search term {term!r} of {agent.key} is already used by {owner}")
            seen_terms[normalized] = agent.key
    return agents


def load_agents(directory: Path = AGENTS_DIR) -> list[Agent]:
    """All agents, ordered by file name."""
    paths = sorted(directory.glob("*.json"))
    return check_agents(load_agent(path) for path in paths)


def load_attributes(path: Path = ATTRIBUTES_FILE) -> list[Attribute]:
    """Attributes in menu order; keys must be unique."""
    try:
        attributes = _ATTRIBUTES.validate_json(path.read_text(encoding="utf-8"))
    except OSError as error:
        raise WikiDataError(f"{path}: cannot read ({error})") from error
    except ValidationError as error:
        raise WikiDataError(f"{path}: invalid attribute data\n{error}") from error
    keys = [attribute.key for attribute in attributes]
    duplicates = sorted({key for key in keys if keys.count(key) > 1})
    if duplicates:
        raise WikiDataError(f"{path}: duplicate attribute keys {duplicates}")
    return attributes


@dataclass(frozen=True)
class WikiContent:
    attributes: tuple[Attribute, ...]
    agents: tuple[Agent, ...]

    def agents_of(self, attribute: Attribute) -> list[Agent]:
        return [agent for agent in self.agents if agent.attribute == attribute.key]


def check_content(attributes: list[Attribute], agents: list[Agent]) -> WikiContent:
    """All consistency checks across attributes and agents.

    Agent and section keys and search terms are unique (`check_agents`),
    every agent's attribute exists, and no key clashes with a menu node.
    """
    agents = check_agents(agents)
    known = {attribute.key for attribute in attributes}
    for agent in agents:
        if agent.attribute not in known:
            raise WikiDataError(f"Agent {agent.key}: unknown attribute {agent.attribute!r}")
    node_keys = {attribute.node_key for attribute in attributes} | {"Main"}
    for agent in agents:
        for key in (agent.key, *(section.key for section in agent.sections)):
            if key in node_keys:
                raise WikiDataError(f"Agent {agent.key}: key {key!r} clashes with a menu node")
    return WikiContent(tuple(attributes), tuple(agents))


def read_content(directory: Path = CONTENT_DIR) -> WikiContent:
    """Content from a directory laid out like `wiki/content/` (not cached)."""
    return check_content(
        load_attributes(directory / ATTRIBUTES_FILE.name),
        load_agents(directory / AGENTS_DIR.name),
    )


@functools.cache
def load_content() -> WikiContent:
    """The wiki content shipped with the bot (read once per process)."""
    return read_content()
