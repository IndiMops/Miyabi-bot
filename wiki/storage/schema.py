"""Database schema of the wiki content (plan task D1).

Normalized tables mirror the data models in `wiki/models.py`:

    attributes                      one row per attribute and state
    agents ─┬─ agent_aliases        one row per agent and state
            └─ sections ── pages ─┬─ page_fields
                                  └─ page_links

Every agent and attribute exists in up to two states. `draft` is the working
copy that the admin panel edits (the beta bot shows it); `published` is what
users of the stable bot see. Publishing copies the draft tree into the
published one. A state is a separate tree of rows, so the child tables need no
state column of their own.

Rows are written only through `wiki.storage.repository`, which validates the
whole agent with the Pydantic models first (Discord limits span several rows,
for example a page title depends on its section label and page count).

`revisions` is an append-only log of JSON snapshots for history and rollback;
`meta` holds the content versions the bots poll for changes.

Order: attributes by `position`; agents by `key` (the order of the JSON files);
aliases, sections, pages, fields and links by `position` within their parent.
"""

from datetime import UTC, datetime
from enum import StrEnum
from typing import Any

from sqlalchemy import JSON, CheckConstraint, Column, Text, UniqueConstraint
from sqlmodel import Field, Relationship, SQLModel

# Stable constraint names, so SQLite batch migrations can find and drop them.
SQLModel.metadata.naming_convention = {
    "ix": "ix_%(column_0_label)s",
    "uq": "uq_%(table_name)s_%(column_0_N_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}


class State(StrEnum):
    DRAFT = "draft"
    PUBLISHED = "published"


STATE_CHECK = "state IN ('draft', 'published')"


def utcnow() -> datetime:
    return datetime.now(UTC)


class AttributeRow(SQLModel, table=True):
    __tablename__ = "attributes"
    __table_args__ = (
        UniqueConstraint("key", "state"),
        CheckConstraint(STATE_CHECK, name="state"),
    )

    id: int | None = Field(default=None, primary_key=True)
    key: str = Field(index=True)
    state: str
    position: int = 0

    label: str
    emoji: str | None = None
    description: str = Field(sa_type=Text)
    list_heading: str
    placeholder: str
    shortcut_label: str
    thumbnail_url: str | None = None
    image_url: str | None = None

    revision: int = 1  # optimistic locking of the draft
    updated_at: datetime = Field(default_factory=utcnow)
    updated_by: str


class AgentRow(SQLModel, table=True):
    __tablename__ = "agents"
    __table_args__ = (
        UniqueConstraint("key", "state"),
        CheckConstraint(STATE_CHECK, name="state"),
    )

    id: int | None = Field(default=None, primary_key=True)
    key: str = Field(index=True)
    state: str
    name: str
    attribute: str  # attribute key; checked by the repository, not a foreign key,
    #                 because draft and published rows of an attribute differ

    rank: str | None = None
    specialty: str | None = None
    faction: str | None = None

    color: str | None = None
    author_name: str
    author_icon_url: str | None = None
    thumbnail_url: str | None = None
    wiki_url: str | None = None

    list_label: str
    list_summary: str = Field(sa_type=Text)
    list_emoji: str | None = None
    list_title: str | None = None
    placeholder: str

    revision: int = 1
    updated_at: datetime = Field(default_factory=utcnow)
    updated_by: str

    aliases: list["AliasRow"] = Relationship(
        back_populates="agent",
        cascade_delete=True,
        sa_relationship_kwargs={"order_by": "AliasRow.position"},
    )
    sections: list["SectionRow"] = Relationship(
        back_populates="agent",
        cascade_delete=True,
        sa_relationship_kwargs={"order_by": "SectionRow.position"},
    )


class AliasRow(SQLModel, table=True):
    __tablename__ = "agent_aliases"

    id: int | None = Field(default=None, primary_key=True)
    agent_id: int = Field(foreign_key="agents.id", ondelete="CASCADE", index=True)
    position: int
    value: str

    agent: AgentRow = Relationship(back_populates="aliases")


class SectionRow(SQLModel, table=True):
    __tablename__ = "sections"
    __table_args__ = (UniqueConstraint("agent_id", "key"),)

    id: int | None = Field(default=None, primary_key=True)
    agent_id: int = Field(foreign_key="agents.id", ondelete="CASCADE", index=True)
    position: int
    key: str
    label: str
    summary: str

    agent: AgentRow = Relationship(back_populates="sections")
    pages: list["PageRow"] = Relationship(
        back_populates="section",
        cascade_delete=True,
        sa_relationship_kwargs={"order_by": "PageRow.position"},
    )


class PageRow(SQLModel, table=True):
    __tablename__ = "pages"

    id: int | None = Field(default=None, primary_key=True)
    section_id: int = Field(foreign_key="sections.id", ondelete="CASCADE", index=True)
    position: int
    name: str
    description: str | None = Field(default=None, sa_type=Text)
    image: str | None = None

    section: SectionRow = Relationship(back_populates="pages")
    fields: list["FieldRow"] = Relationship(
        back_populates="page",
        cascade_delete=True,
        sa_relationship_kwargs={"order_by": "FieldRow.position"},
    )
    links: list["LinkRow"] = Relationship(
        back_populates="page",
        cascade_delete=True,
        sa_relationship_kwargs={"order_by": "LinkRow.position"},
    )


class FieldRow(SQLModel, table=True):
    __tablename__ = "page_fields"

    id: int | None = Field(default=None, primary_key=True)
    page_id: int = Field(foreign_key="pages.id", ondelete="CASCADE", index=True)
    position: int
    name: str
    value: str = Field(sa_type=Text)
    inline: bool = False

    page: PageRow = Relationship(back_populates="fields")


class LinkRow(SQLModel, table=True):
    __tablename__ = "page_links"

    id: int | None = Field(default=None, primary_key=True)
    page_id: int = Field(foreign_key="pages.id", ondelete="CASCADE", index=True)
    position: int
    label: str
    url: str

    page: PageRow = Relationship(back_populates="links")


class RevisionRow(SQLModel, table=True):
    """Append-only history: a JSON snapshot after every change."""

    __tablename__ = "revisions"

    id: int | None = Field(default=None, primary_key=True)
    kind: str = Field(index=True)  # "agent" | "attribute"
    key: str = Field(index=True)
    action: str  # import | save | publish | unpublish | delete | restore
    snapshot: dict[str, Any] | None = Field(default=None, sa_column=Column(JSON))
    author: str
    created_at: datetime = Field(default_factory=utcnow)


class MetaRow(SQLModel, table=True):
    """Small key-value store, e.g. the content versions polled by the bots."""

    __tablename__ = "meta"

    name: str = Field(primary_key=True)
    value: str


class Role(StrEnum):
    ADMIN = "admin"  # everything: publish, delete, attributes, accounts, history
    EDITOR = "editor"  # agent drafts only (edit and create); never publishes


class AccountRow(SQLModel, table=True):
    """Who may sign in to the admin panel (by Discord user ID) and with which role.

    The owner (`config.json → dev.id`) is always an admin and needs no row.
    """

    __tablename__ = "admin_users"
    __table_args__ = (CheckConstraint("role IN ('admin', 'editor')", name="role"),)

    discord_id: str = Field(primary_key=True)
    role: str
    display_name: str | None = None
    added_by: str
    created_at: datetime = Field(default_factory=utcnow)
