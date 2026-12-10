"""Character command embeds and navigation registry."""

from .content import (
    CharactersContent,
    current_characters,
    install_characters,
)
from .routes import AgentRoute, RouteIndex

__all__ = [
    "AgentRoute",
    "CharactersContent",
    "RouteIndex",
    "current_characters",
    "install_characters",
]
