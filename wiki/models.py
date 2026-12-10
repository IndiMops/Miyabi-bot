"""Data models of the /characters wiki (plan block C).

An agent is pure data: `Agent` → `Section` → `Page` → `Field`/`Link`. The
builder (`wiki/builder.py`) turns it into Discord embeds, select options and a
route; nothing here imports discord. The same models are meant to become the
schema of the admin panel database and API later (block D).

Validation mirrors the Discord limits the pages must respect, so a broken data
file fails when it is loaded (and in the tests), not when a user opens it.
"""

import re
from typing import Annotated

from pydantic import BaseModel, ConfigDict, model_validator
from pydantic import Field as PydanticField

# Discord limits (https://discord.com/developers/docs/resources/message#embed-object-embed-limits).
EMBED_TITLE_LIMIT = 256
EMBED_DESCRIPTION_LIMIT = 4096
EMBED_FIELDS_LIMIT = 25
FIELD_NAME_LIMIT = 256
FIELD_VALUE_LIMIT = 1024
SELECT_OPTION_LABEL_LIMIT = 100
SELECT_OPTION_DESCRIPTION_LIMIT = 100
BUTTON_LABEL_LIMIT = 80
MAX_PAGE_LINKS = 5  # one row of link buttons

KEY_PATTERN = r"^[A-Za-z][A-Za-z0-9]*$"  # also a Python identifier (navigation keys)
HTTPS_URL_PATTERN = r"^https://\S+$"
HEX_COLOR_PATTERN = r"^#?[0-9A-Fa-f]{6}$"

# Discord attachment links expire; wiki pages must use stable hosting.
_DISCORD_ATTACHMENT = re.compile(r"^https://(media\.discordapp\.net|cdn\.discordapp\.com/attachments)/")

Key = Annotated[str, PydanticField(pattern=KEY_PATTERN, max_length=100)]
HttpsUrl = Annotated[str, PydanticField(pattern=HTTPS_URL_PATTERN, max_length=2048)]
HexColor = Annotated[str, PydanticField(pattern=HEX_COLOR_PATTERN)]
NonEmpty = Annotated[str, PydanticField(min_length=1)]


def pages_label(count: int) -> str:
    """Return "N сторінка/сторінки/сторінок" with the right Ukrainian plural."""
    last_two_digits = count % 100
    last_digit = count % 10
    if last_digit == 1 and last_two_digits != 11:
        word = "сторінка"
    elif 2 <= last_digit <= 4 and not 12 <= last_two_digits <= 14:
        word = "сторінки"
    else:
        word = "сторінок"
    return f"{count} {word}"


def page_title(section_label: str, page_name: str, index: int, count: int) -> str:
    """Full page title; the "— i/n" number appears only in multi-page sections."""
    number = f" — {index}/{count}" if count > 1 else ""
    return f"{section_label}: {page_name}{number}"


class _Model(BaseModel):
    # Unknown keys are errors (typos in data files must not pass silently),
    # and loaded data is immutable.
    model_config = ConfigDict(extra="forbid", frozen=True, str_strip_whitespace=False)


def _check_image(url: str | None) -> None:
    if url and _DISCORD_ATTACHMENT.match(url):
        raise ValueError(f"Discord attachment links expire; use stable hosting: {url}")


class Field(_Model):
    """One embed field."""

    name: Annotated[str, PydanticField(min_length=1, max_length=FIELD_NAME_LIMIT)]
    value: Annotated[str, PydanticField(min_length=1, max_length=FIELD_VALUE_LIMIT)]
    inline: bool = False


class Link(_Model):
    """A link button under a page."""

    label: Annotated[str, PydanticField(min_length=1, max_length=BUTTON_LABEL_LIMIT)]
    url: HttpsUrl


class Page(_Model):
    """One embed page; `name` is the short page name, the section adds the full title."""

    name: NonEmpty
    description: Annotated[str, PydanticField(max_length=EMBED_DESCRIPTION_LIMIT)] | None = None
    fields: Annotated[list[Field], PydanticField(max_length=EMBED_FIELDS_LIMIT)] = []
    image: HttpsUrl | None = None
    links: Annotated[list[Link], PydanticField(max_length=MAX_PAGE_LINKS)] = []

    @model_validator(mode="after")
    def _check(self) -> "Page":
        _check_image(self.image)
        if not (self.description or self.fields or self.image):
            raise ValueError(f"Page {self.name!r} has no description, fields or image")
        return self


class Section(_Model):
    """A select-menu tab of an agent with its paginated pages."""

    key: Key
    label: Annotated[str, PydanticField(min_length=1, max_length=SELECT_OPTION_LABEL_LIMIT)]
    summary: NonEmpty
    pages: Annotated[list[Page], PydanticField(min_length=1)]

    @property
    def tab_description(self) -> str:
        return f"{self.summary} — {pages_label(len(self.pages))}"

    def title(self, index: int) -> str:
        """Full title of the page at 1-based `index`."""
        return page_title(self.label, self.pages[index - 1].name, index, len(self.pages))

    @model_validator(mode="after")
    def _check(self) -> "Section":
        if len(self.tab_description) > SELECT_OPTION_DESCRIPTION_LIMIT:
            raise ValueError(
                f"Section {self.key}: tab description is {len(self.tab_description)} "
                f"characters, the limit is {SELECT_OPTION_DESCRIPTION_LIMIT}"
            )
        for index in range(1, len(self.pages) + 1):
            if len(self.title(index)) > EMBED_TITLE_LIMIT:
                raise ValueError(f"Section {self.key}: page {index} title is too long")
        return self


class Agent(_Model):
    """One agent of the /characters wiki."""

    key: Key
    name: NonEmpty  # Ukrainian display name, also the route display name
    attribute: Key  # attribute key, e.g. "ether" (config.json → bot.color.attribute_colors)
    aliases: list[NonEmpty] = []  # extra search terms for /characters agent:

    # Facts used by the attribute list and, later, filters (optional for now).
    rank: str | None = None
    specialty: str | None = None
    faction: str | None = None

    # Look of the agent's pages.
    color: HexColor | None = None  # defaults to the attribute color
    author_name: NonEmpty
    author_icon_url: HttpsUrl | None = None
    thumbnail_url: HttpsUrl | None = None
    wiki_url: HttpsUrl | None = None

    # Entry in its attribute's agent list.
    list_label: Annotated[str, PydanticField(min_length=1, max_length=SELECT_OPTION_LABEL_LIMIT)]
    list_summary: Annotated[str, PydanticField(min_length=1, max_length=FIELD_VALUE_LIMIT)]
    list_emoji: str | None = None
    # Field name on the attribute page when it differs from `list_label`.
    list_title: Annotated[str, PydanticField(min_length=1, max_length=FIELD_NAME_LIMIT - 64)] | None = None
    placeholder: Annotated[str, PydanticField(min_length=1, max_length=150)]

    sections: Annotated[list[Section], PydanticField(min_length=1, max_length=24)]

    @model_validator(mode="after")
    def _check(self) -> "Agent":
        _check_image(self.thumbnail_url)
        keys = [section.key for section in self.sections]
        duplicates = sorted({key for key in keys if keys.count(key) > 1})
        if duplicates:
            raise ValueError(f"Agent {self.key}: duplicate section keys {duplicates}")
        if self.key in keys:
            raise ValueError(f"Agent {self.key}: a section key equals the agent key")
        return self


class Attribute(_Model):
    """An attribute branch of /characters: a list page of its agents."""

    key: Key  # e.g. "ether"; agents refer to it, config.json holds its color
    label: Annotated[str, PydanticField(min_length=1, max_length=SELECT_OPTION_LABEL_LIMIT)]
    emoji: str | None = None
    description: Annotated[str, PydanticField(min_length=1, max_length=EMBED_DESCRIPTION_LIMIT)]
    list_heading: Annotated[str, PydanticField(min_length=1, max_length=FIELD_NAME_LIMIT)]
    placeholder: Annotated[str, PydanticField(min_length=1, max_length=150)]
    shortcut_label: Annotated[str, PydanticField(min_length=1, max_length=BUTTON_LABEL_LIMIT)]
    thumbnail_url: HttpsUrl | None = None
    image_url: HttpsUrl | None = None

    @property
    def node_key(self) -> str:
        """Navigation key of the attribute page, e.g. "EtherCharacters"."""
        return f"{self.key[0].upper()}{self.key[1:]}Characters"

    @model_validator(mode="after")
    def _check(self) -> "Attribute":
        _check_image(self.thumbnail_url)
        _check_image(self.image_url)
        return self
