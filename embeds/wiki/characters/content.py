"""The /characters content currently in use, replaceable while the bot runs.

At import it is the content bundled with the bot (`wiki/content/`). The wiki
sync cog (`cogs/core/wiki_sync.py`) replaces it with the database content when
`WIKI_DATABASE` is set, and again whenever the database changes.

`install` builds the new tree and route index first and swaps them in as one
object only if both succeed, so a broken update never leaves a half-built
menu. Commands take `current_characters()` once per interaction; open menus
keep the tree they were opened with.
"""

from dataclasses import dataclass

from embeds.wiki.characters.menu import build_tree
from embeds.wiki.characters.routes import AgentRoute, RouteIndex
from wiki.builder import build_route
from wiki.loader import WikiContent, load_content
from wiki.registry import NavTree

BUNDLED_SOURCE = "bundled JSON"


@dataclass(frozen=True)
class CharactersContent:
    content: WikiContent
    tree: NavTree
    routes: RouteIndex
    source: str  # where the content came from, for logs


def build_routes(content: WikiContent) -> tuple[AgentRoute, ...]:
    """Routes of every agent, in attribute menu order."""
    return tuple(
        build_route(agent, attribute.node_key)
        for attribute in content.attributes
        for agent in content.agents_of(attribute)
    )


def build_characters(content: WikiContent, source: str) -> CharactersContent:
    return CharactersContent(
        content=content,
        tree=build_tree(content),
        routes=RouteIndex(build_routes(content)),
        source=source,
    )


_current = build_characters(load_content(), BUNDLED_SOURCE)


def current_characters() -> CharactersContent:
    return _current


def install_characters(content: WikiContent, source: str) -> CharactersContent:
    """Build and switch to new content; on any error the current content stays."""
    global _current
    candidate = build_characters(content, source)
    _current = candidate
    return candidate
