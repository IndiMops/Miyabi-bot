"""Alembic migrations of the wiki database, run from Python.

The migration scripts live inside the package (`wiki/storage/migrations/`), so
they ship in the Docker image; there is no alembic.ini. Use the CLI:
`python -m wiki.storage upgrade` applies them and
`python -m wiki.storage revision -m "..."` creates a new one (development).
"""

from pathlib import Path

from alembic import command
from alembic.config import Config
from alembic.runtime.migration import MigrationContext
from alembic.script import ScriptDirectory
from sqlalchemy import Engine

from wiki.storage.db import create_db_engine

MIGRATIONS_DIR = Path(__file__).resolve().parent / "migrations"


def alembic_config(engine: Engine) -> Config:
    config = Config()
    config.set_main_option("script_location", str(MIGRATIONS_DIR))
    # Migrations run on the caller's engine (see migrations/env.py).
    config.attributes["engine"] = engine
    return config


def upgrade(path: Path | None = None, revision: str = "head") -> None:
    """Create or migrate the database file to `revision`."""
    engine = create_db_engine(path)
    try:
        command.upgrade(alembic_config(engine), revision)
    finally:
        engine.dispose()


def next_revision_id() -> str:
    """Sequential ids ("0001", "0002", ...) keep the history readable."""
    return f"{len(list((MIGRATIONS_DIR / 'versions').glob('*.py'))) + 1:04d}"


def make_revision(message: str, path: Path | None = None) -> None:
    """Autogenerate a migration from the difference between the models and the database.

    Run it against a database at the current head (`upgrade` first), then
    review the generated script.
    """
    engine = create_db_engine(path)
    try:
        command.revision(
            alembic_config(engine),
            message=message,
            autogenerate=True,
            rev_id=next_revision_id(),
        )
    finally:
        engine.dispose()


def head_revision() -> str | None:
    return ScriptDirectory(str(MIGRATIONS_DIR)).get_current_head()


def current_revision(engine: Engine) -> str | None:
    with engine.connect() as connection:
        return MigrationContext.configure(connection).get_current_revision()
