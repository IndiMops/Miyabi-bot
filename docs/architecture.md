# Architecture

[← Back to contents](README.md)

The project is a small monolithic Discord bot. There is no database and no
public API. Next to it runs a separate [`status_service`](status-monitoring.md)
process that receives the bot's heartbeats and updates the status message in
Discord.

## Project map

```text
Miyabi-bot/
├── bot.py                    # entry point and composition root
├── config.json               # public configuration
├── requirements.txt          # runtime dependencies
├── cogs/
│   ├── core/                 # error handler, status heartbeat, wiki sync (no commands)
│   ├── information/          # /help and /info
│   ├── wiki/                 # /characters
│   └── dev/                  # test commands
├── embeds/                   # presentation, grouped by domain
│   ├── information/          # embeds for /help
│   ├── dev/                  # demo deep-menu
│   └── wiki/
│       └── characters/
│           ├── content.py    # the content in use (tree + routes), swapped on reload
│           ├── menu.py       # main page + the tree built from wiki data
│           └── routes.py     # AgentRoute, aliases, search (routes from data)
├── wiki/                     # wiki content as data (plan block C)
│   ├── models.py             # Pydantic Agent/Section/Page/Field, Attribute
│   ├── loader.py             # loads and cross-checks wiki/content/
│   ├── builder.py            # data -> page embeds, tabs, AgentRoute
│   ├── registry.py           # NavTree: node registry of /characters
│   ├── storage/              # SQLite database of the content (plan block D)
│   │   ├── schema.py         # SQLModel tables (normalized, draft/published)
│   │   ├── repository.py     # database <-> data models, publish, history
│   │   ├── migrations/       # Alembic migrations (shipped in the image)
│   │   └── __main__.py       # CLI: upgrade, import, export, backup, status
│   └── content/
│       ├── attributes.json   # attribute branches in menu order
│       └── agents/*.json     # one file per agent (rules: docs/agent-template.md)
├── views/
│   ├── nav.py                # nested select menus
│   └── pagination.py         # button pagination
├── utils/
│   ├── commands.py           # command registry: IDs and </name:ID> mentions
│   ├── config.py             # .env + config.json
│   ├── logger.py             # Loguru and standard logging
│   ├── heartbeat.py          # heartbeat payload and delivery
│   └── misc.py               # JSON, colors, version
├── admin/                    # wiki admin panel (FastAPI, plan block D; docs/admin.md)
│   ├── main.py               # app factory: sessions, security headers, routes
│   ├── auth.py               # Discord OAuth2 sign-in
│   ├── security.py           # session user, roles, CSRF, rendering
│   ├── pages.py              # overview, first import, access
│   └── templates/, static/   # Jinja2 pages (Ukrainian), CSS
├── status_service/           # separate status monitoring process
├── tests/                    # local unit tests
└── docs/                     # documentation
```

`embeds/` is now an explicit hierarchy of Python packages with `__init__.py`
and controlled exports. The `cogs`, `utils`, and `views` folders remain
implicit namespace packages for now.

## Startup lifecycle

1. When `Config` is imported, `.env` and `config.json` are read.
2. When the logger is imported, `logs/` is created and file handlers are
   attached.
3. A `MiyabiBot` instance is created with the configured intents.
4. `bot.run(Config.require_token())` validates the token and connects to
   Discord.
5. `setup_hook()` recursively discovers every `.py` in `cogs/`.
6. With `DEBUG=False`, the loader skips folders listed in
   `disabled_cogs_folder`.
7. Each module is loaded as an extension through its `async setup(bot)`.
8. `register_commands()` globally syncs all loaded slash commands
   (`SYNC_COMMANDS=False`: only fetches the existing ones) and stores their IDs
   in the command registry (`utils/commands.py`) for `</name:ID>` mentions.
9. The 30-second presence status loop starts.
10. Once ready, the `on_ready` event writes a message to the log.

If any cog raises `ExtensionError`, the loader logs the traceback and re-raises
the error. As a result the whole startup stops — the bot does not keep running
with a partial set of modules.

## Error handling

`cogs/core/errors.py` installs a global `CommandTree.on_error` handler for
all slash commands. Commands do not wrap their body in `try/except`: an
uncaught exception reaches the handler, which logs it (with a traceback for
unexpected errors, a single line for expected ones such as cooldowns or
failed checks) and sends the user an ephemeral message in Ukrainian. It
replies through `followup` when the interaction was already answered.

Errors inside UI components (select menus, buttons) do not go through the
tree handler; they are handled by the view's own `on_error`.

Every 30 seconds the presence status alternates between:

- `/help | v<release version>`, for example `/help | v0.3.0`;
- `<count> servers`.

The status shows `get_release_version`: `BOT_VERSION` without its `+<commit>`
build part, or `bot.version` from `config.json`. It never shows a Git hash.

## Responsibility boundaries

| Layer | Responsibility |
|---|---|
| `bot.py` | Creating the client, intents, loading extensions, sync, and presence. |
| `cogs/` | Incoming Discord commands and response orchestration. |
| `embeds/` | Static Discord embeds and the tree of available content. |
| `views/` | Reusable Discord UI components. |
| `utils/` | Configuration, logging, and small shared helpers. |

All wiki content is currently hardcoded in `embeds/`. The `requests`
dependency is installed, but the current Python code does not use it.

## How to add a slash command

Create a file, for example `cogs/information/example.py`:

```python
import discord
from discord import app_commands
from discord.ext import commands


class ExampleCommand(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(
        name="example",
        description="Short description for Discord.",
    )
    async def example(self, interaction: discord.Interaction):
        await interaction.response.send_message(
            "Example response",
            ephemeral=True,
        )


async def setup(bot: commands.Bot):
    await bot.add_cog(ExampleCommand(bot))
```

After a restart the loader finds the file automatically. Do not put a plain
helper inside `cogs/` as a separate `.py` file unless it is a valid Discord
extension: the loader will try to load every file whose name does not start
with `__`.

To mention the command in an embed as `</example:ID>`, use
`get_command("example").mention()` from `utils/commands.py` when the embed is
built; to list it in `/help`, add a `CommandDoc` to
`embeds/information/help.py` and put it into a category.

## Navigation embed contract

[`NavView`](../views/nav.py) expects a class with three class methods:

| Method | Result |
|---|---|
| `get_embed(key)` | A single `discord.Embed` for the current node. |
| `get_children(key)` | A list of child items, or an empty list. |
| `get_pages(key)` | A list of embeds for pagination, or `None`. |

For the `Main` key the class usually has:

```python
Main = discord.Embed(title="Main")
Main_children = [
    {"label": "Details", "value": "Details", "emoji": "ℹ️"},
]

Details = discord.Embed(title="Details")
Details_children = []
```

The `value` must exactly match the name of the corresponding class attribute.
Children may also be strings or tuples, but dictionaries with explicit `label`
and `value` are easier to read and maintain.

Navigation keeps its history in the view's memory and adds a `Back` option
(labelled «Назад», `BACK_OPTION_LABEL`) after the first level. If a node has
`<Key>_pages`, it switches to [`PaginationView`](../views/pagination.py).

When a paginated leaf is one of its parent's children (an agent's section),
the select keeps showing the parent's tabs and choosing a tab replaces the
current one. `Back` on such a sibling tab leaves the parent as well (for
example, from an agent's «Навички» straight to the attribute's agent list),
because all tabs are peers of the parent's own page.

A menu class may also define `get_shortcuts(history)`: a list of dicts with
`label`, `history` (the target path) and an optional `emoji`. Each becomes a
select option after `Back` (value `SHORTCUT:<index>`) that jumps straight to
that path; they reduce the number of child options per select page.

This is the default for every menu. A menu class can opt out with
`NAV_CONTROLS_AS_BUTTONS = True`: then `Back` and the shortcuts become
`NavJumpButton`s in row 3 (`NAV_BUTTON_ROW`), under the select and above the
link buttons, and the select holds only children (all 25 options). Only
`/characters` (`NavTree` in `wiki/registry.py`) does this, with the shortcuts «До
<attribute> агентів» and «До стихій» on agent pages. Button mode works for
levels built through `build_navigation_level`.

A page can also carry link buttons: build it as a
[`LinkedEmbed`](../embeds/general.py) with `links=[(label, url), ...]` (at most
five). Both views show them in the bottom row for the page that is currently
open (`TimeoutView.show_links`), and they keep working after the timeout,
because opening a link needs no interaction.

Both views time out after `bot.nav_menu_timeout` seconds in `config.json`
(600 by default), counted from the last click. On timeout the view disables
its components. Ephemeral messages can only be edited through an interaction
token (valid for 15 minutes), so `TimeoutView` remembers the latest interaction
it handled (`bind_to_interaction`; every click refreshes it through
`interaction_check`) and edits the message with `edit_original_response`. If
the token has already expired, the failure is only logged as a warning and the
old components stay visible but no longer handle clicks. Old views are also
not restored after a bot restart.

For nested nodes `NavSelect` shows at most 24 children and adds `Back` as the
25th option. If there are more children, `<Key>_pages` must contain the
matching number of embeds. Pagination switches both the embed and the slice of
select options at once, and the page number is preserved when navigating into
an item and returning via `Back`.

## Wiki data (block C)

The `wiki/` package describes wiki content as data instead of code:

- `wiki/models.py` — Pydantic models `Agent` → `Section` → `Page` →
  `Field`/`Link`. They reject unknown keys and check the Discord limits
  (title, description, 25 fields, field sizes, 5 link buttons, select option
  texts) and that images are stable `https` links, so a broken data file fails
  when it is loaded or tested.
- `wiki/loader.py` — loads `wiki/content/agents/*.json` (one file per agent)
  and checks that agent keys, section keys and search terms are unique.
- `wiki/builder.py` — builds the page embeds (full titles with "— i/n",
  author, thumbnail, footer, link buttons), the section tabs and the
  `AgentRoute`; `AgentMenu` exposes one agent through the navigation contract
  above.
- `wiki/registry.py` — `NavTree` keeps every `/characters` node (main page,
  attribute pages, agents, sections) in one dictionary and serves the
  navigation contract, including `get_shortcuts` and
  `NAV_CONTROLS_AS_BUTTONS`. `embeds/wiki/characters/menu.py` defines only the
  main page and builds the tree; `routes.py` defines `AgentRoute` and the
  `RouteIndex` (lookup, autocomplete ranking), built from the same content
  (attribute menu order, then file order) in `content.py`.
- `wiki/content/attributes.json` — the attribute branches (label, emoji,
  description, list heading, placeholder, shortcut label, optional images).

The content is loaded once per process (`load_content`). A new agent is one
data file and a new attribute one entry in `attributes.json`; no code changes.
The seven agents were moved from code to data in plan task C4 with a script
that rebuilt every page and compared it with the original; the whole tree
(57 nodes, routes and shortcuts) was identical.

### Wiki database (block D, in progress)

The admin panel (plan block D) will edit the content in a SQLite database
(`data/wiki.sqlite3`, or `WIKI_DATABASE`); the JSON files in `wiki/content/`
stay as the seed, the fallback for the bot without a database (local runs,
tests) and an exportable backup.

- `wiki/storage/schema.py` — normalized SQLModel tables: `attributes`,
  `agents` → `agent_aliases`, `sections` → `pages` → `page_fields`,
  `page_links`. Every agent and attribute exists in up to two states, each a
  separate tree of rows: `draft` (the working copy the admin panel edits; the
  beta bot will show it) and `published` (what the stable bot shows).
  `revisions` is an append-only log of JSON snapshots (history and rollback);
  `meta` holds the content versions `version.draft` and `version.published`,
  which grow on every change the bots must notice (plan task D8).
- `wiki/storage/repository.py` — `WikiRepository` converts rows to and from
  the Pydantic models. Every write validates the whole agent (Discord limits
  span several rows) and the cross-agent checks of `check_content` first and
  then replaces that agent's rows in one transaction. Saving changes only the
  draft (with optimistic locking through the draft revision); publishing
  copies the draft into the published tree and requires the agent's
  attribute to be published. Bots will load tolerantly: an invalid or
  clashing document is left out and reported, the rest still loads.
- Migrations live in `wiki/storage/migrations/` and run from Python
  (`python -m wiki.storage upgrade`); there is no `alembic.ini`.
- `wiki/storage/files.py` writes content in the canonical JSON form (LF, model
  field order, defaults left out), so exporting unchanged content reproduces
  the committed files byte for byte (`.gitattributes` keeps them LF).

### How the bot reads the database (D3, D8)

- `embeds/wiki/characters/content.py` holds the content in use: the
  `NavTree`, the `RouteIndex` (lookup and autocomplete) and where they came
  from. At import it is the bundled JSON. `install_characters` builds a new
  tree and index first and swaps them in as one object only if both succeed.
  `/characters` takes `current_characters()` once per interaction, so an open
  menu keeps the tree it started with.
- `wiki/storage/source.py` — `DatabaseContentSource` opens the database
  read-only when `WIKI_DATABASE` is set and shows `WIKI_CONTENT_STATE`
  (`published` by default, `draft` for the beta bot). It refuses to load
  (`SourceUnavailable`) when the file is missing, the schema revision is not
  the one the code expects, or there is no content of that state yet.
- `cogs/core/wiki_sync.py` loads the database while the bot starts (before it
  is ready) and then reads the content version every minute; it reloads only
  when the version changed, so a publish in the admin panel reaches the bot
  within a minute. Documents that fail validation are left out and logged;
  if the database is unusable, the bot keeps the content it already shows and
  logs the reason once.
- The planned owner command `/wiki_reload` (D3) is not needed: the minute
  poll covers it, and the `dev` cog folder it was planned for is not loaded in
  production.

## Technical notes

- All current commands are slash commands. The `"."` prefix provides no
  user-facing functionality yet.
- The `message_content` intent is not enabled.
- A global `tree.sync()` runs on every startup.
- `AllowedMentions` forbids mass `@everyone` and role mentions but allows user
  mentions.
- Embed objects are created at class level and reused. Do not mutate a
  retrieved embed for a single user without making a copy.
- The project has no persistent storage: menu history exists only inside a
  specific active view.
