#!/usr/bin/env python3
"""Render a Markdown document and upsert it through the WordPress.com API."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import tomllib
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any

import markdown

DEFAULT_SITE_ID = "109675820"
API_ROOT = "https://public-api.wordpress.com/rest/v1.1/sites"
ALLOWED_STATUSES = {"draft", "pending", "private", "publish"}
SLUG_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LEADING_H1_PATTERN = re.compile(r"\A<h1(?:\s[^>]*)?>.*?</h1>\s*", re.DOTALL)
HTTP_NOT_FOUND = 404
POST_LIST_PAGE_SIZE = 100


@dataclass(frozen=True)
class Document:
    """Store a validated publication source and its parsed front matter."""

    path: Path
    metadata: dict[str, Any]
    markdown_body: str


def find_front_matter_end(path: Path, lines: list[str]) -> int:
    """Return the line index that closes a TOML front-matter block."""
    try:
        return next(
            index
            for index, line in enumerate(lines[1:], start=1)
            if line.strip() == "+++"
        )
    except StopIteration as error:
        raise ValueError(f"{path}: TOML front matter has no closing +++") from error


def validate_required_text_fields(path: Path, metadata: dict[str, Any]) -> None:
    """Require nonempty title and slug strings in publication metadata."""
    for required in ("title", "slug"):
        value = metadata.get(required)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{path}: front matter field {required!r} is required")


def validate_document_metadata(path: Path, metadata: dict[str, Any]) -> None:
    """Validate every supported publication front-matter field."""
    validate_required_text_fields(path, metadata)
    slug = metadata["slug"]
    if not SLUG_PATTERN.fullmatch(slug):
        raise ValueError(
            f"{path}: slug must contain lowercase letters, digits, and single hyphens"
        )

    status = metadata.get("status", "draft")
    if status not in ALLOWED_STATUSES:
        raise ValueError(
            f"{path}: status must be one of {', '.join(sorted(ALLOWED_STATUSES))}"
        )

    for field in ("category_ids", "tag_ids"):
        value = metadata.get(field, [])
        if not isinstance(value, list) or not all(
            isinstance(item, int) and item > 0 for item in value
        ):
            raise ValueError(f"{path}: {field} must be a list of positive integers")


def load_document(path: Path) -> Document:
    """Load and validate TOML front matter and Markdown body from *path*."""
    raw_document = path.read_text(encoding="utf-8")
    lines = raw_document.splitlines()
    if not lines or lines[0].strip() != "+++":
        raise ValueError(f"{path}: expected TOML front matter starting with +++")

    closing_index = find_front_matter_end(path, lines)
    metadata = tomllib.loads("\n".join(lines[1:closing_index]))
    validate_document_metadata(path, metadata)
    markdown_body = "\n".join(lines[closing_index + 1 :]).strip() + "\n"
    return Document(path=path, metadata=metadata, markdown_body=markdown_body)


def render_html(markdown_body: str) -> str:
    """Render repository Markdown into WordPress-ready HTML."""
    rendered = markdown.markdown(
        markdown_body,
        extensions=["extra", "sane_lists", "smarty"],
        output_format="html",
    )
    # WordPress renders the post title separately. A leading level-one heading
    # is useful in the canonical Markdown document but would duplicate that
    # title in the published body.
    return LEADING_H1_PATTERN.sub("", rendered, count=1)


def build_payload(
    document: Document,
    status_override: str | None = None,
    *,
    publish_at: datetime | None = None,
) -> dict[str, Any]:
    """Build a WordPress.com REST API post payload."""
    status = status_override or document.metadata.get("status", "draft")
    if status not in ALLOWED_STATUSES:
        raise ValueError(f"unsupported WordPress status: {status}")
    if publish_at is not None and (
        status != "publish"
        or publish_at.utcoffset() is None
        or publish_at <= datetime.now(UTC) + timedelta(minutes=1)
    ):
        raise ValueError(
            "--publish-at requires publish status and a timezone-aware date "
            "more than one minute in the future"
        )

    payload: dict[str, Any] = {
        "title": document.metadata["title"],
        "slug": document.metadata["slug"],
        "status": status,
        "content": render_html(document.markdown_body),
        # Request Jetpack Social when the post first goes live.
        "publicize": status == "publish",
    }
    if publish_at is not None:
        payload["date"] = publish_at.isoformat()
        payload["status"] = "future"

    for source, target in (
        ("excerpt", "excerpt"),
        ("category_ids", "categories"),
        ("tag_ids", "tags"),
    ):
        value = document.metadata.get(source)
        if value:
            payload[target] = value

    return payload


def api_request(
    method: str,
    url: str,
    token: str,
    payload: dict[str, Any] | None = None,
    *,
    not_found_ok: bool = False,
) -> Any:
    """Make an authenticated JSON request and return the decoded response."""
    body = json.dumps(payload).encode("utf-8") if payload is not None else None
    request = urllib.request.Request(
        url,
        data=body,
        method=method,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "cybernetic-mutualism-publisher/1.0",
        },
    )

    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        if error.code == HTTP_NOT_FOUND and not_found_ok:
            return None
        response_body = error.read().decode("utf-8", errors="replace")
        raise RuntimeError(
            f"WordPress API returned HTTP {error.code}: {response_body}"
        ) from error
    except urllib.error.URLError as error:
        raise RuntimeError(f"could not reach WordPress API: {error.reason}") from error


def find_existing_post(
    posts_url: str,
    token: str,
    slug: str,
) -> dict[str, Any] | None:
    """Resolve a post by exact slug, including scheduled and private drafts."""
    encoded_slug = urllib.parse.quote(slug, safe="")
    existing: dict[str, Any] | None = api_request(
        "GET",
        f"{posts_url}/slug:{encoded_slug}?context=edit",
        token,
        not_found_ok=True,
    )
    if existing is not None:
        return existing

    # The single-slug endpoint can return 404 for a scheduled post even with
    # edit context. The authenticated collection can explicitly include it.
    page = 1
    matches: list[dict[str, Any]] = []
    while True:
        query = urllib.parse.urlencode(
            {
                "context": "edit",
                "status": "publish,private,draft,pending,future",
                "number": POST_LIST_PAGE_SIZE,
                "page": page,
            }
        )
        listing = api_request("GET", f"{posts_url}/?{query}", token)
        matches.extend(post for post in listing["posts"] if post["slug"] == slug)
        if page * POST_LIST_PAGE_SIZE >= listing["found"]:
            break
        page += 1

    if len(matches) > 1:
        raise RuntimeError(f"WordPress returned multiple posts with slug {slug!r}")
    return next(iter(matches), None)


def upsert_post(
    site_id: str,
    token: str,
    payload: dict[str, Any],
    *,
    keep_schedule: bool = False,
    skip_existing_public: bool = False,
) -> tuple[str, dict[str, Any]]:
    """Create or update a post, using its slug as the stable identity."""
    posts_url = f"{API_ROOT}/{urllib.parse.quote(site_id, safe='')}/posts"
    existing = find_existing_post(posts_url, token, payload["slug"])

    request_payload = payload.copy()
    if existing:
        post_id = existing["ID"]
        if (
            skip_existing_public
            and payload["status"] == "publish"
            and existing.get("status") == "publish"
        ):
            return "already published", existing
        if payload["status"] == "future" and existing.get("status") == "publish":
            raise ValueError("cannot schedule a post that is already public")
        if (
            keep_schedule
            and payload["status"] == "publish"
            and existing.get("status") == "future"
        ):
            request_payload["status"] = "future"
            request_payload["date"] = existing["date"]
        # Jetpack Social should run exactly once: on the first transition from
        # a non-public status to publish. Ordinary edits must not create a
        # second Facebook post.
        request_payload["publicize"] = (
            payload.get("publicize", True)
            and payload["status"] in {"publish", "future"}
            and existing.get("status") != "publish"
        )
        result = api_request("POST", f"{posts_url}/{post_id}", token, request_payload)
        return "updated", result

    result = api_request("POST", f"{posts_url}/new", token, request_payload)
    return "created", result


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line parser for the publication workflow."""
    parser = argparse.ArgumentParser(
        description="Render Markdown and create or update a WordPress.com post by slug."
    )
    parser.add_argument("path", type=Path, help="Markdown document to publish")
    parser.add_argument(
        "--status",
        choices=sorted(ALLOWED_STATUSES),
        help="override the status declared in front matter",
    )
    parser.add_argument(
        "--publish-at",
        type=datetime.fromisoformat,
        help="schedule publication at a future ISO 8601 time with a UTC offset",
    )
    parser.add_argument(
        "--keep-schedule",
        action="store_true",
        help="preserve an existing release time when publishing an approved revision",
    )
    parser.add_argument(
        "--site-id",
        default=os.environ.get("WORDPRESS_SITE_ID", DEFAULT_SITE_ID),
        help="WordPress.com numeric site ID",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="validate and print the payload without contacting WordPress",
    )
    parser.add_argument(
        "--no-publicize",
        action="store_true",
        help="suppress Jetpack Social for this post",
    )
    parser.add_argument(
        "--skip-existing-public",
        action="store_true",
        help="leave an already-public post at the requested slug untouched",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """Run a dry render or authenticated WordPress upsert."""
    args = build_parser().parse_args(argv)

    try:
        document = load_document(args.path)
        payload = build_payload(document, args.status, publish_at=args.publish_at)
        if args.no_publicize:
            payload["publicize"] = False

        if args.dry_run:
            print(
                json.dumps(
                    {
                        "mode": "dry-run",
                        "site_id": args.site_id,
                        "source": str(args.path),
                        "payload": payload,
                    },
                    indent=2,
                    ensure_ascii=False,
                )
            )
            return 0

        token = os.environ.get("WORDPRESS_ACCESS_TOKEN")
        if not token:
            raise ValueError(
                "WORDPRESS_ACCESS_TOKEN is required unless --dry-run is used"
            )

        action, result = upsert_post(
            args.site_id,
            token,
            payload,
            keep_schedule=args.keep_schedule,
            skip_existing_public=args.skip_existing_public,
        )
        if args.publish_at is not None and (
            result.get("status") != "future"
            or datetime.fromisoformat(str(result.get("date", ""))) != args.publish_at
        ):
            raise RuntimeError("WordPress did not confirm the requested schedule")
        print(
            json.dumps(
                {
                    "action": action,
                    "id": result.get("ID"),
                    "status": result.get("status"),
                    "slug": result.get("slug"),
                    "date": result.get("date"),
                    "link": result.get("URL"),
                },
                indent=2,
            )
        )
        return 0
    except (OSError, RuntimeError, ValueError, tomllib.TOMLDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
