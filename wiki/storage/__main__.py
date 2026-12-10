"""Command line for the wiki database: `python -m wiki.storage <command>`.

    upgrade                       create the database or apply new migrations
    status                        schema revision, content counts and versions
    import [--source DIR]         load JSON content (default: wiki/content/)
           [--draft-only] [--replace]
    export --to DIR [--state S]   write content as JSON files (S: published|draft)
           [--prune]
    backup [--to DIR] [--keep N]  consistent copy of the database file
    revision -m MESSAGE           (development) autogenerate a migration

The database is `--database PATH`, otherwise `WIKI_DATABASE`, otherwise
`data/wiki.sqlite3`. Works the same inside the Docker image.
"""

import argparse
import sys
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

from wiki.loader import CONTENT_DIR, WikiDataError, read_content
from wiki.storage.backup import backup_database
from wiki.storage.db import create_db_engine, database_path
from wiki.storage.files import write_content
from wiki.storage.migrate import current_revision, head_revision, make_revision, upgrade
from wiki.storage.repository import WikiRepository
from wiki.storage.schema import State

CLI_AUTHOR = "cli"


@contextmanager
def _repository(path: Path) -> Iterator[WikiRepository]:
    """A repository on an up-to-date database; the engine is closed afterwards."""
    if not path.exists():
        raise SystemExit(f"No wiki database at {path}; run `python -m wiki.storage upgrade` first.")
    engine = create_db_engine(path)
    try:
        current, head = current_revision(engine), head_revision()
        if current != head:
            raise SystemExit(
                f"The database schema is at {current}, the code expects {head}; "
                "run `python -m wiki.storage upgrade`."
            )
        yield WikiRepository(engine)
    finally:
        engine.dispose()


def cmd_upgrade(args: argparse.Namespace) -> int:
    upgrade(args.database)
    print(f"{args.database}: schema at {head_revision()}")
    return 0


def cmd_status(args: argparse.Namespace) -> int:
    with _repository(args.database) as repository:
        print(f"Database: {args.database}")
        print(f"Schema:   {head_revision()}")
        for state in State:
            result = repository.load_content(state, strict=False)
            print(
                f"{state.value:>9}: {len(result.content.attributes)} attributes, "
                f"{len(result.content.agents)} agents, version {repository.version(state)}"
            )
            for problem in result.problems:
                print(f"           problem: {problem}")
        pending = [s for s in repository.statuses() if s.has_unpublished_changes]
        if pending:
            print("Unpublished changes: " + ", ".join(f"{s.kind} {s.key}" for s in pending))
    return 0


def cmd_import(args: argparse.Namespace) -> int:
    content = read_content(args.source)
    with _repository(args.database) as repository:
        repository.import_content(
            content, author=CLI_AUTHOR, publish=not args.draft_only, replace=args.replace
        )
    states = "draft" if args.draft_only else "draft and published"
    print(
        f"Imported {len(content.attributes)} attributes and {len(content.agents)} agents "
        f"from {args.source} as {states}."
    )
    return 0


def cmd_export(args: argparse.Namespace) -> int:
    with _repository(args.database) as repository:
        content = repository.export_content(State(args.state))
    written = write_content(content, args.to, prune=args.prune)
    print(f"Wrote {len(written)} files ({args.state}) to {args.to}.")
    return 0


def cmd_backup(args: argparse.Namespace) -> int:
    target = backup_database(args.database, args.to, keep=args.keep)
    print(f"Backup: {target}")
    return 0


def cmd_revision(args: argparse.Namespace) -> int:
    make_revision(args.message, args.database)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="python -m wiki.storage", description=__doc__.splitlines()[0])
    parser.add_argument("--database", type=Path, default=None, help="SQLite file (default: WIKI_DATABASE)")
    commands = parser.add_subparsers(dest="command", required=True)

    commands.add_parser("upgrade", help="create or migrate the database").set_defaults(func=cmd_upgrade)
    commands.add_parser("status", help="show schema, counts and versions").set_defaults(func=cmd_status)

    importer = commands.add_parser("import", help="load JSON content into the database")
    importer.add_argument("--source", type=Path, default=CONTENT_DIR)
    importer.add_argument("--draft-only", action="store_true", help="import as drafts, publish nothing")
    importer.add_argument("--replace", action="store_true", help="overwrite existing content")
    importer.set_defaults(func=cmd_import)

    exporter = commands.add_parser("export", help="write content as JSON files")
    exporter.add_argument("--to", type=Path, required=True)
    exporter.add_argument("--state", choices=[state.value for state in State], default=State.PUBLISHED.value)
    exporter.add_argument("--prune", action="store_true", help="delete agent files that are not exported")
    exporter.set_defaults(func=cmd_export)

    backup = commands.add_parser("backup", help="copy the database file")
    backup.add_argument("--to", type=Path, default=Path("data") / "backups")
    backup.add_argument("--keep", type=int, default=14)
    backup.set_defaults(func=cmd_backup)

    revision = commands.add_parser("revision", help="(development) autogenerate a migration")
    revision.add_argument("-m", "--message", required=True)
    revision.set_defaults(func=cmd_revision)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    args.database = args.database or database_path()
    try:
        return args.func(args)
    except WikiDataError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
