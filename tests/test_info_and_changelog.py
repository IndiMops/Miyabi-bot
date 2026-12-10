"""Tests for /info (live stats, link buttons) and /changelog (release cache)."""

import asyncio
import unittest
from datetime import UTC, datetime
from unittest.mock import MagicMock

import discord

from cogs.information.changelog import resolve_release
from embeds.information.changelog import DESCRIPTION_LIMIT, build_changelog_embed
from embeds.information.info import (
    BotStats,
    InfoLink,
    build_info_embed,
    build_info_view,
    get_info_links,
)
from utils.releases import (
    Release,
    ReleaseCache,
    parse_releases,
    release_notes_to_discord,
    repo_slug,
)


def make_release(tag: str, body: str = "## Highlights\n- item") -> Release:
    return Release(
        tag=tag,
        name=tag,
        body=body,
        url=f"https://github.com/IndiMops/Miyabi-bot/releases/tag/{tag}",
        published_at=datetime(2026, 12, 10, tzinfo=UTC),
    )


class InfoTests(unittest.TestCase):
    def test_embed_shows_live_stats_and_release_link(self) -> None:
        stats = BotStats(
            version="0.3.0",
            guild_count=12,
            latency_ms=42,
            started_at=datetime(2026, 12, 10, tzinfo=UTC),
            command_count=4,
        )
        embed = build_info_embed(stats)
        fields = {field.name: field.value for field in embed.fields}

        self.assertIn("/releases/tag/v0.3.0", fields["Версія"])
        self.assertEqual(fields["Сервери"], "12")
        self.assertEqual(fields["Затримка"], "42 мс")
        self.assertIn("<t:", fields["Працює"])
        self.assertNotIn("⠀", fields)  # no empty alignment fields

    def test_unknown_latency_and_start_are_dashes(self) -> None:
        stats = BotStats("0.3.0", 0, None, None, 0)
        fields = {field.name: field.value for field in build_info_embed(stats).fields}
        self.assertEqual(fields["Затримка"], "—")
        self.assertEqual(fields["Працює"], "з —")

    def test_configured_links_resolve_to_https_urls(self) -> None:
        links = get_info_links()
        self.assertTrue(links)
        for link in links:
            with self.subTest(link=link.label):
                self.assertTrue(link.url.startswith("https://"))

    def test_unavailable_links_are_disabled_and_come_last(self) -> None:
        async def build():
            return build_info_view(
                [
                    InfoLink("Soon", "https://example.com/a", None, False),
                    InfoLink("Live", "https://example.com/b", None, True),
                ]
            )

        view = asyncio.run(build())
        buttons = [item for item in view.children if isinstance(item, discord.ui.Button)]
        self.assertEqual([button.label for button in buttons], ["Live", "Soon (скоро)"])
        self.assertEqual([button.disabled for button in buttons], [False, True])

    def test_link_buttons_fit_discord_rows(self) -> None:
        async def build():
            return build_info_view()

        view = asyncio.run(build())
        rows: dict[int, int] = {}
        for item in view.children:
            rows[item.row] = rows.get(item.row, 0) + 1
        self.assertTrue(all(count <= 5 for count in rows.values()))
        self.assertLessEqual(len(rows), 5)


class ReleaseParsingTests(unittest.TestCase):
    def test_repo_slug(self) -> None:
        self.assertEqual(
            repo_slug("https://github.com/IndiMops/Miyabi-bot"), "IndiMops/Miyabi-bot"
        )
        self.assertEqual(repo_slug("https://github.com/a/b.git/"), "a/b")
        with self.assertRaises(ValueError):
            repo_slug("https://github.com/only-owner")

    def test_drafts_are_skipped(self) -> None:
        payload = [
            {"tag_name": "v0.4.0", "draft": True, "html_url": "x"},
            {
                "tag_name": "v0.3.0",
                "name": "v0.3.0",
                "body": "notes",
                "html_url": "https://github.com/r/releases/tag/v0.3.0",
                "published_at": "2026-12-10T08:58:23Z",
                "draft": False,
            },
        ]
        releases = parse_releases(payload)
        self.assertEqual([release.tag for release in releases], ["v0.3.0"])
        self.assertEqual(releases[0].published_at.year, 2026)

    def test_headings_become_bold_and_title_is_dropped(self) -> None:
        text = release_notes_to_discord(
            "# Miyabi Bot v0.3.0\n\nIntro\n\n## Highlights\n\n### 📖 Agents\n- item", 4000
        )
        self.assertNotIn("Miyabi Bot v0.3.0", text)
        self.assertIn("**Highlights**", text)
        self.assertIn("**📖 Agents**", text)
        self.assertNotIn("#", text)

    def test_long_notes_are_cut_at_a_line_break(self) -> None:
        body = "\n".join(f"- line {index}" for index in range(2000))
        text = release_notes_to_discord(body, 500)
        self.assertLessEqual(len(text), 500)
        self.assertTrue(text.endswith("\n…"))

    def test_changelog_embed_fits_discord_limit(self) -> None:
        release = make_release("v0.3.0", body="x\n" * 5000)
        embed = build_changelog_embed(release, note="note")
        self.assertLessEqual(len(embed.description), 4096)
        self.assertLessEqual(DESCRIPTION_LIMIT, 4096)


class ReleaseCacheTests(unittest.TestCase):
    def setUp(self) -> None:
        self.cache = ReleaseCache("IndiMops/Miyabi-bot")
        self.cache.set([make_release("v0.3.0"), make_release("v0.2.0"), make_release("v0.1.2")])

    def test_get_accepts_version_with_or_without_v(self) -> None:
        self.assertEqual(self.cache.get("0.2.0").tag, "v0.2.0")
        self.assertEqual(self.cache.get("V0.2.0").tag, "v0.2.0")
        self.assertIsNone(self.cache.get("9.9.9"))

    def test_search_filters_by_tag(self) -> None:
        self.assertEqual([r.tag for r in self.cache.search("0.2")], ["v0.2.0"])
        self.assertEqual(len(self.cache.search("")), 3)

    def test_running_version_is_the_default(self) -> None:
        release, note = resolve_release(self.cache, None, "0.2.0")
        self.assertEqual(release.tag, "v0.2.0")
        self.assertIsNone(note)

    def test_unreleased_running_version_falls_back_to_latest(self) -> None:
        release, note = resolve_release(self.cache, None, "0.4.0")
        self.assertEqual(release.tag, "v0.3.0")
        self.assertIn("v0.4.0", note)

    def test_requested_missing_version_returns_none(self) -> None:
        self.assertEqual(resolve_release(self.cache, "0.9.9", "0.3.0"), (None, None))

    def test_failed_refresh_keeps_old_cache(self) -> None:
        response = MagicMock()
        response.status = 503

        class Context:
            async def __aenter__(self):
                return response

            async def __aexit__(self, *args):
                return False

        session = MagicMock()
        session.get.return_value = Context()

        ok = asyncio.run(self.cache.refresh(session))
        self.assertFalse(ok)
        self.assertEqual(len(self.cache.releases), 3)


if __name__ == "__main__":
    unittest.main()
