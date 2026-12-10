"""Admin panel accounts: who may sign in and with which role (plan task D4).

Accounts are Discord user IDs. The owner (`config.json → dev.id`) is always an
admin and cannot be removed or demoted; everyone else needs a row in
`admin_users`. Roles are re-read on every request, so removing an editor ends
their access at once, even with a valid session cookie.
"""

import re
from dataclasses import dataclass

from sqlalchemy import Engine
from sqlmodel import Session, select

from wiki.storage.schema import AccountRow, Role, utcnow

DISCORD_ID = re.compile(r"^\d{17,20}$")


class AccountError(ValueError):
    """An invalid account change (bad ID, the owner, unknown account)."""


@dataclass(frozen=True)
class Account:
    discord_id: str
    role: Role
    display_name: str | None
    added_by: str | None
    is_owner: bool


class AccountRepository:
    def __init__(self, engine: Engine, owner_id: str) -> None:
        if not DISCORD_ID.match(owner_id):
            raise AccountError(f"The owner ID {owner_id!r} is not a Discord user ID")
        self.engine = engine
        self.owner_id = owner_id

    def role_of(self, discord_id: str) -> Role | None:
        """The role of `discord_id`, or None when it may not sign in."""
        if discord_id == self.owner_id:
            return Role.ADMIN
        with Session(self.engine) as session:
            row = session.get(AccountRow, discord_id)
            return Role(row.role) if row else None

    def list_accounts(self) -> list[Account]:
        """The owner first, then admins and editors by name."""
        with Session(self.engine) as session:
            rows = session.exec(select(AccountRow)).all()
        accounts = [
            Account(row.discord_id, Role(row.role), row.display_name, row.added_by, is_owner=False)
            for row in rows
            if row.discord_id != self.owner_id
        ]
        accounts.sort(key=lambda a: (a.role != Role.ADMIN, (a.display_name or "").casefold(), a.discord_id))
        owner = Account(self.owner_id, Role.ADMIN, None, None, is_owner=True)
        return [owner, *accounts]

    def save(self, discord_id: str, role: Role, *, display_name: str | None, added_by: str) -> None:
        """Add an account or change its role and name."""
        discord_id = discord_id.strip()
        if not DISCORD_ID.match(discord_id):
            raise AccountError(f"{discord_id!r} is not a Discord user ID (17–20 digits)")
        if discord_id == self.owner_id:
            raise AccountError("The owner is always an admin")
        display_name = (display_name or "").strip() or None
        with Session(self.engine) as session, session.begin():
            row = session.get(AccountRow, discord_id)
            if row is None:
                session.add(
                    AccountRow(
                        discord_id=discord_id,
                        role=role.value,
                        display_name=display_name,
                        added_by=added_by,
                        created_at=utcnow(),
                    )
                )
            else:
                row.role = role.value
                row.display_name = display_name or row.display_name

    def remove(self, discord_id: str) -> None:
        if discord_id == self.owner_id:
            raise AccountError("The owner cannot be removed")
        with Session(self.engine) as session, session.begin():
            row = session.get(AccountRow, discord_id)
            if row is None:
                raise AccountError(f"No account {discord_id}")
            session.delete(row)

    def remember_name(self, discord_id: str, display_name: str) -> None:
        """Keep the Discord name current after a sign-in (owner excluded)."""
        if discord_id == self.owner_id:
            return
        with Session(self.engine) as session, session.begin():
            row = session.get(AccountRow, discord_id)
            if row is not None and row.display_name != display_name:
                row.display_name = display_name
