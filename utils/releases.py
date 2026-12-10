"""Published GitHub releases of the bot, cached in memory for /changelog.

The cache is refreshed in the background (cogs/information/changelog.py);
autocomplete only reads it and never makes HTTP requests. Draft releases are
not visible to the unauthenticated GitHub API, so only published ones appear.
"""

import re
from dataclasses import dataclass
from datetime import datetime
from urllib.parse import urlparse

import aiohttp

from utils.logger import logger

GITHUB_API = "https://api.github.com"
REQUEST_TIMEOUT = aiohttp.ClientTimeout(total=15)
MAX_RELEASES = 30


@dataclass(frozen=True)
class Release:
    tag: str  # e.g. "v0.3.0"
    name: str
    body: str  # Markdown
    url: str
    published_at: datetime | None


def repo_slug(github_url: str) -> str:
    """'https://github.com/Owner/Repo' -> 'Owner/Repo'."""
    parts = [part for part in urlparse(github_url).path.split("/") if part]
    if len(parts) < 2:
        raise ValueError(f"Not a GitHub repository URL: {github_url!r}")
    return f"{parts[0]}/{parts[1].removesuffix('.git')}"


def parse_releases(payload: list[dict]) -> list[Release]:
    """Published, non-draft releases from the GitHub API, newest first."""
    releases = []
    for item in payload:
        if item.get("draft"):
            continue
        published = item.get("published_at")
        releases.append(
            Release(
                tag=item["tag_name"],
                name=item.get("name") or item["tag_name"],
                body=item.get("body") or "",
                url=item["html_url"],
                published_at=(
                    datetime.fromisoformat(published)
                    if published
                    else None
                ),
            )
        )
    return releases


def normalize_tag(value: str) -> str:
    value = value.strip()
    return value if value.lower().startswith("v") else f"v{value}"


class ReleaseCache:
    def __init__(self, repo: str) -> None:
        self.repo = repo
        self._releases: list[Release] = []

    @property
    def releases(self) -> list[Release]:
        return list(self._releases)

    def set(self, releases: list[Release]) -> None:
        self._releases = list(releases)

    def get(self, version: str) -> Release | None:
        tag = normalize_tag(version).lower()
        return next((r for r in self._releases if r.tag.lower() == tag), None)

    def latest(self) -> Release | None:
        return self._releases[0] if self._releases else None

    def search(self, query: str, limit: int = 25) -> list[Release]:
        query = query.strip().lower().removeprefix("v")
        matches = [r for r in self._releases if query in r.tag.lower()]
        return matches[:limit]

    async def refresh(self, session: aiohttp.ClientSession) -> bool:
        """Fetch the releases; keep the old cache on failure. Never raises."""
        url = f"{GITHUB_API}/repos/{self.repo}/releases?per_page={MAX_RELEASES}"
        headers = {
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "Miyabi-bot",
        }
        try:
            async with session.get(url, headers=headers, timeout=REQUEST_TIMEOUT) as response:
                if response.status != 200:
                    logger.warning(f"GitHub releases request failed: HTTP {response.status}")
                    return False
                payload = await response.json()
        except (aiohttp.ClientError, TimeoutError, ValueError) as error:
            logger.warning(f"GitHub releases request failed: {type(error).__name__}")
            return False
        self.set(parse_releases(payload))
        logger.info(f"Release cache refreshed: {len(self._releases)} releases")
        return True


_HEADING = re.compile(r"^(#{1,6})\s+(.*)$")


def release_notes_to_discord(body: str, limit: int) -> str:
    """Release Markdown for an embed description.

    The top-level `# Title` is dropped (the embed has a title), other headings
    become bold lines, and the text is cut at a line break to fit `limit`.
    """
    lines = []
    for line in body.replace("\r\n", "\n").split("\n"):
        match = _HEADING.match(line)
        if match:
            level, text = len(match.group(1)), match.group(2).strip()
            if level == 1:
                continue
            line = f"**{text}**"
        lines.append(line)
    text = re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()
    if len(text) <= limit:
        return text
    cut = text.rfind("\n", 0, limit - 1)
    return text[: cut if cut > 0 else limit - 1].rstrip() + "\n…"
