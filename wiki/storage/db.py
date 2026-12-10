"""SQLite connection of the wiki database."""

import os
import sqlite3
from pathlib import Path

from sqlalchemy import Engine, create_engine, event

DEFAULT_DATABASE = Path("data") / "wiki.sqlite3"
BUSY_TIMEOUT_SECONDS = 15


def database_path() -> Path:
    """`WIKI_DATABASE` from the environment, otherwise `data/wiki.sqlite3`.

    Relative paths are relative to the working directory (the repository root
    or `/app` in the Docker image), like the other files under `data/`.
    """
    value = os.getenv("WIKI_DATABASE", "").strip()
    return Path(value) if value else DEFAULT_DATABASE


def sqlite_url(path: Path, *, read_only: bool = False) -> str:
    if read_only:
        # URI form so SQLite opens the file read-only and never creates it.
        return f"sqlite:///file:{path.resolve().as_posix()}?mode=ro&uri=true"
    return f"sqlite:///{path.as_posix()}"


def _on_connect(dbapi_connection: sqlite3.Connection, _record) -> None:
    cursor = dbapi_connection.cursor()
    # SQLite enforces foreign keys (and ON DELETE CASCADE) only when asked.
    cursor.execute("PRAGMA foreign_keys = ON")
    cursor.execute(f"PRAGMA busy_timeout = {BUSY_TIMEOUT_SECONDS * 1000}")
    cursor.close()


def create_db_engine(path: Path | None = None, *, read_only: bool = False) -> Engine:
    """An engine for the wiki database; the parent directory is created for writers."""
    path = path or database_path()
    if not read_only:
        path.parent.mkdir(parents=True, exist_ok=True)
    engine = create_engine(
        sqlite_url(path, read_only=read_only),
        connect_args={"timeout": BUSY_TIMEOUT_SECONDS, "check_same_thread": False},
    )
    event.listen(engine, "connect", _on_connect)
    return engine
