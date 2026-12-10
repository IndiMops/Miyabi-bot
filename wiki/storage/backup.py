"""Consistent online backups of the wiki database."""

import sqlite3
from datetime import UTC, datetime
from pathlib import Path

BACKUP_PREFIX = "wiki-"
BACKUP_SUFFIX = ".sqlite3"


def backup_database(database: Path, directory: Path, *, keep: int = 14) -> Path:
    """Copy `database` into `directory` with a timestamp; keep the newest `keep` copies.

    Uses SQLite's backup API, so the copy is consistent even while the admin
    panel writes.
    """
    if keep < 1:
        raise ValueError("keep must be at least 1")
    if not database.exists():
        raise FileNotFoundError(f"No wiki database at {database}")
    directory.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(UTC).strftime("%Y%m%d-%H%M%S-%f")
    target = directory / f"{BACKUP_PREFIX}{stamp}{BACKUP_SUFFIX}"

    source = sqlite3.connect(f"file:{database.resolve().as_posix()}?mode=ro", uri=True)
    try:
        destination = sqlite3.connect(target)
        try:
            source.backup(destination)
        finally:
            destination.close()
    finally:
        source.close()

    backups = sorted(directory.glob(f"{BACKUP_PREFIX}*{BACKUP_SUFFIX}"))
    for old in backups[:-keep]:
        old.unlink()
    return target
