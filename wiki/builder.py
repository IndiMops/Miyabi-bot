"""Building Discord embeds and navigation from wiki data (plan task C2).

`AgentMenu` exposes one agent through the navigation contract of
`views/nav.py` (`get_embed`, `get_children`, `get_pages`, `get_placeholder`):
`Main` is the agent page (its first section) and every section key is a node
with paginated pages. Embeds are built once per agent and are shared, so copy
an embed before changing it for one user.
"""

import discord

from embeds.general import LinkedEmbed, add_default_footer
from utils.config import Config
from utils.misc import hex_to_color
from wiki.models import Agent, Section

MAIN = "Main"


def agent_color(agent: Agent) -> discord.Colour:
    """The agent's own color, otherwise its attribute color from config.json."""
    if agent.color:
        return hex_to_color(agent.color)
    return hex_to_color(Config.PUBLIC.bot.color.attribute_colors[agent.attribute])


def build_page(agent: Agent, section: Section, index: int) -> LinkedEmbed:
    """The page at 1-based `index` of `section`, with author, thumbnail and footer."""
    page = section.pages[index - 1]
    embed = LinkedEmbed(
        title=section.title(index),
        description=page.description,
        color=agent_color(agent),
        links=[(link.label, link.url) for link in page.links],
    )
    for field in page.fields:
        embed.add_field(name=field.name, value=field.value, inline=field.inline)
    if page.image:
        embed.set_image(url=page.image)
    embed.set_author(name=agent.author_name, icon_url=agent.author_icon_url, url=agent.wiki_url)
    if agent.thumbnail_url:
        embed.set_thumbnail(url=agent.thumbnail_url)
    add_default_footer(embed)
    return embed


def build_section_pages(agent: Agent, section: Section) -> list[LinkedEmbed]:
    return [build_page(agent, section, index) for index in range(1, len(section.pages) + 1)]


def section_tab(section: Section) -> dict[str, str]:
    """Select option of a section; the page count is always the real one."""
    return {
        "label": section.label,
        "value": section.key,
        "description": section.tab_description,
    }


class AgentMenu:
    """One agent as a navigation node tree (see the module docstring)."""

    def __init__(self, agent: Agent) -> None:
        self.agent = agent
        self.tabs = [section_tab(section) for section in agent.sections]
        self._pages: dict[str, list[LinkedEmbed]] = {
            section.key: build_section_pages(agent, section) for section in agent.sections
        }
        # Entering the agent opens its first section with all tabs available.
        self._pages[MAIN] = self._pages[agent.sections[0].key]

    @property
    def node_keys(self) -> list[str]:
        """Section keys (the agent's own key maps to `Main`)."""
        return [section.key for section in self.agent.sections]

    def get_embed(self, key: str) -> discord.Embed:
        return self._pages[key][0]

    def get_children(self, key: str) -> list[dict[str, str]]:
        return self.tabs if key == MAIN else []

    def get_pages(self, key: str) -> list[LinkedEmbed] | None:
        return self._pages.get(key)

    def get_placeholder(self, key: str, fallback: str) -> str:
        return self.agent.placeholder if key == MAIN else fallback


def build_route(agent: Agent, category_key: str):
    """The /characters route of an agent (direct jump and autocomplete)."""
    from embeds.wiki.characters.routes import AgentRoute

    return AgentRoute(
        key=agent.key,
        display_name=agent.name,
        category_key=category_key,
        aliases=tuple(agent.aliases),
    )
