"""Loading agent data files (`wiki/content/agents/*.json`)."""

from collections.abc import Iterable
from pathlib import Path

from pydantic import ValidationError

from wiki.models import Agent

CONTENT_DIR = Path(__file__).resolve().parent / "content"
AGENTS_DIR = CONTENT_DIR / "agents"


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
