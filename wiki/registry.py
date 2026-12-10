"""Navigation registry of /characters built from wiki data (plan task C3).

Replaces the class with `setattr`-attached attributes: every node is a `Node`
in one dictionary, and `NavTree` serves them through the navigation contract
of `views/nav.py` (`get_embed`, `get_children`, `get_pages`,
`get_placeholder`, plus `get_shortcuts`). A new agent needs only a data file.
"""

import datetime
from dataclasses import dataclass, field

import discord

from utils.config import Config
from utils.misc import hex_to_color
from wiki.builder import MAIN, AgentMenu
from wiki.loader import WikiContent
from wiki.models import Agent, Attribute

AGENT_PLACEHOLDER_FALLBACK = "Оберіть розділ персонажа..."
ROOT_SHORTCUT_LABEL = "До стихій"


@dataclass
class Node:
    embed: discord.Embed
    children: list[dict[str, str]] = field(default_factory=list)
    pages: list[discord.Embed] | None = None
    placeholder: str | None = None


def footer(embed: discord.Embed) -> discord.Embed:
    return embed.set_footer(
        text=f"Mops Storage © 2020-{datetime.datetime.now().year} Всі права захищено • {Config.PUBLIC.dev.website}",
        icon_url=Config.PUBLIC.bot.assets.avatar,
    )


def agent_list_name(agent: Agent) -> str:
    title = agent.list_title or agent.list_label
    return f"{agent.list_emoji} {title}" if agent.list_emoji else title


def build_attribute_page(attribute: Attribute, agents: list[Agent]) -> discord.Embed:
    embed = discord.Embed(
        title=attribute.label,
        description=attribute.description,
        color=hex_to_color(Config.PUBLIC.bot.color.default),
    )
    if attribute.thumbnail_url:
        embed.set_thumbnail(url=attribute.thumbnail_url)
    if attribute.image_url:
        embed.set_image(url=attribute.image_url)
    footer(embed)
    if agents:
        embed.add_field(name=attribute.list_heading, value="Оберіть агента в меню нижче.", inline=False)
        for agent in agents:
            embed.add_field(name=agent_list_name(agent), value=agent.list_summary, inline=False)
    else:
        embed.add_field(
            name=attribute.list_heading,
            value="Сторінки агентів цього атрибута з'являться в наступних оновленнях.",
            inline=False,
        )
    return embed


def _option(label: str, value: str, emoji: str | None) -> dict[str, str]:
    option = {"label": label, "value": value}
    if emoji:
        option["emoji"] = emoji
    return option


class NavTree:
    """A navigation tree served from a node registry."""

    # /characters shows Back and the agent shortcuts as buttons (views/nav.py).
    NAV_CONTROLS_AS_BUTTONS = True

    def __init__(self, main: Node, content: WikiContent) -> None:
        self.content = content
        self.nodes: dict[str, Node] = {}
        self._agent_attribute: dict[str, Attribute] = {}

        main.children = [
            _option(attribute.label, attribute.node_key, attribute.emoji)
            for attribute in content.attributes
        ]
        self._add(MAIN, main)

        for attribute in content.attributes:
            agents = content.agents_of(attribute)
            self._add(
                attribute.node_key,
                Node(
                    embed=build_attribute_page(attribute, agents),
                    children=[_option(a.list_label, a.key, a.list_emoji) for a in agents],
                    placeholder=attribute.placeholder,
                ),
            )
            for agent in agents:
                self._add_agent(agent)
                self._agent_attribute[agent.key] = attribute

    def _add(self, key: str, node: Node) -> None:
        if key in self.nodes:
            raise ValueError(f"Duplicate character tree key {key!r}")
        self.nodes[key] = node

    def _add_agent(self, agent: Agent) -> None:
        menu = AgentMenu(agent)
        self._add(
            agent.key,
            Node(
                embed=menu.get_embed(MAIN),
                children=menu.get_children(MAIN),
                pages=menu.get_pages(MAIN),
                placeholder=menu.get_placeholder(MAIN, AGENT_PLACEHOLDER_FALLBACK),
            ),
        )
        for key in menu.node_keys:
            self._add(key, Node(embed=menu.get_embed(key), pages=menu.get_pages(key)))

    # Navigation contract (views/nav.py).
    def get_embed(self, key: str) -> discord.Embed:
        return self.nodes[key].embed

    def get_children(self, key: str) -> list[dict[str, str]]:
        node = self.nodes.get(key)
        return node.children if node else []

    def get_pages(self, key: str) -> list[discord.Embed] | None:
        node = self.nodes.get(key)
        return node.pages if node else None

    def get_placeholder(self, key: str, fallback: str) -> str:
        node = self.nodes.get(key)
        return node.placeholder if node and node.placeholder else fallback

    def get_shortcuts(self, history: list[str]) -> list[dict]:
        """On an agent's pages: back to its attribute list and to the attribute menu."""
        if len(history) < 3 or history[2] not in self._agent_attribute:
            return []
        attribute = self._agent_attribute[history[2]]
        return [
            {
                "label": attribute.shortcut_label,
                "history": [MAIN, attribute.node_key],
                "emoji": attribute.emoji,
            },
            {"label": ROOT_SHORTCUT_LABEL, "history": [MAIN]},
        ]

    def attribute_of(self, agent_key: str) -> Attribute:
        return self._agent_attribute[agent_key]
