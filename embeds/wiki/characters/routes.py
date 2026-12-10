"""Navigation routes and aliases for direct character lookup."""

import unicodedata
from collections.abc import Sequence
from dataclasses import dataclass

DISCORD_CHOICE_LIMIT = 25


@dataclass(frozen=True, slots=True)
class AgentRoute:
    """A stable character key and its position in the navigation tree."""

    key: str
    display_name: str
    category_key: str
    aliases: tuple[str, ...] = ()

    @property
    def history(self) -> list[str]:
        return ["Main", self.category_key, self.key]

    @property
    def search_terms(self) -> tuple[str, ...]:
        return (self.key, self.display_name, *self.aliases)


def normalize_agent_query(value: str) -> str:
    """Normalize user input for case-insensitive alias matching."""
    normalized = unicodedata.normalize("NFKC", value).casefold()
    return " ".join(normalized.split())


class RouteIndex:
    """Agent routes in menu order with lookup and autocomplete search.

    Built from the current wiki content (see `content.py`); a duplicate search
    term across two agents raises `ValueError`.
    """

    def __init__(self, routes: Sequence[AgentRoute]) -> None:
        self.routes: tuple[AgentRoute, ...] = tuple(routes)
        self._by_term: dict[str, AgentRoute] = {}
        for route in self.routes:
            for term in route.search_terms:
                normalized_term = normalize_agent_query(term)
                existing_route = self._by_term.get(normalized_term)
                if existing_route is not None and existing_route != route:
                    raise ValueError(
                        f"Duplicate agent alias {term!r} for {existing_route.key} and {route.key}"
                    )
                self._by_term[normalized_term] = route

    def find(self, query: str) -> AgentRoute | None:
        """Find a route by internal key, display name, or exact alias."""
        return self._by_term.get(normalize_agent_query(query))

    def search(self, query: str, *, limit: int = DISCORD_CHOICE_LIMIT) -> list[AgentRoute]:
        """Return unique autocomplete matches, prioritizing exact/prefix hits."""
        if limit <= 0:
            return []

        normalized_query = normalize_agent_query(query)
        if not normalized_query:
            return list(self.routes[:limit])

        matches: list[tuple[int, str, AgentRoute]] = []
        for route in self.routes:
            terms = tuple(normalize_agent_query(term) for term in route.search_terms)
            if normalized_query in terms:
                score = 0
            elif any(term.startswith(normalized_query) for term in terms):
                score = 1
            elif any(normalized_query in term for term in terms):
                score = 2
            else:
                continue
            matches.append((score, route.display_name.casefold(), route))

        matches.sort(key=lambda match: (match[0], match[1]))
        return [route for _, _, route in matches[:limit]]
