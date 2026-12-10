"""Sign-in with Discord and sign-out."""

import logging
import secrets
from typing import Annotated

from fastapi import APIRouter, Depends, Request
from fastapi.responses import RedirectResponse

from admin.discord import DiscordOAuthError, authorize_url, fetch_user
from admin.security import (
    SESSION_STATE,
    SESSION_USER,
    AccountsDep,
    AdminUser,
    CsrfDep,
    SettingsDep,
    current_user,
    render,
)

log = logging.getLogger("miyabi.admin")

router = APIRouter(tags=["auth"])


@router.get("/login")
def login_page(request: Request, user: Annotated[AdminUser | None, Depends(current_user)]):
    if user is not None:
        return RedirectResponse("/", status_code=303)
    return render(request, "login.html")


@router.get("/auth/discord")
def start_login(request: Request, settings: SettingsDep) -> RedirectResponse:
    state = secrets.token_urlsafe(32)
    request.session[SESSION_STATE] = state
    return RedirectResponse(authorize_url(settings, state), status_code=303)


@router.get("/auth/callback")
def finish_login(
    request: Request,
    settings: SettingsDep,
    accounts: AccountsDep,
    code: str | None = None,
    state: str | None = None,
    error: str | None = None,
):
    expected = request.session.pop(SESSION_STATE, None)
    if error:
        return render(request, "login.html", status_code=400, notice="Вхід через Discord скасовано.")
    if not code or not state or not expected or not secrets.compare_digest(state, expected):
        return render(
            request, "login.html", status_code=400, notice="Посилання для входу застаріло. Спробуйте ще раз."
        )

    try:
        discord_user = fetch_user(settings, code, transport=request.app.state.http_transport)
    except DiscordOAuthError as failure:
        log.warning("Discord sign-in failed: %s", failure)
        return render(
            request, "login.html", status_code=502, notice="Не вдалося увійти через Discord. Спробуйте пізніше."
        )

    role = accounts.role_of(discord_user.id)
    if role is None:
        log.warning("Sign-in refused for Discord user %s", discord_user.id)
        return render(request, "denied.html", status_code=403, discord_user=discord_user)

    request.session.clear()  # a fresh session after sign-in
    request.session[SESSION_USER] = {
        "id": discord_user.id,
        "name": discord_user.display_name,
        "avatar": discord_user.avatar_url,
    }
    accounts.remember_name(discord_user.id, discord_user.display_name)
    log.info("Signed in: Discord user %s (%s)", discord_user.id, role.value)
    return RedirectResponse("/", status_code=303)


@router.post("/logout", dependencies=[CsrfDep])
def logout(request: Request) -> RedirectResponse:
    request.session.clear()
    return RedirectResponse("/login", status_code=303)
