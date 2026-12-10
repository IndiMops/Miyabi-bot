# Embeds layout

`embeds/` holds only the Discord presentation: titles, descriptions, fields,
images, and page registries. Menu and pagination callbacks stay in `views/`.

```text
embeds/
├── general.py                # shared helpers (fields, default footer)
├── dev/
│   └── deep_menu.py
├── information/
│   └── help.py
└── wiki/
    └── characters/
        ├── menu.py           # main page of /characters + tree from wiki data
        ├── content.py        # the content in use (tree + routes), swapped on reload
        └── routes.py         # AgentRoute and RouteIndex (aliases, search)
```

## Placement rules

- `information/` — embeds of general information commands.
- `dev/` — demo and diagnostic embeds.
- `wiki/<feature>/` — a separate wiki domain, for example `characters` or a
  future `w_engines`.
- `menu.py` — the root registry of one command's navigation tree.
- `routes.py` — stable keys, aliases, and breadcrumbs for a direct jump.
- Agent and attribute content is not here: it is data in `wiki/content/`
  (see [docs/agent-template.md](../docs/agent-template.md)); `wiki/builder.py`
  turns it into embeds.
- `views/` — generic behavior of select menus, `Back`, and pagination.

A new agent is a data file `wiki/content/agents/<key>.json`; no code here
changes.

## Future split with Pydantic

Once models and external data appear, the recommended boundary is:

```text
models/     # Pydantic schemas: Character, WEngine, Skill, Build
data/       # JSON/YAML or another content source
embeds/     # turning models into discord.Embed
views/      # Discord UI and navigation
cogs/       # slash commands and orchestration
```

Do not keep business data or interaction callbacks directly in embed files.
