# Admin panel

[← Back to contents](README.md)

The admin panel (plan block D) is a small FastAPI web app for editing the wiki
content in the wiki database (`wiki/storage/`). The bot reads that database
when `WIKI_DATABASE` is set ([Docker → Wiki database](docker.md#wiki-database))
and picks up changes within a minute.

State: plan task D4 — sign-in with Discord, roles, the overview of the
content, access management and the first import. Editing agents follows in
D5/D6, image uploads in D7.

## Roles

| Role | May |
|---|---|
| Admin | Everything: publish and unpublish, delete, attributes, access, history, import and export. The owner (`config.json → dev.id`) is always an admin and cannot be removed. |
| Editor | Agent drafts only: change texts, fields, pages and images, and create a new agent as a draft. Drafts are visible only on the beta bot until an admin publishes them. |

Accounts are Discord user IDs. The role is re-read on every request, so
removing an account ends its access at once.

## Setup

1. **Discord Developer Portal** → the bot's application → OAuth2:
   - add the redirect URLs: `http://localhost:8080/auth/callback` (local) and
     `https://admin.miyabi-bot.app/auth/callback` (server);
   - copy the **Client Secret** (reset it if it was ever shared). Never
     commit it.
2. **`.env`** (see [Configuration](configuration.md)):

   ```env
   ADMIN_BASE_URL=http://localhost:8080          # on the server: https://admin.miyabi-bot.app
   DISCORD_CLIENT_SECRET=<client secret>
   ADMIN_SESSION_SECRET=<at least 32 random characters>
   ```

   Generate the session secret with
   `python -c "import secrets; print(secrets.token_urlsafe(48))"`.
   `DISCORD_CLIENT_ID` defaults to `config.json → bot.application_id`.
3. **Run locally:** `python -m admin serve` and open
   <http://localhost:8080>. The panel uses `WIKI_DATABASE` (default
   `data/wiki.sqlite3`) and applies the database migrations on startup.
4. **Run in Docker:** `docker compose --profile admin up -d admin`. The panel
   listens on `127.0.0.1:8080` of the host only and keeps the database on the
   `wiki-data` volume, the same one the bot reads.
5. **First sign-in:** sign in as the owner. On an empty database the overview
   offers «Імпортувати вбудований вміст» (the JSON content bundled with the
   bot); `python -m wiki.storage import` does the same.
6. **Access:** the «Доступ» page (admins) adds editors and admins by Discord
   ID. Without the web UI:
   `python -m admin accounts add <discord id> --role editor --name "Name"`,
   `python -m admin accounts list`, `python -m admin accounts remove <id>`.

## Publishing on the internet

The panel is published through **Cloudflare Tunnel**: `cloudflared` connects
out to Cloudflare, so no port is opened on the router, and Cloudflare provides
HTTPS for `admin.miyabi-bot.app`. The hostname points to the panel
(`http://admin:8080` from a `cloudflared` container on the compose network,
or `http://localhost:8080` from `cloudflared` on the host). Set
`ADMIN_BASE_URL=https://admin.miyabi-bot.app`; session cookies are then
`Secure`. The tunnel setup belongs to plan task D9.

Sign-in itself is the panel's own Discord login: Cloudflare Access has no
Discord login without a third-party bridge, so it is not used (owner's
decision, 2026-12-10).

## Security

- Discord OAuth2 authorization code flow with scope `identify` and a random
  `state`; the access token is used once to read the user and then revoked.
- The session is a signed cookie (`miyabi_admin`, 12 hours, `HttpOnly`,
  `SameSite=Lax`, `Secure` on HTTPS) with the user ID and name only.
- Every form and HTMX request carries a CSRF token (form field `csrf_token`
  or header `X-CSRF-Token`).
- Security headers: a strict Content-Security-Policy, `X-Frame-Options: DENY`,
  `nosniff`, `Referrer-Policy: same-origin`. The OpenAPI docs are disabled.
- Content changes are signed `discord:<id>` in the content history.
