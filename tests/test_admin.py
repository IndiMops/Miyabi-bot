"""Tests for the admin panel skeleton: Discord sign-in, roles, CSRF, accounts (plan task D4)."""

import json
import os
import re
import tempfile
import unittest
from pathlib import Path
from typing import ClassVar
from unittest import mock
from urllib.parse import parse_qs, urlparse

import httpx
from fastapi.testclient import TestClient

from admin.discord import AUTHORIZE_URL, DiscordOAuthError, fetch_user
from admin.main import create_app
from admin.settings import AdminSettings, SettingsError
from utils.config import Config
from wiki.storage.accounts import AccountError, AccountRepository
from wiki.storage.db import create_db_engine
from wiki.storage.migrate import upgrade
from wiki.storage.schema import Role

OWNER_ID = str(Config.PUBLIC.dev.id)
EDITOR_ID = "111111111111111111"
STRANGER_ID = "222222222222222222"

USERS = {
    "owner-code": {"id": OWNER_ID, "username": "owner", "global_name": "Власник", "avatar": None},
    "editor-code": {"id": EDITOR_ID, "username": "editor", "global_name": "Редактор", "avatar": "abc"},
    "stranger-code": {"id": STRANGER_ID, "username": "stranger", "global_name": None, "avatar": None},
}
CSRF_INPUT = re.compile(r'name="csrf_token" value="([^"]+)"')


class FakeDiscord:
    """Answers the Discord OAuth2 endpoints the panel calls."""

    def __init__(self) -> None:
        self.calls: list[str] = []
        self.fail_token = False

    def __call__(self, request: httpx.Request) -> httpx.Response:
        path = request.url.path
        self.calls.append(path)
        if path.endswith("/oauth2/token"):
            if self.fail_token:
                return httpx.Response(500)
            code = parse_qs(request.content.decode())["code"][0]
            if code not in USERS:
                return httpx.Response(400, json={"error": "invalid_grant"})
            return httpx.Response(200, json={"access_token": f"token-{code}", "token_type": "Bearer"})
        if path.endswith("/users/@me"):
            code = request.headers["Authorization"].removeprefix("Bearer token-")
            return httpx.Response(200, json=USERS[code])
        if path.endswith("/oauth2/token/revoke"):
            return httpx.Response(200)
        return httpx.Response(404)


def make_settings(database: Path) -> AdminSettings:
    return AdminSettings(
        base_url="http://localhost:8080",
        discord_client_id="1397204614499012738",
        discord_client_secret="test-secret",
        session_secret="x" * 48,
        database=database,
        owner_id=OWNER_ID,
    )


class AdminTestCase(unittest.TestCase):
    def setUp(self) -> None:
        directory = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(directory.cleanup)
        self.database = Path(directory.name) / "wiki.sqlite3"
        self.discord = FakeDiscord()
        self.app = create_app(make_settings(self.database), http_transport=httpx.MockTransport(self.discord))
        self.client = TestClient(self.app, base_url="http://localhost:8080")
        self.client.__enter__()  # runs the lifespan: migrations, repositories
        self.addCleanup(self.client.__exit__, None, None, None)

    @property
    def accounts(self) -> AccountRepository:
        return self.app.state.accounts

    def sign_in(self, code: str) -> httpx.Response:
        start = self.client.get("/auth/discord", follow_redirects=False)
        state = parse_qs(urlparse(start.headers["location"]).query)["state"][0]
        return self.client.get(f"/auth/callback?code={code}&state={state}", follow_redirects=False)

    def csrf(self, path: str = "/") -> str:
        return CSRF_INPUT.search(self.client.get(path).text).group(1)


class SignInTests(AdminTestCase):
    def test_health(self) -> None:
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    def test_pages_need_sign_in(self) -> None:
        response = self.client.get("/", follow_redirects=False)
        self.assertEqual(response.status_code, 303)
        self.assertEqual(response.headers["location"], "/login")
        self.assertEqual(self.client.get("/login").status_code, 200)

    def test_login_redirects_to_discord(self) -> None:
        response = self.client.get("/auth/discord", follow_redirects=False)
        location = response.headers["location"]
        self.assertTrue(location.startswith(AUTHORIZE_URL))
        query = parse_qs(urlparse(location).query)
        self.assertEqual(query["scope"], ["identify"])
        self.assertEqual(query["client_id"], ["1397204614499012738"])
        self.assertEqual(query["redirect_uri"], ["http://localhost:8080/auth/callback"])
        self.assertGreater(len(query["state"][0]), 20)

    def test_owner_signs_in_as_admin(self) -> None:
        response = self.sign_in("owner-code")
        self.assertEqual(response.status_code, 303)
        self.assertEqual(response.headers["location"], "/")
        page = self.client.get("/")
        self.assertEqual(page.status_code, 200)
        self.assertIn("Власник", page.text)
        self.assertIn("адмін", page.text)
        self.assertEqual(self.client.get("/accounts").status_code, 200)
        # The token is revoked right after reading the user.
        self.assertTrue(any(call.endswith("/oauth2/token/revoke") for call in self.discord.calls))

    def test_unknown_user_is_refused_and_sees_their_id(self) -> None:
        response = self.sign_in("stranger-code")
        self.assertEqual(response.status_code, 403)
        self.assertIn(STRANGER_ID, response.text)
        self.assertEqual(self.client.get("/", follow_redirects=False).status_code, 303)

    def test_wrong_state_is_rejected(self) -> None:
        self.client.get("/auth/discord", follow_redirects=False)
        response = self.client.get("/auth/callback?code=owner-code&state=forged", follow_redirects=False)
        self.assertEqual(response.status_code, 400)
        self.assertEqual(self.client.get("/", follow_redirects=False).status_code, 303)

    def test_discord_failure_shows_an_error(self) -> None:
        self.discord.fail_token = True
        self.assertEqual(self.sign_in("owner-code").status_code, 502)

    def test_cancelled_sign_in(self) -> None:
        self.client.get("/auth/discord", follow_redirects=False)
        response = self.client.get("/auth/callback?error=access_denied", follow_redirects=False)
        self.assertEqual(response.status_code, 400)

    def test_security_headers(self) -> None:
        response = self.client.get("/login")
        self.assertIn("default-src 'self'", response.headers["content-security-policy"])
        self.assertEqual(response.headers["x-frame-options"], "DENY")
        self.assertEqual(response.headers["x-content-type-options"], "nosniff")


class RoleTests(AdminTestCase):
    def setUp(self) -> None:
        super().setUp()
        self.accounts.save(EDITOR_ID, Role.EDITOR, display_name="Редактор", added_by="test")

    def test_editor_cannot_manage_accounts(self) -> None:
        self.sign_in("editor-code")
        self.assertEqual(self.client.get("/").status_code, 200)
        self.assertEqual(self.client.get("/accounts").status_code, 403)
        response = self.client.post(
            "/accounts",
            data={"discord_id": STRANGER_ID, "role": "admin", "csrf_token": self.csrf()},
        )
        self.assertEqual(response.status_code, 403)
        self.assertIsNone(self.accounts.role_of(STRANGER_ID))

    def test_removed_editor_loses_access_at_once(self) -> None:
        self.sign_in("editor-code")
        self.accounts.remove(EDITOR_ID)
        self.assertEqual(self.client.get("/", follow_redirects=False).status_code, 303)


class CsrfAndAccountTests(AdminTestCase):
    def setUp(self) -> None:
        super().setUp()
        self.sign_in("owner-code")

    def test_posts_need_the_csrf_token(self) -> None:
        self.assertEqual(self.client.post("/logout", follow_redirects=False).status_code, 403)
        self.assertEqual(
            self.client.post("/logout", data={"csrf_token": "wrong"}, follow_redirects=False).status_code, 403
        )
        response = self.client.post("/logout", data={"csrf_token": self.csrf()}, follow_redirects=False)
        self.assertEqual(response.status_code, 303)
        self.assertEqual(self.client.get("/", follow_redirects=False).status_code, 303)

    def test_header_token_works_too(self) -> None:
        token = self.csrf()
        response = self.client.post("/logout", headers={"X-CSRF-Token": token}, follow_redirects=False)
        self.assertEqual(response.status_code, 303)

    def test_add_change_and_remove_an_editor(self) -> None:
        token = self.csrf("/accounts")
        self.client.post("/accounts", data={"discord_id": EDITOR_ID, "role": "editor", "csrf_token": token})
        self.assertEqual(self.accounts.role_of(EDITOR_ID), Role.EDITOR)
        page = self.client.get("/accounts").text
        self.assertIn(EDITOR_ID, page)

        self.client.post("/accounts", data={"discord_id": EDITOR_ID, "role": "admin", "csrf_token": token})
        self.assertEqual(self.accounts.role_of(EDITOR_ID), Role.ADMIN)

        self.client.post(f"/accounts/{EDITOR_ID}/delete", data={"csrf_token": token})
        self.assertIsNone(self.accounts.role_of(EDITOR_ID))

    def test_invalid_ids_and_the_owner_are_refused(self) -> None:
        token = self.csrf("/accounts")
        page = self.client.post("/accounts", data={"discord_id": "abc", "role": "editor", "csrf_token": token})
        self.assertIn("17–20 цифр", page.text)
        page = self.client.post("/accounts", data={"discord_id": OWNER_ID, "role": "editor", "csrf_token": token})
        self.assertIn("Власник завжди адміністратор", page.text)
        self.assertEqual(self.accounts.role_of(OWNER_ID), Role.ADMIN)

    def test_import_bundled_content_into_an_empty_database(self) -> None:
        self.assertIn("База порожня", self.client.get("/").text)
        token = self.csrf()
        page = self.client.post("/content/import", data={"csrf_token": token})
        self.assertIn("Імпортовано", page.text)
        self.assertIn("Агенти", page.text)
        self.assertFalse(self.app.state.repository.is_empty())
        page = self.client.post("/content/import", data={"csrf_token": token})
        self.assertIn("База вже має вміст", page.text)


class AccountRepositoryTests(unittest.TestCase):
    def setUp(self) -> None:
        directory = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(directory.cleanup)
        path = Path(directory.name) / "wiki.sqlite3"
        upgrade(path)
        engine = create_db_engine(path)
        self.addCleanup(engine.dispose)
        self.accounts = AccountRepository(engine, OWNER_ID)

    def test_owner_is_always_admin(self) -> None:
        self.assertEqual(self.accounts.role_of(OWNER_ID), Role.ADMIN)
        with self.assertRaises(AccountError):
            self.accounts.remove(OWNER_ID)
        with self.assertRaises(AccountError):
            self.accounts.save(OWNER_ID, Role.EDITOR, display_name=None, added_by="test")
        self.assertTrue(self.accounts.list_accounts()[0].is_owner)

    def test_ids_must_be_discord_ids(self) -> None:
        for bad in ("abc", "123", "1" * 21):
            with self.subTest(bad=bad), self.assertRaises(AccountError):
                self.accounts.save(bad, Role.EDITOR, display_name=None, added_by="test")

    def test_remember_name_updates_the_account(self) -> None:
        self.accounts.save(EDITOR_ID, Role.EDITOR, display_name=None, added_by="test")
        self.accounts.remember_name(EDITOR_ID, "Нове ім'я")
        names = {a.discord_id: a.display_name for a in self.accounts.list_accounts()}
        self.assertEqual(names[EDITOR_ID], "Нове ім'я")


class SettingsTests(unittest.TestCase):
    BASE_ENV: ClassVar[dict[str, str]] = {
        "ADMIN_BASE_URL": "https://admin.miyabi-bot.app",
        "DISCORD_CLIENT_ID": "",
        "DISCORD_CLIENT_SECRET": "secret",
        "ADMIN_SESSION_SECRET": "s" * 40,
    }

    def from_env(self, **overrides) -> AdminSettings:
        with mock.patch.dict(os.environ, {**self.BASE_ENV, **overrides}):
            return AdminSettings.from_env()

    def test_valid_settings(self) -> None:
        settings = self.from_env()
        self.assertEqual(settings.redirect_uri, "https://admin.miyabi-bot.app/auth/callback")
        self.assertTrue(settings.secure_cookies)
        self.assertEqual(settings.discord_client_id, str(Config.PUBLIC.bot.application_id))
        self.assertEqual(settings.owner_id, OWNER_ID)

    def test_missing_or_weak_secrets(self) -> None:
        with self.assertRaises(SettingsError):
            self.from_env(DISCORD_CLIENT_SECRET="")
        with self.assertRaises(SettingsError):
            self.from_env(ADMIN_SESSION_SECRET="short")

    def test_plain_http_only_for_localhost(self) -> None:
        self.assertFalse(self.from_env(ADMIN_BASE_URL="http://localhost:8080").secure_cookies)
        with self.assertRaises(SettingsError):
            self.from_env(ADMIN_BASE_URL="http://admin.miyabi-bot.app")


class DiscordClientTests(unittest.TestCase):
    def test_invalid_user_payload(self) -> None:
        def handler(request: httpx.Request) -> httpx.Response:
            if request.url.path.endswith("/oauth2/token"):
                return httpx.Response(200, json={"access_token": "t"})
            return httpx.Response(200, content=json.dumps({"username": "no id"}))

        with self.assertRaises(DiscordOAuthError):
            fetch_user(make_settings(Path("unused")), "code", transport=httpx.MockTransport(handler))

    def test_network_error(self) -> None:
        def handler(request: httpx.Request) -> httpx.Response:
            raise httpx.ConnectError("down")

        with self.assertRaises(DiscordOAuthError):
            fetch_user(make_settings(Path("unused")), "code", transport=httpx.MockTransport(handler))


if __name__ == "__main__":
    unittest.main()
