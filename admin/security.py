"""Sessions, roles, CSRF protection and page rendering shared by the admin routes.

The session is a signed cookie (Starlette `SessionMiddleware`): it holds the
Discord user ID and name, a CSRF token and short flash messages, never tokens
from Discord. The role is looked up in the database on every request, so a
removed account loses access immediately.
"""

import secrets
from dataclasses import dataclass
from pathlib import Path
from typing import Annotated, Any

from fastapi import Depends, HTTPException, Request
from fastapi.templating import Jinja2Templates

from admin.settings import AdminSettings
from wiki.storage.accounts import AccountRepository
from wiki.storage.repository import WikiRepository
from wiki.storage.schema import Role

TEMPLATES = Jinja2Templates(directory=Path(__file__).resolve().parent / "templates")

SESSION_USER = "user"
SESSION_STATE = "oauth_state"
SESSION_CSRF = "csrf"
SESSION_FLASH = "flash"
CSRF_FIELD = "csrf_token"
CSRF_HEADER = "X-CSRF-Token"
UNSAFE_METHODS = {"POST", "PUT", "PATCH", "DELETE"}


class LoginRequired(Exception):
    """Raised by `require_user`; the app redirects to the sign-in page."""


@dataclass(frozen=True)
class AdminUser:
    discord_id: str
    name: str
    avatar_url: str | None
    role: Role

    @property
    def is_admin(self) -> bool:
        return self.role == Role.ADMIN

    @property
    def author(self) -> str:
        """How changes by this user are signed in the content history."""
        return f"discord:{self.discord_id}"


def get_settings(request: Request) -> AdminSettings:
    return request.app.state.settings


def get_accounts(request: Request) -> AccountRepository:
    return request.app.state.accounts


def get_repository(request: Request) -> WikiRepository:
    return request.app.state.repository


SettingsDep = Annotated[AdminSettings, Depends(get_settings)]
AccountsDep = Annotated[AccountRepository, Depends(get_accounts)]
RepositoryDep = Annotated[WikiRepository, Depends(get_repository)]


def csrf_token(request: Request) -> str:
    token = request.session.get(SESSION_CSRF)
    if not token:
        token = secrets.token_urlsafe(32)
        request.session[SESSION_CSRF] = token
    return token


def current_user(request: Request, accounts: AccountsDep) -> AdminUser | None:
    data = request.session.get(SESSION_USER)
    if not data:
        return None
    role = accounts.role_of(data["id"])
    if role is None:  # the account was removed meanwhile
        request.session.clear()
        return None
    return AdminUser(discord_id=data["id"], name=data["name"], avatar_url=data.get("avatar"), role=role)


def require_user(user: Annotated[AdminUser | None, Depends(current_user)]) -> AdminUser:
    if user is None:
        raise LoginRequired
    return user


UserDep = Annotated[AdminUser, Depends(require_user)]


def require_admin(user: UserDep) -> AdminUser:
    if not user.is_admin:
        raise HTTPException(status_code=403, detail="Ця дія доступна лише адміністратору.")
    return user


AdminDep = Annotated[AdminUser, Depends(require_admin)]


async def verify_csrf(request: Request) -> None:
    """Unsafe methods need the session's CSRF token in the form or the X-CSRF-Token header."""
    if request.method not in UNSAFE_METHODS:
        return
    expected = request.session.get(SESSION_CSRF)
    sent = request.headers.get(CSRF_HEADER)
    if sent is None:
        form = await request.form()
        sent = form.get(CSRF_FIELD)
    if not expected or not isinstance(sent, str) or not secrets.compare_digest(sent, expected):
        raise HTTPException(status_code=403, detail="Сторінка застаріла. Оновіть її й спробуйте ще раз.")


CsrfDep = Depends(verify_csrf)


def flash(request: Request, message: str, kind: str = "info") -> None:
    request.session.setdefault(SESSION_FLASH, []).append({"kind": kind, "text": message})


def render(request: Request, template: str, status_code: int = 200, **context: Any):
    """Render a page with the signed-in user, the CSRF token and pending flash messages."""
    context.setdefault("user", None)
    messages = request.session.pop(SESSION_FLASH, [])
    return TEMPLATES.TemplateResponse(
        request,
        template,
        {"csrf_token": csrf_token(request), "messages": messages, **context},
        status_code=status_code,
    )
