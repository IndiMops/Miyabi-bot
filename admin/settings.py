"""Settings of the admin panel, read from the environment (`.env`).

    ADMIN_BASE_URL         public address, e.g. https://admin.miyabi-bot.app
                           (default http://localhost:8080; plain http only for localhost)
    DISCORD_CLIENT_ID      OAuth2 client ID (default: config.json → bot.application_id)
    DISCORD_CLIENT_SECRET  OAuth2 client secret of that Discord application (required)
    ADMIN_SESSION_SECRET   key that signs the session cookie, at least 32 characters (required)
    WIKI_DATABASE          the wiki database (default data/wiki.sqlite3)

The owner (`config.json → dev.id`) is always an admin.
"""

import os
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlparse

from utils.config import Config
from wiki.storage.db import database_path

MIN_SECRET_LENGTH = 32
LOCAL_HOSTS = {"localhost", "127.0.0.1", "::1"}


class SettingsError(ValueError):
    """The admin panel is not configured correctly; the message says what to fix."""


@dataclass(frozen=True)
class AdminSettings:
    base_url: str
    discord_client_id: str
    discord_client_secret: str
    session_secret: str
    database: Path
    owner_id: str

    @property
    def redirect_uri(self) -> str:
        """Register exactly this URL in the Discord Developer Portal (OAuth2 → Redirects)."""
        return f"{self.base_url}/auth/callback"

    @property
    def secure_cookies(self) -> bool:
        return self.base_url.startswith("https://")

    @classmethod
    def from_env(cls) -> "AdminSettings":
        base_url = (os.getenv("ADMIN_BASE_URL", "").strip() or "http://localhost:8080").rstrip("/")
        parsed = urlparse(base_url)
        if parsed.scheme not in {"http", "https"} or not parsed.hostname:
            raise SettingsError(f"ADMIN_BASE_URL must be an http(s) address, got {base_url!r}")
        if parsed.scheme == "http" and parsed.hostname not in LOCAL_HOSTS:
            raise SettingsError("ADMIN_BASE_URL must use https outside localhost")

        client_id = os.getenv("DISCORD_CLIENT_ID", "").strip() or str(Config.PUBLIC.bot.application_id)
        client_secret = os.getenv("DISCORD_CLIENT_SECRET", "").strip()
        if not client_secret:
            raise SettingsError(
                "DISCORD_CLIENT_SECRET is not set (Discord Developer Portal → OAuth2 → Client Secret)"
            )
        session_secret = os.getenv("ADMIN_SESSION_SECRET", "").strip()
        if len(session_secret) < MIN_SECRET_LENGTH:
            raise SettingsError(
                f"ADMIN_SESSION_SECRET must have at least {MIN_SECRET_LENGTH} characters; "
                'generate one with: python -c "import secrets; print(secrets.token_urlsafe(48))"'
            )
        return cls(
            base_url=base_url,
            discord_client_id=client_id,
            discord_client_secret=client_secret,
            session_secret=session_secret,
            database=database_path(),
            owner_id=str(Config.PUBLIC.dev.id),
        )
