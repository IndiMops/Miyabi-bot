# Configuration

[← Back to contents](README.md)

Configuration consists of two parts:

- `.env` — secrets and the local run mode;
- [`config.json`](../config.json) — public bot and embed settings.

Both files are read when modules are imported. Restart the bot process after
any change.

## Environment variables

| Variable | Required | Default | Purpose |
|---|---:|---|---|
| `DISCORD_BOT_TOKEN` | yes | none | Secret Discord Bot token. Without it `Config.require_token()` aborts startup with an error. |
| `DEBUG` | no | `False` | Console log level and control over loading disabled cog folders. |
| `SYNC_COMMANDS` | no | `True` | Sync slash commands with Discord on startup. With `False` the bot only fetches the existing registrations to learn command IDs; new or changed commands do not appear until a start with `True`. |
| `BOT_VERSION` | no | empty | Build version `<version>+<commit>`, set by the Docker image build. The presence status shows only the part before `+`; without it, `bot.version`. See [Docker → Version](docker.md#version). |
| `WIKI_DATABASE` | no | empty | SQLite file of the wiki content (plan block D). When set, the bot reads `/characters` from it and reloads within a minute after every change; when empty, the bot shows the JSON content bundled with it. `python -m wiki.storage` uses `data/wiki.sqlite3` when it is empty. See [Docker → Wiki database](docker.md#wiki-database). |
| `ADMIN_BASE_URL` | for the admin panel | `http://localhost:8080` | Public address of the admin panel, e.g. `https://admin.miyabi-bot.app`; plain `http` only for localhost. The Discord redirect URL is this plus `/auth/callback`. See [Admin panel](admin.md). |
| `DISCORD_CLIENT_SECRET` | for the admin panel | none | OAuth2 client secret of the bot's Discord application (sign-in to the admin panel). Never commit it. |
| `DISCORD_CLIENT_ID` | no | `bot.application_id` | OAuth2 client ID, if it differs from `config.json → bot.application_id`. |
| `ADMIN_SESSION_SECRET` | for the admin panel | none | Key that signs the admin session cookie; at least 32 characters. Changing it signs everyone out. |
| `WIKI_CONTENT_STATE` | no | `published` | What the bot shows from the wiki database: `published` (the stable bot) or `draft` (the beta bot, to check changes before publishing). |
| `STATUS_HEARTBEAT_URL`, `STATUS_HEARTBEAT_SECRET`, and other `STATUS_*` | no | disabled | Heartbeat to the status service. See [Status monitoring](status-monitoring.md). |

A template without secrets is [`.env.example`](../.env.example).

`DEBUG` is true only when the value equals `true`, case-insensitively. The
values `1`, `yes`, or `on` mean `False` in the current implementation.

`SYNC_COMMANDS` is parsed the same way: only `true` enables it.

With `DEBUG=False`, the folders in `bot.disabled_cogs_folder` are skipped.
With `DEBUG=True` this list is ignored, so dev modules are loaded too.

> At the time the documentation was written, the local environment was set to
> debug mode. Before a normal or public run, explicitly set `DEBUG=False`,
> because dev commands are not restricted to the bot owner.

## `config.json` fields

### `bot`

| Field | Format | Where it is used |
|---|---|---|
| `name` | string | Name in `/info`. |
| `prefix` | string | Passed to `commands.Bot`. There are no prefix commands right now, so the field is effectively unused. |
| `version` | string | Canonical release version; shown in `/info` and in the presence status when `BOT_VERSION` is not set. |
| `last_update` | Unix timestamp in seconds | Relative update time in `/info`. |
| `nav_menu_timeout` | number, seconds | Timeout of select menus and pagination (`TimeoutView`), counted from the last click. After it the components are disabled. Keep it below 900 (15 minutes): that is how long Discord keeps the interaction token used to disable them. |
| `color.default` | `#RRGGBB` | Main embed color. |
| `color.error` | `#RRGGBB` | Error color; barely used right now. |
| `color.info` | `#RRGGBB` | Info color; barely used right now. |
| `color.warn` | `#RRGGBB` | Placeholder embeds in the `/characters` tree (e.g. elements without agents yet). |
| `color.attribute_colors.*` | `#RRGGBB` | Per-element colors (`physical`, `fire`, `ice`, `electric`, `ether`). Reserved: the current code does not read them yet. |
| `assets.avatar` | URL | Thumbnail/footer icon in responses. |
| `assets.banner` | URL | Banner in `/info`. |
| `assets.fallback_avatar` | local path | Reserved, but the current code does not apply a fallback. |
| `assets.fallback_banner` | local path | Reserved, but the current code does not apply a fallback. |
| `urls.support_server` | URL | Support server link in `/info`. |
| `urls.github` | URL | Repository: the `/info` link, release links, and the source of `/changelog`. |
| `urls.website`, `urls.docs`, `urls.status_page`, `urls.topgg`, `urls.developer_website` | URL | Targets of the `/info` buttons for the bot's services (placeholders until they exist). |
| `info_links` | list | `/info` buttons: `label`, `url_key` (a key of `urls`), `emoji`, `available`. With `available: false` the button is disabled and marked «скоро»; set it to `true` once the service is live. At most 25 buttons. |
| `disabled_cogs_folder` | list of strings | Names of folders inside `cogs/` that are skipped with `DEBUG=False`. |

### `dev`

| Field | Format | Where it is used |
|---|---|---|
| `name` | string | Developer name in embeds. |
| `id` | numeric string | Converted to `int` and passed as the bot's `owner_id`. |
| `emoji` | Discord emoji markup | Developer icon in `/info`. |
| `website` | URL | Link in the help footer. |

`owner_id` only tells `discord.py` who the owner is. It does **not** restrict
commands automatically: a command needs its own owner/permission check for
that.

## Command IDs

Clickable mentions like `</help:ID>` need the command's Discord ID. The bot
gets the IDs from Discord on startup (the result of `tree.sync()`, or a single
`tree.fetch_commands()` with `SYNC_COMMANDS=False`) and keeps them in memory
in `utils/commands.py`; nothing is stored in `config.json`.

```python
from utils.commands import get_command

get_command("help").name()     # "help"
get_command("help").id()       # Discord ID, or None if not registered
get_command("help").mention()  # "</help:ID>", or plain `/help` text
```

An unknown command falls back to plain text and logs a warning once per name.
Embeds that contain mentions must therefore be built at response time, not at
import time, when the registry is still empty.

## Important properties

- `config.json` must stay valid UTF-8 JSON without comments.
- Colors must be valid HEX strings.
- `dev.id` must contain digits only.
- A name in `disabled_cogs_folder` is compared against folder names in the
  module path, not against an individual Python file name.
- Secrets must not be moved from `.env` into `config.json`.
- If the JSON cannot be read, the helper returns an empty object, but the next
  access such as `Config.PUBLIC.bot` will still break the import.

## Why run from the root

[`utils/config.py`](../utils/config.py) looks up `.env` and `config.json`
relative to the project root. Meanwhile [`utils/logger.py`](../utils/logger.py)
creates `logs/` and opens log files relative to the current working
directory. Running from the root guarantees a predictable log location.
