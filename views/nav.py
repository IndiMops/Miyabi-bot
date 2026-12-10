import math
from typing import Any, Dict, List, Optional, Type

import discord
from discord.ui import Select, View

from views.pagination import PaginationView, TimeoutView

MAX_SELECT_OPTIONS = 25
BACK_OPTION_VALUE = "BACK"
BACK_OPTION_LABEL = "Назад"
# Values of shortcut options (see `get_shortcuts`): prefix + index.
SHORTCUT_OPTION_PREFIX = "SHORTCUT:"
# Row of Back/shortcut buttons for menus that opt in with
# `NAV_CONTROLS_AS_BUTTONS = True`: above the link buttons (LINK_BUTTON_ROW = 4);
# pagination uses row 0 and the select the next free row.
NAV_BUTTON_ROW = 3


def _get_visible_children(
    history: List[str],
    embed_cls: Type[Any],
) -> tuple[List[Any], bool, str]:
    """Keep a parent's tabs visible while browsing their paginated sections."""
    current = history[-1]
    children = embed_cls.get_children(current)

    if children or len(history) <= 1 or not embed_cls.get_pages(current):
        return children, False, current

    parent_children = embed_cls.get_children(history[-2])
    sibling_values = {
        child.get("value") if isinstance(child, dict) else child[1]
        for child in parent_children
        if isinstance(child, (dict, tuple))
    }
    shows_sibling_tabs = current in sibling_values
    menu_key = history[-2] if shows_sibling_tabs else current
    return parent_children, shows_sibling_tabs, menu_key


def _get_level_placeholder(
    embed_cls: Type[Any],
    key: str,
    fallback: str,
) -> str:
    """Resolve an optional placeholder declared beside a level's children."""
    get_placeholder = getattr(embed_cls, "get_placeholder", None)
    if get_placeholder is None:
        return fallback
    return get_placeholder(key, fallback)


def _get_shortcuts(embed_cls: Type[Any], history: List[str]) -> List[Dict[str, Any]]:
    """Optional extra jumps of a level, shown as options after `Back`:
    `get_shortcuts(history)` returns dicts with `label`, `history` (the target
    path) and an optional `emoji`."""
    get_shortcuts = getattr(embed_cls, "get_shortcuts", None)
    if get_shortcuts is None:
        return []
    return list(get_shortcuts(history))


def _controls_as_buttons(embed_cls: Type[Any]) -> bool:
    """By default Back and shortcuts are select options. A menu class can set
    `NAV_CONTROLS_AS_BUTTONS = True` to show them as buttons instead (only
    levels built through `build_navigation_level`)."""
    return bool(getattr(embed_cls, "NAV_CONTROLS_AS_BUTTONS", False))


def _back_history(history: List[str], shows_sibling_tabs: bool) -> List[str]:
    """Where Back leads. A sibling tab is a peer of its parent's own page (an
    agent's sections all belong to the agent), so Back leaves the parent too
    instead of returning to its first tab."""
    return history[:-2] if shows_sibling_tabs else history[:-1]


def _options_page_size(history: List[str], embed_cls: Type[Any]) -> int:
    """Child options per select page after reserving Back and shortcuts."""
    if _controls_as_buttons(embed_cls):
        return MAX_SELECT_OPTIONS
    reserved = int(len(history) > 1) + len(_get_shortcuts(embed_cls, history))
    return MAX_SELECT_OPTIONS - reserved


class NavSelect(Select):
    def __init__(
        self,
        history: List[str],
        embed_cls: Type[Any],
        placeholder: str = "Select an option...",
        *,
        option_page: int = 0,
        page_state: Optional[Dict[str, int]] = None,
    ):
        self.history = history.copy()
        self.embed_cls = embed_cls
        self._placeholder = placeholder
        self.page_state = page_state if page_state is not None else {}

        current = self.history[-1]
        children, self._shows_sibling_tabs, menu_key = _get_visible_children(
            self.history,
            embed_cls,
        )
        self._placeholder = _get_level_placeholder(
            embed_cls,
            menu_key,
            placeholder,
        )
        page_size = _options_page_size(self.history, embed_cls)
        page_count = max(1, math.ceil(len(children) / page_size))
        self._option_page = max(0, min(option_page, page_count - 1))

        start = self._option_page * page_size
        visible_children = children[start:start + page_size]

        options = []
        for child in visible_children:
            if isinstance(child, dict):
                options.append(discord.SelectOption(
                    label=child['label'],
                    value=child['value'],
                    description=child.get('description'),
                    emoji=child.get('emoji'),
                ))
            elif isinstance(child, tuple):
                if len(child) == 3:
                    options.append(discord.SelectOption(label=child[0], value=child[1], emoji=child[2]))
                elif len(child) == 2:
                    options.append(discord.SelectOption(label=child[0], value=child[1]))
            else:
                options.append(discord.SelectOption(label=child, value=child))

        self._shortcuts: Dict[str, List[str]] = {}
        controls_in_select = not _controls_as_buttons(embed_cls)
        if controls_in_select and len(self.history) > 1:
            options.append(discord.SelectOption(
                label=BACK_OPTION_LABEL,
                value=BACK_OPTION_VALUE,
            ))

        shortcuts = _get_shortcuts(embed_cls, self.history) if controls_in_select else []
        for index, shortcut in enumerate(shortcuts):
            value = f"{SHORTCUT_OPTION_PREFIX}{index}"
            self._shortcuts[value] = list(shortcut["history"])
            options.append(discord.SelectOption(
                label=shortcut["label"],
                value=value,
                emoji=shortcut.get("emoji"),
            ))

        super().__init__(placeholder=self._placeholder,
                        min_values=1, max_values=1, options=options)

    async def callback(self, interaction: discord.Interaction):
        choice = self.values[0]

        if choice == BACK_OPTION_VALUE:
            self.history = _back_history(self.history, self._shows_sibling_tabs)
            await self._show_level(interaction)
            return

        if choice in self._shortcuts:
            self.history = self._shortcuts[choice].copy()
            await self._show_level(interaction)
            return

        if self._shows_sibling_tabs:
            self.history[-1] = choice
        else:
            self.history.append(choice)
        await self._show_level(interaction)

    async def _show_level(self, interaction: discord.Interaction):
        embed, view = build_navigation_level(
            self.history,
            self.embed_cls,
            self._placeholder,
            self.page_state,
        )
        view.bind_to_interaction(interaction)
        if self.view is not None:
            self.view.stop()
        await interaction.response.edit_message(embed=embed, view=view)


class NavJumpButton(discord.ui.Button):
    """Back or a shortcut shown as a button (`NAV_CONTROLS_AS_BUTTONS`)."""

    def __init__(
        self,
        label: str,
        target_history: List[str],
        embed_cls: Type[Any],
        placeholder: str,
        page_state: Dict[str, int],
        *,
        emoji: Optional[str] = None,
    ):
        super().__init__(
            label=label,
            emoji=emoji,
            style=discord.ButtonStyle.secondary,
            row=NAV_BUTTON_ROW,
        )
        self.target_history = list(target_history)
        self.embed_cls = embed_cls
        self._placeholder = placeholder
        self.page_state = page_state

    async def callback(self, interaction: discord.Interaction):
        embed, view = build_navigation_level(
            self.target_history.copy(),
            self.embed_cls,
            self._placeholder,
            self.page_state,
        )
        view.bind_to_interaction(interaction)
        if self.view is not None:
            self.view.stop()
        await interaction.response.edit_message(embed=embed, view=view)


def _add_nav_buttons(
    view: View,
    history: List[str],
    embed_cls: Type[Any],
    placeholder: str,
    page_state: Dict[str, int],
) -> None:
    if not _controls_as_buttons(embed_cls) or len(history) <= 1:
        return
    _, shows_sibling_tabs, _ = _get_visible_children(history, embed_cls)
    view.add_item(NavJumpButton(
        BACK_OPTION_LABEL,
        _back_history(history, shows_sibling_tabs),
        embed_cls,
        placeholder,
        page_state,
    ))
    for shortcut in _get_shortcuts(embed_cls, history):
        view.add_item(NavJumpButton(
            shortcut["label"],
            shortcut["history"],
            embed_cls,
            placeholder,
            page_state,
            emoji=shortcut.get("emoji"),
        ))


class NavView(TimeoutView):
    def __init__(
        self,
        history: List[str],
        embed_cls: Type[Any],
        placeholder: str = "Select an option...",
        timeout: Optional[float] = None,
        *,
        page_state: Optional[Dict[str, int]] = None,
    ):
        super().__init__(timeout=timeout)
        self.page_state = page_state if page_state is not None else {}
        current = history[-1]
        option_page = self.page_state.get(current, 0)
        self.add_item(NavSelect(
            history,
            embed_cls,
            placeholder,
            option_page=option_page,
            page_state=self.page_state,
        ))

def build_navigation_level(
    history: List[str],
    embed_cls: Type[Any],
    placeholder: str,
    page_state: Dict[str, int],
) -> tuple[discord.Embed, View]:
    current = history[-1]
    children, _, _ = _get_visible_children(history, embed_cls)
    pages = embed_cls.get_pages(current)
    page_size = _options_page_size(history, embed_cls)

    if pages:
        initial_page = min(page_state.get(current, 0), len(pages) - 1)
        if len(children) > page_size:
            expected_page_count = math.ceil(len(children) / page_size)
            if len(pages) != expected_page_count:
                raise ValueError(
                    f"{current} requires {expected_page_count} embed pages "
                    f"for {len(children)} select options, got {len(pages)}"
                )

            history_snapshot = history.copy()

            def select_menu_factory(page_index: int) -> NavSelect:
                page_state[current] = page_index
                return NavSelect(
                    history_snapshot,
                    embed_cls,
                    placeholder,
                    option_page=page_index,
                    page_state=page_state,
                )

            view = PaginationView(
                pages,
                select_menu_factory=select_menu_factory,
                initial_page=initial_page,
            )
        else:
            view = PaginationView(
                pages,
                NavSelect(
                    history,
                    embed_cls,
                    placeholder,
                    page_state=page_state,
                ),
            )

        _add_nav_buttons(view, history, embed_cls, placeholder, page_state)
        return view.initial, view

    embed = embed_cls.get_embed(current)
    view = NavView(
        history,
        embed_cls,
        placeholder,
        page_state=page_state,
    )
    _add_nav_buttons(view, history, embed_cls, placeholder, page_state)
    view.show_links(embed)
    return embed, view
