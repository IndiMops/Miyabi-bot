"""The wiki database ↔ the data models (plan task D2).

All reads and writes of wiki content go through `WikiRepository`:

- reads turn rows back into validated `Agent` / `Attribute` models;
- every write validates the whole model first (Pydantic and the cross-agent
  checks of `wiki.loader`), then replaces the rows of that agent or attribute
  in one transaction, so a failed check never leaves partial data;
- drafts and published content are separate row trees (see `schema.py`):
  saving changes the draft, publishing copies the draft into the published
  tree;
- every change is recorded in `revisions` (a JSON snapshot) and bumps the
  content version of the affected state, which the bots poll.
"""

from collections.abc import Callable, Iterable, Sequence
from dataclasses import dataclass, field
from typing import TypeVar

from pydantic import ValidationError
from sqlalchemy import Engine, func
from sqlalchemy.orm import selectinload
from sqlmodel import Session, delete, select

from wiki.loader import WikiContent, WikiDataError, check_agents, check_content
from wiki.models import Agent, Attribute
from wiki.storage.files import dump_model
from wiki.storage.schema import (
    AgentRow,
    AliasRow,
    AttributeRow,
    FieldRow,
    LinkRow,
    MetaRow,
    PageRow,
    RevisionRow,
    SectionRow,
    State,
    utcnow,
)

KIND_AGENT = "agent"
KIND_ATTRIBUTE = "attribute"

T = TypeVar("T")


class ConflictError(WikiDataError):
    """The draft changed since it was read (optimistic locking)."""


class NotFoundError(WikiDataError, LookupError):
    """No agent or attribute with that key in the requested state."""


@dataclass(frozen=True)
class LoadResult:
    content: WikiContent
    # Documents left out by a tolerant load, with the reason.
    problems: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class DocumentStatus:
    kind: str
    key: str
    draft_revision: int | None
    published_revision: int | None

    @property
    def has_unpublished_changes(self) -> bool:
        return self.draft_revision is not None and self.draft_revision != self.published_revision


# ---------------------------------------------------------------- conversion


def attribute_to_row(
    attribute: Attribute, state: State, *, position: int, revision: int, author: str
) -> AttributeRow:
    return AttributeRow(
        key=attribute.key,
        state=state.value,
        position=position,
        label=attribute.label,
        emoji=attribute.emoji,
        description=attribute.description,
        list_heading=attribute.list_heading,
        placeholder=attribute.placeholder,
        shortcut_label=attribute.shortcut_label,
        thumbnail_url=attribute.thumbnail_url,
        image_url=attribute.image_url,
        revision=revision,
        updated_at=utcnow(),
        updated_by=author,
    )


def row_to_attribute(row: AttributeRow) -> Attribute:
    return Attribute.model_validate(
        {
            "key": row.key,
            "label": row.label,
            "emoji": row.emoji,
            "description": row.description,
            "list_heading": row.list_heading,
            "placeholder": row.placeholder,
            "shortcut_label": row.shortcut_label,
            "thumbnail_url": row.thumbnail_url,
            "image_url": row.image_url,
        }
    )


def agent_to_row(agent: Agent, state: State, *, revision: int, author: str) -> AgentRow:
    return AgentRow(
        key=agent.key,
        state=state.value,
        name=agent.name,
        attribute=agent.attribute,
        rank=agent.rank,
        specialty=agent.specialty,
        faction=agent.faction,
        color=agent.color,
        author_name=agent.author_name,
        author_icon_url=agent.author_icon_url,
        thumbnail_url=agent.thumbnail_url,
        wiki_url=agent.wiki_url,
        list_label=agent.list_label,
        list_summary=agent.list_summary,
        list_emoji=agent.list_emoji,
        list_title=agent.list_title,
        placeholder=agent.placeholder,
        revision=revision,
        updated_at=utcnow(),
        updated_by=author,
        aliases=[AliasRow(position=i, value=value) for i, value in enumerate(agent.aliases)],
        sections=[
            SectionRow(
                position=i,
                key=section.key,
                label=section.label,
                summary=section.summary,
                pages=[
                    PageRow(
                        position=j,
                        name=page.name,
                        description=page.description,
                        image=page.image,
                        fields=[
                            FieldRow(position=k, name=f.name, value=f.value, inline=f.inline)
                            for k, f in enumerate(page.fields)
                        ],
                        links=[
                            LinkRow(position=k, label=link.label, url=link.url)
                            for k, link in enumerate(page.links)
                        ],
                    )
                    for j, page in enumerate(section.pages)
                ],
            )
            for i, section in enumerate(agent.sections)
        ],
    )


def row_to_agent(row: AgentRow) -> Agent:
    return Agent.model_validate(
        {
            "key": row.key,
            "name": row.name,
            "attribute": row.attribute,
            "aliases": [alias.value for alias in row.aliases],
            "rank": row.rank,
            "specialty": row.specialty,
            "faction": row.faction,
            "color": row.color,
            "author_name": row.author_name,
            "author_icon_url": row.author_icon_url,
            "thumbnail_url": row.thumbnail_url,
            "wiki_url": row.wiki_url,
            "list_label": row.list_label,
            "list_summary": row.list_summary,
            "list_emoji": row.list_emoji,
            "list_title": row.list_title,
            "placeholder": row.placeholder,
            "sections": [
                {
                    "key": section.key,
                    "label": section.label,
                    "summary": section.summary,
                    "pages": [
                        {
                            "name": page.name,
                            "description": page.description,
                            "image": page.image,
                            "fields": [
                                {"name": f.name, "value": f.value, "inline": f.inline}
                                for f in page.fields
                            ],
                            "links": [{"label": link.label, "url": link.url} for link in page.links],
                        }
                        for page in section.pages
                    ],
                }
                for section in row.sections
            ],
        }
    )


def _agent_tree():
    """Eager loading of an agent's whole row tree (one query per level)."""
    pages = selectinload(AgentRow.sections).selectinload(SectionRow.pages)
    return (
        selectinload(AgentRow.aliases),
        pages.selectinload(PageRow.fields),
        pages.selectinload(PageRow.links),
    )


def _version_name(state: State) -> str:
    return f"version.{state.value}"


# ---------------------------------------------------------------- repository


class WikiRepository:
    def __init__(self, engine: Engine) -> None:
        self.engine = engine

    def session(self) -> Session:
        return Session(self.engine, expire_on_commit=False)

    # -- versions ---------------------------------------------------------

    def version(self, state: State) -> int:
        """Content version of `state`; it grows on every change the bots must see."""
        with self.session() as session:
            row = session.get(MetaRow, _version_name(state))
            return int(row.value) if row else 0

    @staticmethod
    def _bump(session: Session, *states: State) -> None:
        for state in states:
            name = _version_name(state)
            row = session.get(MetaRow, name)
            if row is None:
                session.add(MetaRow(name=name, value="1"))
            else:
                row.value = str(int(row.value) + 1)

    @staticmethod
    def _log(session: Session, kind: str, key: str, action: str, snapshot: dict | None, author: str) -> None:
        session.add(RevisionRow(kind=kind, key=key, action=action, snapshot=snapshot, author=author))

    # -- reading ----------------------------------------------------------

    def is_empty(self) -> bool:
        with self.session() as session:
            agents = session.exec(select(func.count()).select_from(AgentRow)).one()
            attributes = session.exec(select(func.count()).select_from(AttributeRow)).one()
            return agents == 0 and attributes == 0

    def _attribute_rows(self, session: Session, state: State) -> Sequence[AttributeRow]:
        return session.exec(
            select(AttributeRow)
            .where(AttributeRow.state == state.value)
            .order_by(AttributeRow.position, AttributeRow.key)
        ).all()

    def _agent_rows(self, session: Session, state: State) -> Sequence[AgentRow]:
        return session.exec(
            select(AgentRow)
            .where(AgentRow.state == state.value)
            # The order of the JSON files (`<key in lower case>.json`).
            .order_by(func.lower(AgentRow.key))
            .options(*_agent_tree())
        ).all()

    def _agent_row(self, session: Session, key: str, state: State) -> AgentRow | None:
        return session.exec(
            select(AgentRow)
            .where(AgentRow.key == key, AgentRow.state == state.value)
            .options(*_agent_tree())
        ).first()

    def _attribute_row(self, session: Session, key: str, state: State) -> AttributeRow | None:
        return session.exec(
            select(AttributeRow).where(AttributeRow.key == key, AttributeRow.state == state.value)
        ).first()

    def load_content(self, state: State, *, strict: bool = True) -> LoadResult:
        """All attributes and agents of `state`, in menu order.

        Strict mode raises `WikiDataError` on the first invalid document. The
        bots load tolerantly: a document that fails validation or clashes with
        the others is left out and reported in `problems`, the rest still loads.
        """
        with self.session() as session:
            attribute_rows = self._attribute_rows(session, state)
            agent_rows = self._agent_rows(session, state)
            problems: list[str] = []
            attributes = self._convert(attribute_rows, row_to_attribute, "attribute", strict, problems)
            agents = self._convert(agent_rows, row_to_agent, "agent", strict, problems)

        if strict:
            return LoadResult(check_content(attributes, agents))
        accepted: list[Agent] = []
        for agent in agents:
            try:
                check_content(attributes, [*accepted, agent])
            except WikiDataError as error:
                problems.append(f"agent {agent.key}: {error}")
                continue
            accepted.append(agent)
        return LoadResult(check_content(attributes, accepted), problems)

    @staticmethod
    def _convert(
        rows: Iterable[T], convert: Callable, kind: str, strict: bool, problems: list[str]
    ) -> list:
        models = []
        for row in rows:
            try:
                models.append(convert(row))
            except ValidationError as error:
                if strict:
                    raise WikiDataError(f"{kind} {row.key}: invalid data\n{error}") from error
                problems.append(f"{kind} {row.key}: invalid data ({error.error_count()} errors)")
        return models

    def get_agent(self, key: str, state: State = State.DRAFT) -> Agent:
        with self.session() as session:
            row = self._agent_row(session, key, state)
            if row is None:
                raise NotFoundError(f"No {state.value} agent {key!r}")
            return row_to_agent(row)

    def get_attribute(self, key: str, state: State = State.DRAFT) -> Attribute:
        with self.session() as session:
            row = self._attribute_row(session, key, state)
            if row is None:
                raise NotFoundError(f"No {state.value} attribute {key!r}")
            return row_to_attribute(row)

    def statuses(self) -> list[DocumentStatus]:
        """Draft and published revision of every attribute and agent."""
        with self.session() as session:
            result: dict[tuple[str, str], dict[str, int]] = {}
            for kind, model in ((KIND_ATTRIBUTE, AttributeRow), (KIND_AGENT, AgentRow)):
                for key, state, revision in session.exec(
                    select(model.key, model.state, model.revision)
                ).all():
                    result.setdefault((kind, key), {})[state] = revision
        return [
            DocumentStatus(
                kind=kind,
                key=key,
                draft_revision=states.get(State.DRAFT.value),
                published_revision=states.get(State.PUBLISHED.value),
            )
            for (kind, key), states in sorted(result.items())
        ]

    def history(self, kind: str, key: str, limit: int = 50) -> list[RevisionRow]:
        with self.session() as session:
            return list(
                session.exec(
                    select(RevisionRow)
                    .where(RevisionRow.kind == kind, RevisionRow.key == key)
                    .order_by(RevisionRow.id.desc())
                    .limit(limit)
                ).all()
            )

    # -- writing: agents --------------------------------------------------

    def _check_agents_with(self, session: Session, state: State, agent: Agent) -> None:
        """`agent` must fit with the other agents and the attributes of `state`."""
        attributes = [row_to_attribute(row) for row in self._attribute_rows(session, state)]
        others = [row_to_agent(row) for row in self._agent_rows(session, state) if row.key != agent.key]
        check_content(attributes, [*others, agent])

    @staticmethod
    def _replace(session: Session, old, new) -> None:
        if old is not None:
            session.delete(old)
            session.flush()  # free the (key, state) unique slot first
        session.add(new)

    def save_agent(self, agent: Agent, *, author: str, expected_revision: int | None = None) -> int:
        """Save the draft of `agent` (new or changed); return its new draft revision.

        `expected_revision` is the draft revision the editor started from; a
        different current revision raises `ConflictError` (someone else saved).
        """
        with self.session() as session, session.begin():
            current = self._agent_row(session, agent.key, State.DRAFT)
            if expected_revision is not None and (current.revision if current else 0) != expected_revision:
                raise ConflictError(f"Agent {agent.key} was changed by someone else; reload it")
            self._check_agents_with(session, State.DRAFT, agent)
            revision = (current.revision if current else 0) + 1
            self._replace(session, current, agent_to_row(agent, State.DRAFT, revision=revision, author=author))
            self._log(session, KIND_AGENT, agent.key, "save", dump_model(agent), author)
            self._bump(session, State.DRAFT)
            return revision

    def publish_agent(self, key: str, *, author: str) -> None:
        """Make the current draft of agent `key` the published version."""
        with self.session() as session, session.begin():
            draft = self._agent_row(session, key, State.DRAFT)
            if draft is None:
                raise NotFoundError(f"No draft agent {key!r}")
            agent = row_to_agent(draft)
            # Its attribute must be published and no published agent may clash.
            self._check_agents_with(session, State.PUBLISHED, agent)
            published = self._agent_row(session, key, State.PUBLISHED)
            self._replace(
                session,
                published,
                agent_to_row(agent, State.PUBLISHED, revision=draft.revision, author=author),
            )
            self._log(session, KIND_AGENT, key, "publish", dump_model(agent), author)
            self._bump(session, State.PUBLISHED)

    def unpublish_agent(self, key: str, *, author: str) -> None:
        with self.session() as session, session.begin():
            published = self._agent_row(session, key, State.PUBLISHED)
            if published is None:
                raise NotFoundError(f"Agent {key!r} is not published")
            snapshot = dump_model(row_to_agent(published))
            session.delete(published)
            self._log(session, KIND_AGENT, key, "unpublish", snapshot, author)
            self._bump(session, State.PUBLISHED)

    def delete_agent(self, key: str, *, author: str) -> None:
        """Delete the draft and the published version; the history keeps the last draft."""
        with self.session() as session, session.begin():
            draft = self._agent_row(session, key, State.DRAFT)
            published = self._agent_row(session, key, State.PUBLISHED)
            if draft is None and published is None:
                raise NotFoundError(f"No agent {key!r}")
            snapshot = dump_model(row_to_agent(draft if draft is not None else published))
            for row in (draft, published):
                if row is not None:
                    session.delete(row)
            self._log(session, KIND_AGENT, key, "delete", snapshot, author)
            self._bump(session, State.DRAFT, State.PUBLISHED)

    # -- writing: attributes ----------------------------------------------

    def save_attribute(
        self,
        attribute: Attribute,
        *,
        author: str,
        position: int | None = None,
        expected_revision: int | None = None,
    ) -> int:
        """Save the draft of `attribute`; a new one goes to the end of the menu."""
        with self.session() as session, session.begin():
            current = self._attribute_row(session, attribute.key, State.DRAFT)
            if expected_revision is not None and (current.revision if current else 0) != expected_revision:
                raise ConflictError(f"Attribute {attribute.key} was changed by someone else; reload it")
            if position is None:
                if current is not None:
                    position = current.position
                else:
                    last = session.exec(select(func.max(AttributeRow.position))).one()
                    position = (last if last is not None else -1) + 1
            attributes = [
                row_to_attribute(row)
                for row in self._attribute_rows(session, State.DRAFT)
                if row.key != attribute.key
            ]
            agents = [row_to_agent(row) for row in self._agent_rows(session, State.DRAFT)]
            check_content([*attributes, attribute], agents)
            revision = (current.revision if current else 0) + 1
            self._replace(
                session,
                current,
                attribute_to_row(attribute, State.DRAFT, position=position, revision=revision, author=author),
            )
            self._log(session, KIND_ATTRIBUTE, attribute.key, "save", dump_model(attribute), author)
            self._bump(session, State.DRAFT)
            return revision

    def publish_attribute(self, key: str, *, author: str) -> None:
        with self.session() as session, session.begin():
            draft = self._attribute_row(session, key, State.DRAFT)
            if draft is None:
                raise NotFoundError(f"No draft attribute {key!r}")
            attribute = row_to_attribute(draft)
            published = self._attribute_row(session, key, State.PUBLISHED)
            self._replace(
                session,
                published,
                attribute_to_row(
                    attribute,
                    State.PUBLISHED,
                    position=draft.position,
                    revision=draft.revision,
                    author=author,
                ),
            )
            self._log(session, KIND_ATTRIBUTE, key, "publish", dump_model(attribute), author)
            self._bump(session, State.PUBLISHED)

    def _agents_using(self, session: Session, key: str, states: Iterable[State]) -> list[str]:
        return sorted(
            {
                row.key
                for row in session.exec(
                    select(AgentRow).where(
                        AgentRow.attribute == key,
                        AgentRow.state.in_([state.value for state in states]),
                    )
                ).all()
            }
        )

    def unpublish_attribute(self, key: str, *, author: str) -> None:
        with self.session() as session, session.begin():
            published = self._attribute_row(session, key, State.PUBLISHED)
            if published is None:
                raise NotFoundError(f"Attribute {key!r} is not published")
            users = self._agents_using(session, key, [State.PUBLISHED])
            if users:
                raise WikiDataError(f"Attribute {key!r} has published agents: {', '.join(users)}")
            snapshot = dump_model(row_to_attribute(published))
            session.delete(published)
            self._log(session, KIND_ATTRIBUTE, key, "unpublish", snapshot, author)
            self._bump(session, State.PUBLISHED)

    def delete_attribute(self, key: str, *, author: str) -> None:
        with self.session() as session, session.begin():
            rows = [self._attribute_row(session, key, state) for state in State]
            if all(row is None for row in rows):
                raise NotFoundError(f"No attribute {key!r}")
            users = self._agents_using(session, key, State)
            if users:
                raise WikiDataError(f"Attribute {key!r} is used by agents: {', '.join(users)}")
            snapshot = dump_model(row_to_attribute(next(row for row in rows if row is not None)))
            for row in rows:
                if row is not None:
                    session.delete(row)
            self._log(session, KIND_ATTRIBUTE, key, "delete", snapshot, author)
            self._bump(session, State.DRAFT, State.PUBLISHED)

    def reorder_attributes(self, keys: Sequence[str], *, author: str) -> None:
        """Set the menu order of the attributes (drafts; publish to apply)."""
        with self.session() as session, session.begin():
            rows = {row.key: row for row in self._attribute_rows(session, State.DRAFT)}
            if sorted(keys) != sorted(rows):
                raise WikiDataError("The new order must list every draft attribute exactly once")
            for position, key in enumerate(keys):
                row = rows[key]
                if row.position != position:
                    row.position = position
                    row.revision += 1
                    row.updated_at = utcnow()
                    row.updated_by = author
            self._bump(session, State.DRAFT)

    # -- history ----------------------------------------------------------

    def restore(self, revision_id: int, *, author: str) -> int:
        """Load a history snapshot back into the draft; return the new draft revision."""
        with self.session() as session:
            entry = session.get(RevisionRow, revision_id)
        if entry is None or entry.snapshot is None:
            raise NotFoundError(f"No restorable revision {revision_id}")
        if entry.kind == KIND_AGENT:
            return self.save_agent(Agent.model_validate(entry.snapshot), author=author)
        return self.save_attribute(Attribute.model_validate(entry.snapshot), author=author)

    # -- bulk import / export ---------------------------------------------

    def import_content(
        self,
        content: WikiContent,
        *,
        author: str = "import",
        publish: bool = True,
        replace: bool = False,
    ) -> None:
        """Load content (for example `wiki/content/`) into the database.

        The database must be empty unless `replace` is set, which removes all
        current drafts and published content first (the history stays).
        """
        check_content(list(content.attributes), check_agents(content.agents))
        states = [State.DRAFT, State.PUBLISHED] if publish else [State.DRAFT]
        with self.session() as session, session.begin():
            has_content = (
                session.exec(select(func.count()).select_from(AgentRow)).one()
                or session.exec(select(func.count()).select_from(AttributeRow)).one()
            )
            if has_content:
                if not replace:
                    raise WikiDataError("The database already has content; use replace to overwrite it")
                for row in session.exec(select(AgentRow)).all():
                    session.delete(row)
                session.exec(delete(AttributeRow))
                session.flush()
            for position, attribute in enumerate(content.attributes):
                for state in states:
                    session.add(
                        attribute_to_row(attribute, state, position=position, revision=1, author=author)
                    )
                self._log(session, KIND_ATTRIBUTE, attribute.key, "import", dump_model(attribute), author)
            for agent in content.agents:
                for state in states:
                    session.add(agent_to_row(agent, state, revision=1, author=author))
                self._log(session, KIND_AGENT, agent.key, "import", dump_model(agent), author)
            self._bump(session, *states)

    def export_content(self, state: State = State.PUBLISHED) -> WikiContent:
        """All content of `state`, validated strictly (for JSON files and backups)."""
        return self.load_content(state, strict=True).content
