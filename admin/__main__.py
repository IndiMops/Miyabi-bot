"""Command line of the admin panel: `python -m admin <command>`.

    serve [--host H] [--port P]           run the panel (uvicorn)
    accounts list                         who may sign in
    accounts add ID --role editor|admin [--name NAME]
    accounts remove ID

Account commands work without the Discord settings, so the owner can add the
first editors before the panel is reachable.
"""

import argparse
import logging
import sys

from utils.config import Config
from wiki.storage.accounts import AccountError, AccountRepository
from wiki.storage.db import create_db_engine, database_path
from wiki.storage.migrate import upgrade
from wiki.storage.schema import Role

CLI_AUTHOR = "cli"


def cmd_serve(args: argparse.Namespace) -> int:
    import uvicorn

    logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(name)s | %(message)s")
    uvicorn.run(
        "admin.main:create_app",
        factory=True,
        host=args.host,
        port=args.port,
        proxy_headers=False,
        server_header=False,
        log_level="info",
    )
    return 0


def _accounts() -> AccountRepository:
    path = database_path()
    upgrade(path)
    return AccountRepository(create_db_engine(path), str(Config.PUBLIC.dev.id))


def cmd_accounts_list(_args: argparse.Namespace) -> int:
    for account in _accounts().list_accounts():
        owner = " (owner)" if account.is_owner else ""
        print(f"{account.discord_id}  {account.role.value:<6}  {account.display_name or ''}{owner}")
    return 0


def cmd_accounts_add(args: argparse.Namespace) -> int:
    _accounts().save(args.discord_id, Role(args.role), display_name=args.name, added_by=CLI_AUTHOR)
    print(f"Saved {args.discord_id} as {args.role}.")
    return 0


def cmd_accounts_remove(args: argparse.Namespace) -> int:
    _accounts().remove(args.discord_id)
    print(f"Removed {args.discord_id}.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="python -m admin", description=__doc__.splitlines()[0])
    commands = parser.add_subparsers(dest="command", required=True)

    serve = commands.add_parser("serve", help="run the admin panel")
    serve.add_argument("--host", default="127.0.0.1")
    serve.add_argument("--port", type=int, default=8080)
    serve.set_defaults(func=cmd_serve)

    accounts = commands.add_parser("accounts", help="manage who may sign in")
    actions = accounts.add_subparsers(dest="action", required=True)
    actions.add_parser("list").set_defaults(func=cmd_accounts_list)
    add = actions.add_parser("add")
    add.add_argument("discord_id")
    add.add_argument("--role", choices=[role.value for role in Role], default=Role.EDITOR.value)
    add.add_argument("--name", default=None)
    add.set_defaults(func=cmd_accounts_add)
    remove = actions.add_parser("remove")
    remove.add_argument("discord_id")
    remove.set_defaults(func=cmd_accounts_remove)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except AccountError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
