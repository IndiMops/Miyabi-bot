"""Discord OAuth2 sign-in (authorization code flow, scope `identify`).

Only the user's identity is needed: the access token is used once to read
`/users/@me` and then revoked; nothing from Discord is stored but the user ID
and name in the session.
"""

from dataclasses import dataclass
from urllib.parse import urlencode

import httpx

from admin.settings import AdminSettings

AUTHORIZE_URL = "https://discord.com/oauth2/authorize"
API_URL = "https://discord.com/api/v10"
TIMEOUT = httpx.Timeout(10.0)


class DiscordOAuthError(Exception):
    """Discord refused the sign-in or could not be reached."""


@dataclass(frozen=True)
class DiscordUser:
    id: str
    username: str
    global_name: str | None
    avatar: str | None

    @property
    def display_name(self) -> str:
        return self.global_name or self.username

    @property
    def avatar_url(self) -> str | None:
        if not self.avatar:
            return None
        return f"https://cdn.discordapp.com/avatars/{self.id}/{self.avatar}.png?size=64"


def authorize_url(settings: AdminSettings, state: str) -> str:
    query = urlencode(
        {
            "response_type": "code",
            "client_id": settings.discord_client_id,
            "scope": "identify",
            "state": state,
            "redirect_uri": settings.redirect_uri,
            "prompt": "none",
        }
    )
    return f"{AUTHORIZE_URL}?{query}"


def fetch_user(
    settings: AdminSettings, code: str, *, transport: httpx.BaseTransport | None = None
) -> DiscordUser:
    """Exchange the authorization code and return who signed in."""
    auth = (settings.discord_client_id, settings.discord_client_secret)
    try:
        with httpx.Client(timeout=TIMEOUT, transport=transport) as client:
            token = client.post(
                f"{API_URL}/oauth2/token",
                data={
                    "grant_type": "authorization_code",
                    "code": code,
                    "redirect_uri": settings.redirect_uri,
                },
                auth=auth,
            )
            if token.status_code != 200:
                raise DiscordOAuthError(f"token exchange failed: HTTP {token.status_code}")
            access_token = token.json().get("access_token")
            if not access_token:
                raise DiscordOAuthError("token exchange returned no access token")

            me = client.get(f"{API_URL}/users/@me", headers={"Authorization": f"Bearer {access_token}"})
            if me.status_code != 200:
                raise DiscordOAuthError(f"reading the user failed: HTTP {me.status_code}")
            data = me.json()

            # The token is not needed any more; revoking it is best effort.
            try:
                client.post(
                    f"{API_URL}/oauth2/token/revoke",
                    data={"token": access_token, "token_type_hint": "access_token"},
                    auth=auth,
                )
            except httpx.HTTPError:
                pass
    except httpx.HTTPError as error:
        raise DiscordOAuthError(f"Discord is not reachable: {type(error).__name__}") from error
    except ValueError as error:  # invalid JSON
        raise DiscordOAuthError("Discord returned an invalid response") from error

    if not str(data.get("id", "")).isdigit():
        raise DiscordOAuthError("Discord returned no user ID")
    return DiscordUser(
        id=str(data["id"]),
        username=str(data.get("username") or data["id"]),
        global_name=data.get("global_name"),
        avatar=data.get("avatar"),
    )
