"""The admin panel application (plan task D4).

`create_app()` builds the FastAPI app: it migrates the wiki database on
startup (the admin panel is its only writer), signs sessions with
`ADMIN_SESSION_SECRET`, adds security headers and serves the pages. Run it with
`python -m admin serve`.
"""

import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path

import httpx
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from starlette.exceptions import HTTPException as StarletteHTTPException
from starlette.middleware.sessions import SessionMiddleware

from admin import auth, pages
from admin.security import LoginRequired, render
from admin.settings import AdminSettings
from wiki.storage.accounts import AccountRepository
from wiki.storage.db import create_db_engine
from wiki.storage.migrate import current_revision, head_revision, upgrade
from wiki.storage.repository import WikiRepository

log = logging.getLogger("miyabi.admin")

STATIC_DIR = Path(__file__).resolve().parent / "static"
SESSION_COOKIE = "miyabi_admin"
SESSION_MAX_AGE = 12 * 60 * 60  # seconds

SECURITY_HEADERS = {
    "Content-Security-Policy": (
        "default-src 'self'; img-src 'self' https: data:; style-src 'self'; script-src 'self'; "
        "frame-ancestors 'none'; base-uri 'self'; form-action 'self'"
    ),
    "X-Content-Type-Options": "nosniff",
    "X-Frame-Options": "DENY",
    "Referrer-Policy": "same-origin",
}


def create_app(
    settings: AdminSettings | None = None, *, http_transport: httpx.BaseTransport | None = None
) -> FastAPI:
    """`http_transport` replaces the network for Discord calls (tests)."""
    settings = settings or AdminSettings.from_env()

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        upgrade(settings.database)  # the admin panel owns the schema
        # The /health schema check runs every 30 s; keep Alembic's INFO lines
        # (useful during the startup migration above) out of the log after that.
        logging.getLogger("alembic").setLevel(logging.WARNING)
        engine = create_db_engine(settings.database)
        app.state.engine = engine
        app.state.repository = WikiRepository(engine)
        app.state.accounts = AccountRepository(engine, settings.owner_id)
        log.info("Admin panel ready at %s (database %s)", settings.base_url, settings.database)
        try:
            yield
        finally:
            engine.dispose()

    app = FastAPI(
        title="Miyabi Admin",
        lifespan=lifespan,
        docs_url=None,
        redoc_url=None,
        openapi_url=None,
    )
    app.state.settings = settings
    app.state.http_transport = http_transport

    app.add_middleware(
        SessionMiddleware,
        secret_key=settings.session_secret,
        session_cookie=SESSION_COOKIE,
        max_age=SESSION_MAX_AGE,
        same_site="lax",
        https_only=settings.secure_cookies,
    )

    @app.middleware("http")
    async def security_headers(request: Request, call_next):
        response = await call_next(request)
        for name, value in SECURITY_HEADERS.items():
            response.headers.setdefault(name, value)
        return response

    @app.exception_handler(LoginRequired)
    async def login_required(request: Request, _error: LoginRequired) -> RedirectResponse:
        return RedirectResponse("/login", status_code=303)

    @app.exception_handler(StarletteHTTPException)
    async def http_error(request: Request, error: StarletteHTTPException):
        if "text/html" in request.headers.get("accept", ""):
            return render(
                request, "message.html", status_code=error.status_code, status=error.status_code, detail=error.detail
            )
        return JSONResponse({"detail": error.detail}, status_code=error.status_code)

    @app.get("/health", include_in_schema=False)
    def health(request: Request) -> JSONResponse:
        """For the Docker healthcheck: the database answers and its schema is current."""
        try:
            current = current_revision(request.app.state.engine)
        except Exception as error:  # noqa: BLE001 - any failure means unhealthy
            return JSONResponse({"status": "error", "detail": type(error).__name__}, status_code=503)
        if current != head_revision():
            return JSONResponse({"status": "error", "detail": "schema is not current"}, status_code=503)
        return JSONResponse({"status": "ok"})

    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
    app.include_router(auth.router)
    app.include_router(pages.router)
    return app
