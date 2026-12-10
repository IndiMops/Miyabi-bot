# Development and Diagnostics

[← Back to contents](README.md)

## Main checks

Install exactly the versions CI uses (pip verifies every package hash):

```powershell
python -m pip install --require-hashes -r requirements.lock -r requirements-dev.lock
```

Run the checks that match the current CI:

```powershell
python -m pip check
python -m compileall -q bot.py cogs embeds utils views wiki admin status_service
python -m ruff check --select E9,F63,F7,F82 .
python -m pytest
```

CI and the lock files target Python 3.11, the supported version. A newer local
interpreter usually works, but a result there does not prove 3.11
compatibility; CI is the reference.

## Dependencies

| File | Edited by | Content |
|---|---|---|
| `requirements.txt` | hand | Direct runtime dependencies with version ranges. |
| `requirements.lock` | generated | Every runtime package (including transitive ones) pinned to an exact version with hashes. |
| `requirements-dev.txt` | hand | Dev/CI tools pinned to exact versions: `pytest`, `ruff`, and `uv`. |
| `requirements-dev.lock` | generated | Dev tools and their dependencies with hashes, constrained to the versions in `requirements.lock`. |

Packages are always installed with **pip**. [`uv`](https://docs.astral.sh/uv/)
is used only to generate the lock files, because it can resolve for
Python 3.11 and for both Linux and Windows (`--universal`) from any machine.
Platform- or version-specific packages (`colorama`, `win32-setctime`,
`audioop-lts`, `typing-extensions`) get environment markers, so one lock file
serves CI, a future Docker image, and local Windows development.

Regenerate the lock files after changing `requirements.txt` or
`requirements-dev.txt` (run from the repository root, with the dev lock
installed):

```powershell
python -m uv pip compile requirements.txt --universal --python-version 3.11 --generate-hashes -o requirements.lock
python -m uv pip compile requirements-dev.txt --constraint requirements.lock --universal --python-version 3.11 --generate-hashes -o requirements-dev.lock
```

uv keeps the versions already pinned in the existing lock file and changes only
what the new requirements need. To deliberately update packages:

```powershell
# one package
python -m uv pip compile requirements.txt --universal --python-version 3.11 --generate-hashes -o requirements.lock --upgrade-package aiohttp
# everything (review the diff carefully)
python -m uv pip compile requirements.txt --universal --python-version 3.11 --generate-hashes -o requirements.lock --upgrade
```

Always regenerate `requirements-dev.lock` after `requirements.lock`, then run
the checks above and commit the `.txt` and `.lock` files together. CI fails
the `Dependencies` job if a lock file does not match its requirements file.

A full `ruff check .` is much stricter than CI and currently reports many style
and modernization issues. Do not auto-fix the whole project together with a
small functional change: it will produce a large unrelated diff.

## What the tests cover

| File | What it checks |
|---|---|
| [`tests/test_core.py`](../tests/test_core.py) | Disabled-folder extension filtering, the missing-token error, color/JSON helpers, `PaginationView` edge cases. |
| [`tests/test_command_registry.py`](../tests/test_command_registry.py) | Command registry lookups (`name()`, `id()`, `mention()`), subcommand mentions, the plain-text fallback with a single warning, `register_commands` with `SYNC_COMMANDS` on/off and a failed fetch. |
| [`tests/test_help.py`](../tests/test_help.py) | Help content consistency (every categorized command is documented, Discord field limits), mention placeholders, overview/category/command embeds, autocomplete without Discord requests, the category select. |
| [`tests/test_views.py`](../tests/test_views.py) | Timeout handling (components disabled through the latest interaction, an expired token only logged), pagination buttons and edge pages, `NavSelect` callbacks (child, `Back`, old view stopped, new view bound), and `page_state` for levels with more than 24 children. |
| [`tests/test_error_handler.py`](../tests/test_error_handler.py) | User messages per error type, reply vs. followup, swallowed HTTP errors, installing and restoring the global `tree.on_error`. |
| [`tests/test_character_routes.py`](../tests/test_character_routes.py) | Agent lookup by key and aliases, case/whitespace normalization, full `Back` history, every route pointing to an embed listed in its category, autocomplete ranking, the 25-result limit and duplicate-alias rejection (on test-only routes), the `agent` parameter with its autocomplete callback, Alice's paginated sections, tabs, and page numbers. |
| [`tests/test_navigation_tree.py`](../tests/test_navigation_tree.py) | Walks the whole `/characters` tree from `Main`: every level builds and its select fits Discord limits, embeds fit the embed limits, `N/M` page numbers and "N сторінок" in tab descriptions match the real page counts, images use stable `https` links (no Discord attachments), and agent routes follow real tree paths. New agents and sections are covered automatically. |
| [`tests/test_wiki_images.py`](../tests/test_wiki_images.py) | No signed Discord attachment links anywhere in `embeds/` source files. |
| [`tests/test_wiki_models.py`](../tests/test_wiki_models.py) | Wiki data models and loader: Discord limits, stable images, unknown keys, duplicate keys and search terms, the Ukrainian page-count plural; every committed data file loads. |
| [`tests/test_wiki_builder.py`](../tests/test_wiki_builder.py) | Building pages from data: numbered titles, author, thumbnail, footer, link buttons, attribute color, the navigation contract of one agent, its route. |
| [`tests/test_wiki_storage.py`](../tests/test_wiki_storage.py) | The wiki database: migrations match the models and downgrade/upgrade, import and export reproduce `wiki/content/` byte for byte, the navigation tree from the database equals the JSON tree, drafts vs published, publishing rules, optimistic locking, rollback on invalid data, history and restore, tolerant loading, backups, the CLI. |
| [`tests/test_admin.py`](../tests/test_admin.py) | The admin panel with a fake Discord: sign-in redirect and `state`, owner/editor/unknown user, roles re-checked per request, CSRF on every POST, access management, first import, security headers, settings validation, the account rules (owner always admin, Discord ID format). |
| [`tests/test_wiki_sync.py`](../tests/test_wiki_sync.py) | The bot side of the wiki database: settings from `WIKI_DATABASE`/`WIKI_CONTENT_STATE`, the read-only source (missing file, foreign schema, empty database, drafts vs published), swapping the content in use only when the new tree and routes build, the sync cog (startup load, reload only on a new version, an unusable database logged once, invalid documents left out). |
| [`tests/test_wiki_registry.py`](../tests/test_wiki_registry.py) | The `/characters` node registry: attributes and agents from data, attribute list pages (also empty ones), agent and section nodes, shortcuts only on agent levels. |
| [`tests/test_info_and_changelog.py`](../tests/test_info_and_changelog.py) | `/info` live stats and link buttons; `/changelog` release parsing, Markdown conversion, embed limits, the release cache and the default release. |
| [`tests/test_status_heartbeat.py`](../tests/test_status_heartbeat.py) | Bot-side heartbeat payload, reporter settings, delivery with retry/backoff, env float parsing. |
| [`tests/test_version_and_logging.py`](../tests/test_version_and_logging.py) | Version order (`BOT_VERSION` → Git → `config.json`), Git queried once, a real process without Git, `standard.log` rotation. |
| [`tests/test_status_service.py`](../tests/test_status_service.py) | State evaluation, payload validation, settings, the state store, the webhook publisher, the status embed, the monitor loop, and the HTTP endpoints. |

Not covered yet:

- the real connection to Discord;
- the real global command sync (only `register_commands` with a fake tree is
  tested);
- slash command callbacks other than the `/help` category select;
- the structure of `config.json`;
- whether external image URLs actually load and custom emoji exist (only the
  URL scheme/host and the emoji markup are checked);
- logging behavior.

## CI

Branch flow: task branch → PR into `dev` → PR from `dev` into `main`.

The [`.github/workflows/ci.yml`](../.github/workflows/ci.yml) workflow runs:

- on a push to any branch except `dev` and `main` (pushes to those run it
  through the publish workflow, see [Image publishing](#image-publishing); tag
  pushes are handled by the release workflow);
- on pull requests into `main` and `dev`;
- manually: **Actions → CI → Run workflow**, then pick a branch;
- from the publish and release workflows (`workflow_call`).

It has four independent jobs on Ubuntu (Python jobs use 3.11). Each one shows
up as a separate check on a PR:

| Job | Steps |
|---|---|
| `Dependencies (install, consistency, lock files)` | hash-checked install of both lock files, `pip check`, lock files up to date |
| `Lint (syntax + Ruff)` | `compileall`, critical Ruff subset (`E9,F63,F7,F82`) |
| `Tests (pytest, Python 3.11)` | `pytest -ra` without `.env` or any secret |
| `Docker image (build + smoke test + compose, not pushed)` | image build, `scripts/docker-smoke-test.sh`, `docker compose config`, status service healthcheck |

The workflow token is read-only (`contents: read`), checkout does not keep
credentials, and all actions are pinned to full commit SHAs with the version
in a comment. A newer PR run cancels the previous run of the same PR; pushes
are never cancelled.

The tests need no Discord token, no network beyond `127.0.0.1`, and no
database. Without `.env`, `Config` falls back to its defaults.

### Image publishing

[`.github/workflows/docker-publish.yml`](../.github/workflows/docker-publish.yml)
("CI and Docker publish") runs on every push to `dev` or `main`, including PR
merges. It first runs the whole CI workflow above as a reusable workflow; the
publish job `needs` it, so a failed or cancelled CI job means no image. The
image is built only once, in the CI `docker` job; after its checks pass, that
job hands the tested image to the publish job as an artifact of the same run,
and the publish job loads it (no rebuild) and pushes
`ghcr.io/indimops/miyabi-bot`:

| Branch | Tags |
|---|---|
| `dev` | `beta`, `sha-<12-character SHA>` |
| `main` | `stable`, `latest`, `sha-<12-character SHA>` |

Only the publish job has `packages: write`; the CI jobs keep `contents: read`.
Pull requests run `ci.yml` directly and never reach the publish workflow.
Details: [Docker → Registry](docker.md#registry-ghcr).

## Releases

The [`.github/workflows/release.yml`](../.github/workflows/release.yml)
workflow runs when a `v*.*.*` tag is pushed:

1. `Verify tag`: the tag must equal `v` + `config.json → bot.version`, and the
   tagged commit must be a commit of `main` itself (on its first-parent
   history, in practice the merge commit of `dev` → `main`). A `dev` commit
   that `main` merged is rejected: its image was built from `dev`;
2. `CI checks`: the full CI workflow above;
3. `Tag release image in GHCR`: after both pass, adds the `vX.Y.Z` tag to the
   already published `sha-<12-character SHA>` image of the tagged commit,
   without rebuilding (see [Docker → Registry](docker.md#registry-ghcr)), and
   moves `stable` to the same image if this is the newest version. If that
   image does not appear within 20 minutes, the release fails. Only this job
   has `packages: write`;
4. `Create draft GitHub Release`: only if all of the above pass, using the
   `gh` CLI with generated notes; if a release for the tag already exists
   (a re-run), it is left as it is. Only this job can write to the
   repository (`contents: write`).

Publishing the draft stays a manual step on GitHub.

Existing tags (`v0.1.0`, `v0.1.1`) predate this check and are not re-checked.
For each release:

1. In a task branch, set `bot.version` (for example to `0.2.0`) and
   `bot.last_update`; PR into `dev`.
2. PR `dev` into `main` once CI is green, and merge.
3. Wait until the "CI and Docker publish" run for the merge commit on `main`
   has succeeded (it publishes the `sha-` image the release tags), then tag
   that merge commit and push the tag. Switch to `main` and pull first: a tag
   on the `dev` commit is rejected, and it would also make GitHub's
   generated notes compare against an older release:

   ```powershell
   git switch main
   git pull
   git tag -a v0.2.0 -m "v0.2.0"
   git push origin v0.2.0
   ```

4. Review the draft release on GitHub and publish it.

If the tag and `bot.version` differ, the workflow stops with an error that
names both values. Delete the unpublished tag (`git push --delete origin
vX.Y.Z` and `git tag -d vX.Y.Z`), fix the version through a PR, and tag
again.

## Wiki database

The admin panel's SQLite database (plan block D) is managed with one command,
the same locally and in the Docker image. The database is `--database PATH`,
otherwise `WIKI_DATABASE`, otherwise `data/wiki.sqlite3`.

```powershell
python -m wiki.storage upgrade                 # create the file or apply new migrations
python -m wiki.storage import                  # load wiki/content/ (draft and published)
python -m wiki.storage status                  # schema, counts, versions, unpublished changes
python -m wiki.storage export --to wiki/content --prune   # update the JSON files from the database
python -m wiki.storage backup --to data/backups --keep 14 # consistent copy of the database
```

`import` refuses a database that already has content unless `--replace` is
given (the history is kept); `--draft-only` publishes nothing. `export` writes
the published content unless `--state draft`.

Changing the tables: edit `wiki/storage/schema.py`, run `python -m
wiki.storage --database <a scratch copy at the current head> revision -m
"what changed"`, review the generated script in
`wiki/storage/migrations/versions/` (SQLite needs batch mode, which the
environment enables), and commit it with the model change.
`tests/test_wiki_storage.py` fails when the migrations and the models differ.

## Logs

| Location | Level | Behavior |
|---|---|---|
| Loguru console | `INFO` or `DEBUG` | `DEBUG` is enabled via `.env`. |
| `logs/bot.log` | `DEBUG` | Rotation at 10 MB, retention 10 days, old logs compressed to ZIP. |
| `logs/standard.log` | `DEBUG` | Standard Python logging (discord.py, aiohttp), rotation at 10 MB, 10 backups. |
| `logs/status_service.log` | `DEBUG` | Written only by `status_service`; rotation at 10 MB, retention 10 days. |

The `logs/` directory is ignored by Git. In Docker, see
[Docker → Logs](docker.md#logs).

Known issue (Windows, local only): log paths are relative to the working
directory, and importing `utils.logger` in tests opens the same
`logs/bot.log` and `logs/standard.log` as a bot started from the repository
root. If both run at once and a file reaches 10 MB, Windows refuses to rename
the open file: rotation fails and `--- Logging error ---` messages appear on
stderr while both processes run; records written during failed rotation
attempts may be missing from the file. The processes keep running. Docker and
CI are not affected (one process per container and per runner). Until this is
fixed separately, stop the local bot before running the tests.

For initial diagnostics, look in `logs/bot.log` for:

- `Loaded extension: ...`;
- `Skipped disabled extension: ...`;
- `Failed to load extension: ...`;
- `Bot is ready!`;
- the traceback right before the process exits.

## Common problems

### `DISCORD_BOT_TOKEN is not set`

Cause: there is no `.env`, the variable is misnamed, or the token did not reach
the process environment.

Check that the variable **name** is present without printing its value to the
terminal or chat. Restart the bot after fixing it.

### Slash commands are not visible

Check:

1. that the Application is installed on the server with the
   `applications.commands` scope;
2. that all extensions loaded without errors;
3. that startup reached `Bot is ready!`;
4. that you are not looking for a dev command with `DEBUG=False`;
5. that enough time has passed for Discord to update global commands.

### Dev commands are unexpectedly available to everyone

Set in `.env`:

```dotenv
DEBUG=False
```

Then restart the bot so it re-syncs the tree without `cogs/dev`.

### `Failed to load extension`

Check the traceback. Common causes:

- a syntax or import error;
- the cog file is missing `async setup(bot)`;
- a wrong class attribute name in the embed tree;
- an invalid `config.json`;
- a helper file was accidentally placed in `cogs/` and the loader treated it as
  an extension.

### The menu responds with `interaction failed`

For a large list, check that the number of `<Key>_pages` matches the number of
24-item slices of `<Key>_children`. For example, 35 children require two embed
pages: 24 and 11.

Other possible causes:

- an expired image URL;
- an unavailable custom emoji;
- an empty or invalid embed field;
- a select `value` that does not match an embed attribute name;
- the view has already reached the timeout set in `config.json` (currently
  600 seconds).

### Logs were created outside the repository

The bot was started from a different working directory. Go to the repository
root and run `python bot.py` again.

## Safe change cycle

```text
1. Check git status.
2. Change one cog/embed/view.
3. Run compileall, the Ruff subset, and pytest.
4. Run the bot on a test server.
5. Check the normal and the error path of the command.
6. Review git diff and do not add .env or logs.
```

## Useful backlog for the next return

1. Add real agents to the fire, ice, electric, and ether branches
   (see the [agent page template](agent-template.md)).
2. Protect dev commands with owner/permission checks regardless of `DEBUG`.
3. Define a deployment process and a version check before release.
