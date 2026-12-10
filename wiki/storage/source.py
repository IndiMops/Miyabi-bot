"""The wiki database as the bot's content source (plan tasks D3, D8).

The bot reads the database only when `WIKI_DATABASE` is set; otherwise it uses
the JSON content bundled with it. `WIKI_CONTENT_STATE` chooses what it shows:
`published` (the stable bot, default) or `draft` (the beta bot, to check
changes before publishing).

The connection is read-only. The source refuses to load (`SourceUnavailable`)
when the file is missing, its schema is not the one this code expects, or it
has no content yet; the bot then keeps the content it already shows.
"""

import os
from dataclasses import dataclass
from pathlib import Path

from sqlalchemy.exc import SQLAlchemyError

from wiki.storage.db import create_db_engine
from wiki.storage.migrate import current_revision, head_revision
from wiki.storage.repository import LoadResult, WikiRepository
from wiki.storage.schema import State


class SourceUnavailable(Exception):
    """The database cannot be used right now; the reason is the message."""


@dataclass(frozen=True)
class DatabaseSettings:
    path: Path
    state: State

    @classmethod
    def from_env(cls) -> "DatabaseSettings | None":
        """Settings from `WIKI_DATABASE` and `WIKI_CONTENT_STATE`, or None if not configured."""
        path = os.getenv("WIKI_DATABASE", "").strip()
        if not path:
            return None
        state = os.getenv("WIKI_CONTENT_STATE", "").strip().lower() or State.PUBLISHED.value
        try:
            return cls(Path(path), State(state))
        except ValueError:
            choices = ", ".join(s.value for s in State)
            raise ValueError(f"WIKI_CONTENT_STATE must be one of {choices}, got {state!r}") from None


@dataclass(frozen=True)
class SourceLoad:
    result: LoadResult
    version: int  # content version read before loading; a newer one means reload again


class DatabaseContentSource:
    def __init__(self, settings: DatabaseSettings) -> None:
        self.settings = settings
        self._repository: WikiRepository | None = None

    @property
    def description(self) -> str:
        return f"database {self.settings.path} ({self.settings.state.value})"

    def _repo(self) -> WikiRepository:
        if not self.settings.path.exists():
            raise SourceUnavailable(f"no database file at {self.settings.path}")
        if self._repository is None:
            engine = create_db_engine(self.settings.path, read_only=True)
            try:
                current, head = current_revision(engine), head_revision()
            except SQLAlchemyError as error:
                engine.dispose()
                raise SourceUnavailable(f"cannot read the database: {error}") from error
            if current != head:
                engine.dispose()
                raise SourceUnavailable(
                    f"database schema is at {current}, this bot expects {head}"
                )
            self._repository = WikiRepository(engine)
        return self._repository

    def version(self) -> int:
        """Content version of the configured state (cheap; polled every minute)."""
        try:
            return self._repo().version(self.settings.state)
        except SQLAlchemyError as error:
            self.close()
            raise SourceUnavailable(f"cannot read the database: {error}") from error

    def load(self) -> SourceLoad:
        """The content of the configured state, loaded tolerantly."""
        try:
            repository = self._repo()
            version = repository.version(self.settings.state)
            result = repository.load_content(self.settings.state, strict=False)
        except SQLAlchemyError as error:
            self.close()
            raise SourceUnavailable(f"cannot read the database: {error}") from error
        if not result.content.attributes:
            raise SourceUnavailable(f"the database has no {self.settings.state.value} content yet")
        return SourceLoad(result, version)

    def close(self) -> None:
        """Drop the connection; the next call reconnects (and re-checks the schema)."""
        if self._repository is not None:
            self._repository.engine.dispose()
            self._repository = None
