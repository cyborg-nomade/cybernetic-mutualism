"""Verify Markdown validation, rendering, and WordPress payload behavior."""

from __future__ import annotations

import tempfile
import unittest
from datetime import UTC, datetime, timedelta
from pathlib import Path
from unittest.mock import call, patch

from scripts.publish_wordpress import (
    build_payload,
    load_document,
    render_html,
    upsert_post,
)


class PublishWordPressTests(unittest.TestCase):
    """Test publication behavior without contacting WordPress."""

    def write_document(self, contents: str) -> Path:
        """Write a temporary Markdown source and return its path."""
        temporary_directory = tempfile.TemporaryDirectory()
        self.addCleanup(temporary_directory.cleanup)
        path = Path(temporary_directory.name) / "post.md"
        path.write_text(contents, encoding="utf-8")
        return path

    def test_load_document_parses_toml_front_matter(self) -> None:
        """Valid TOML front matter should become document metadata."""
        path = self.write_document(
            """+++
title = "a title"
slug = "a-title"
status = "draft"
+++

# hello
"""
        )

        document = load_document(path)

        self.assertEqual(document.metadata["title"], "a title")
        self.assertEqual(document.metadata["slug"], "a-title")
        self.assertIn("# hello", document.markdown_body)

    def test_build_payload_renders_html_and_overrides_status(self) -> None:
        """Payload construction should render Markdown and honor an override."""
        path = self.write_document(
            """+++
title = "a title"
slug = "a-title"
status = "draft"
category_ids = [1, 2]
+++

This is **important**.
"""
        )

        payload = build_payload(load_document(path), "publish")

        self.assertEqual(payload["status"], "publish")
        self.assertTrue(payload["publicize"])
        self.assertEqual(payload["categories"], [1, 2])
        self.assertIn("<strong>important</strong>", payload["content"])

    def test_draft_payload_does_not_request_social_sharing(self) -> None:
        """Draft posts should never request public social distribution."""
        path = self.write_document(
            """+++
title = "a title"
slug = "a-title"
status = "draft"
+++

text
"""
        )

        self.assertFalse(build_payload(load_document(path))["publicize"])

    def test_schedule_preserves_time_and_requests_sharing_at_publication(self) -> None:
        """A future public post carries its requested time and future status."""
        path = self.write_document(
            '+++\ntitle = "a title"\nslug = "a-title"\n+++\ntext\n'
        )
        when = datetime.now(UTC) + timedelta(days=1)

        payload = build_payload(load_document(path), "publish", publish_at=when)

        self.assertEqual(payload["status"], "future")
        self.assertEqual(payload["date"], when.isoformat())
        self.assertTrue(payload["publicize"])

    def test_schedule_requires_public_status_offset_and_future_time(self) -> None:
        """An invalid schedule should fail before reaching WordPress."""
        path = self.write_document(
            '+++\ntitle = "a title"\nslug = "a-title"\n+++\ntext\n'
        )
        document = load_document(path)
        now = datetime.now(UTC)
        for status, when in (
            ("draft", now + timedelta(days=1)),
            ("publish", (now + timedelta(days=1)).replace(tzinfo=None)),
            ("publish", now - timedelta(days=1)),
        ):
            with (
                self.subTest(status=status, when=when),
                self.assertRaisesRegex(ValueError, "--publish-at"),
            ):
                build_payload(document, status, publish_at=when)

    def test_invalid_slug_is_rejected(self) -> None:
        """A slug outside the repository convention should fail validation."""
        path = self.write_document(
            """+++
title = "a title"
slug = "Not A Slug"
+++

text
"""
        )

        with self.assertRaisesRegex(ValueError, "slug"):
            load_document(path)

    def test_render_html_supports_footnotes(self) -> None:
        """The configured Markdown extensions should render footnotes."""
        rendered = render_html("statement[^1]\n\n[^1]: source")

        self.assertIn("footnote", rendered)
        self.assertIn("source", rendered)

    def test_render_html_omits_leading_level_one_heading(self) -> None:
        """A leading title should not be duplicated in the WordPress body."""
        rendered = render_html("# post title\n\nopening paragraph")

        self.assertNotIn("<h1>", rendered)
        self.assertTrue(rendered.startswith("<p>opening paragraph</p>"))

    def test_render_html_preserves_nonleading_level_one_heading(self) -> None:
        """A later level-one heading should remain part of the post body."""
        rendered = render_html("opening paragraph\n\n# later heading")

        self.assertIn("<h1>later heading</h1>", rendered)

    @patch("scripts.publish_wordpress.api_request")
    def test_new_published_post_requests_social_sharing(self, request) -> None:
        """A newly published post should request one social share."""
        payload = {
            "title": "a title",
            "slug": "a-title",
            "status": "publish",
            "content": "<p>text</p>",
            "publicize": True,
        }
        created = {"ID": 42, "status": "publish", "slug": "a-title"}
        unrelated = {"ID": 41, "status": "draft", "slug": "a-title-2"}
        request.side_effect = [None, {"found": 1, "posts": [unrelated]}, created]

        action, result = upsert_post("123", "token", payload)

        self.assertEqual(action, "created")
        self.assertEqual(result, created)
        self.assertEqual(
            request.call_args_list,
            [
                call(
                    "GET",
                    "https://public-api.wordpress.com/rest/v1.1/sites/123/posts/slug:a-title?context=edit",
                    "token",
                    not_found_ok=True,
                ),
                call(
                    "GET",
                    "https://public-api.wordpress.com/rest/v1.1/sites/123/posts/"
                    "?context=edit&status=publish%2Cprivate%2Cdraft%2Cpending%2Cfuture"
                    "&number=100&page=1",
                    "token",
                ),
                call(
                    "POST",
                    "https://public-api.wordpress.com/rest/v1.1/sites/123/posts/new",
                    "token",
                    payload,
                ),
            ],
        )

    @patch("scripts.publish_wordpress.api_request")
    def test_retried_handoff_leaves_public_post_untouched(self, request) -> None:
        """A retry after WordPress published the closing repost only reads it."""
        post = {"ID": 42, "status": "publish", "slug": "a-title"}
        request.return_value = post
        action, result = upsert_post("123", "token", post, skip_existing_public=True)
        self.assertEqual((action, result), ("already published", post))
        self.assertEqual(request.call_count, 1)
        self.assertEqual(request.call_args.args[0], "GET")

    @patch("scripts.publish_wordpress.api_request")
    def test_editing_published_post_suppresses_duplicate_sharing(self, request) -> None:
        """Editing a public post should not request a duplicate social share."""
        payload = {
            "title": "a title",
            "slug": "a-title",
            "status": "publish",
            "content": "<p>revision</p>",
            "publicize": True,
        }
        existing = {"ID": 42, "status": "publish", "slug": "a-title"}
        updated = existing | {"content": "<p>revision</p>"}
        request.side_effect = [existing, updated]

        action, result = upsert_post("123", "token", payload)

        self.assertEqual(action, "updated")
        self.assertEqual(result, updated)
        update_payload = request.call_args_list[1].args[3]
        self.assertFalse(update_payload["publicize"])

    @patch("scripts.publish_wordpress.api_request")
    def test_schedule_leaves_already_public_post_in_place(self, request) -> None:
        """A retry after publication must not move the post into the future."""
        request.return_value = {"ID": 42, "status": "publish"}

        with self.assertRaisesRegex(ValueError, "already public"):
            upsert_post("123", "token", {"slug": "a-title", "status": "future"})

        request.assert_called_once()

    @patch("scripts.publish_wordpress.api_request")
    def test_approved_revision_can_preserve_a_schedule(self, request) -> None:
        """A missing slug lookup must not duplicate a scheduled post."""
        existing = {
            "ID": 42,
            "slug": "a-title",
            "status": "future",
            "date": "2030-01-01T12:00:00+00:00",
        }
        payload = {"slug": "a-title", "status": "publish", "content": "<p>revision</p>"}
        first_page = [{"slug": f"other-{n}"} for n in range(100)]
        request.side_effect = [
            None,
            {"found": 101, "posts": first_page},
            {"found": 101, "posts": [existing]},
            existing,
        ]

        action, _ = upsert_post("123", "token", payload, keep_schedule=True)

        self.assertEqual(action, "updated")
        self.assertTrue(request.call_args_list[2].args[1].endswith("&page=2"))
        method, url, _token, update = request.call_args_list[3].args
        self.assertEqual(method, "POST")
        self.assertTrue(url.endswith("/posts/42"))
        self.assertEqual(update["status"], "future")
        self.assertEqual(update["date"], existing["date"])
        self.assertEqual(update["content"], "<p>revision</p>")

    @patch("scripts.publish_wordpress.api_request")
    def test_ambiguous_slug_lookup_stops_before_writing(self, request) -> None:
        """Multiple exact matches require a decision before updating WordPress."""
        matches = [{"ID": post_id, "slug": "a-title"} for post_id in (41, 42)]
        request.side_effect = [None, {"found": 2, "posts": matches}]

        with self.assertRaisesRegex(RuntimeError, "multiple posts"):
            upsert_post("123", "token", {"slug": "a-title", "status": "publish"})

        self.assertEqual(request.call_count, 2)

    @patch("scripts.publish_wordpress.api_request")
    def test_publishing_existing_draft_requests_social_sharing(self, request) -> None:
        """The first draft-to-public transition should request social sharing."""
        payload = {
            "title": "a title",
            "slug": "a-title",
            "status": "publish",
            "content": "<p>text</p>",
            "publicize": True,
        }
        existing = {"ID": 42, "status": "draft", "slug": "a-title"}
        published = existing | {"status": "publish"}
        request.side_effect = [existing, published]

        action, _ = upsert_post("123", "token", payload)

        self.assertEqual(action, "updated")
        update_payload = request.call_args_list[1].args[3]
        self.assertTrue(update_payload["publicize"])

    @patch("scripts.publish_wordpress.api_request")
    def test_publishing_handoff_draft_keeps_social_disabled(self, request) -> None:
        """A closing repost must honor explicit suppression during an update."""
        existing = {"ID": 42, "status": "draft", "slug": "a-title"}
        request.side_effect = [existing, existing | {"status": "publish"}]
        payload = {"slug": "a-title", "status": "publish", "publicize": False}

        upsert_post("123", "token", payload)

        self.assertFalse(request.call_args_list[1].args[3]["publicize"])


if __name__ == "__main__":
    unittest.main()
