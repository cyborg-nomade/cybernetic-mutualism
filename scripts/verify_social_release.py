"""Verify deployed bilingual pages against the approved build before social delivery."""

import argparse
import json
import re
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from datetime import UTC, datetime
from hashlib import sha256
from html.parser import HTMLParser
from http import HTTPStatus
from pathlib import Path
from typing import Any
from urllib.error import URLError
from urllib.parse import urljoin, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

from scripts.social_delivery_ledger import as_utc, queue_payload
from scripts.social_rehearsal import (
    LOCALES,
    Locale,
    ReleaseEvent,
    plan_deliveries,
    production_url,
)

MAX_PAGE_BYTES = 25 * 1024 * 1024
type ReadPage = Callable[[str], tuple[bytes, tuple[str, ...]]]


@dataclass(frozen=True)
class ApprovedPost:
    """The approved identity, distribution purpose, timing, and paths for a post."""

    post_id: str
    kind: str
    not_before: datetime
    urls: Mapping[Locale, str]


class _NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args: Any, **kwargs: Any) -> None:
        """Require the requested launch URL itself to serve the reviewed page."""
        return None


def _read_public_page(url: str) -> tuple[bytes, tuple[str, ...]]:
    request = Request(url, headers={"Accept": "text/html", "Cache-Control": "no-cache"})
    try:
        with build_opener(_NoRedirect()).open(request, timeout=15) as response:
            if (
                response.status != HTTPStatus.OK
                or response.headers.get_content_type() != "text/html"
            ):
                raise ValueError(f"Expected a public HTML page at {url}")
            return (
                response.read(MAX_PAGE_BYTES + 1),
                tuple(response.headers.get_all("X-Robots-Tag", ())),
            )
    except (URLError, TimeoutError) as error:
        raise ValueError(
            f"Could not verify the public release page at {url}"
        ) from error


class _PageHead(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.language = ""
        self.canonicals: list[str] = []
        self.alternates: dict[str, list[str]] = {}
        self.robots: list[str] = []
        self._in_head = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        """Collect only the page language and public head metadata."""
        attributes = {key: value or "" for key, value in attrs}
        if tag == "html":
            self.language = attributes.get("lang", "").lower()
        if tag == "head":
            self._in_head = True
        if not self._in_head:
            return
        if tag == "link":
            self._read_link(attributes)
        if tag == "meta" and attributes.get("name", "").lower() in (
            "robots",
            "googlebot",
        ):
            self.robots.append(attributes.get("content", ""))

    def _read_link(self, attributes: dict[str, str]) -> None:
        relations = attributes.get("rel", "").lower().split()
        href = attributes.get("href", "")
        if "canonical" in relations:
            self.canonicals.append(href)
        if "alternate" in relations and (language := attributes.get("hreflang")):
            self.alternates.setdefault(language.lower(), []).append(href)

    def handle_endtag(self, tag: str) -> None:
        """Ignore links and metadata outside the document head."""
        if tag == "head":
            self._in_head = False


def _blocked(directive: str) -> bool:
    return bool(re.search(r"\b(noindex|none)\b", directive, re.IGNORECASE))


def _check_head(
    body: bytes, headers: tuple[str, ...], locale: Locale, urls: Mapping[Locale, str]
) -> None:
    url = urls[locale]
    head = _PageHead()
    head.feed(body.decode("utf-8"))
    head.close()
    if head.language != locale or any(map(_blocked, (*head.robots, *headers))):
        raise ValueError(f"Expected an indexable {locale} page at {url}")
    if head.canonicals != [url]:
        raise ValueError(f"Expected one absolute canonical link for {url}")
    for language, target in urls.items():
        alternates = head.alternates.get(language, [])
        if (
            len(alternates) != 1
            or not alternates[0]
            or urljoin(url, alternates[0]) != target
        ):
            raise ValueError(f"Expected one {language} alternate link on {url}")


def _artifact_page(locale: Locale, url: str) -> str:
    path = urlsplit(production_url(locale, url)).path
    if not re.fullmatch(r"/(?:[a-z0-9-]+/){2,}", path):
        raise ValueError("Release URLs must be directory-style launch routes")
    return f"{path[1:]}index.html"


def _verify_pages(
    post: ApprovedPost, files: Mapping[str, Any], read_page: ReadPage
) -> None:
    if set(post.urls) != set(LOCALES):
        raise ValueError(f"Expected both localized URLs for {post.post_id}")
    for locale, url in post.urls.items():
        record = files.get(_artifact_page(locale, url), {})
        if not isinstance(record, dict):
            raise ValueError(f"The approved build has an invalid page record for {url}")
        digest = record.get("sha256")
        size = record.get("bytes")
        if not isinstance(digest, str) or not re.fullmatch(r"[a-f0-9]{64}", digest):
            raise ValueError(f"The approved build has no page digest for {url}")
        if type(size) is not int or not 0 < size <= MAX_PAGE_BYTES:
            raise ValueError(f"The approved build has an invalid page size for {url}")
        body, headers = read_page(url)
        if len(body) != size or sha256(body).hexdigest() != digest:
            raise ValueError(
                f"The public page differs from the approved build at {url}"
            )
        _check_head(body, headers, locale, post.urls)


def verify_release(
    posts: list[ApprovedPost],
    approved_revision: str,
    build: Mapping[str, Any],
    now: datetime,
    read_page: ReadPage = _read_public_page,
) -> list[ReleaseEvent]:
    """Return release evidence only when every due post matches its two pages."""
    if (
        not re.fullmatch(r"[a-f0-9]{40}", approved_revision)
        or build.get("revision") != approved_revision
    ):
        raise ValueError("The build manifest must match the full approved revision")
    files = build.get("files")
    if not isinstance(files, dict):
        raise ValueError("The build manifest must contain file digests")
    post_ids = {post.post_id for post in posts}
    if len(post_ids) != len(posts) or not all(
        re.fullmatch(r"[a-z0-9][a-z0-9-]*", name) for name in post_ids
    ):
        raise ValueError("Post IDs must be unique slugs")
    now = as_utc(now)
    events: list[ReleaseEvent] = []
    seen_urls: set[str] = set()
    for post in posts:
        if post.kind not in ("announcement", "replay", "none"):
            raise ValueError(f"Invalid distribution purpose for {post.post_id}")
        if as_utc(post.not_before) <= now:
            if seen_urls.intersection(post.urls.values()):
                raise ValueError("Two approved posts use the same release URL")
            _verify_pages(post, files, read_page)
            seen_urls.update(post.urls.values())
            events.append(
                ReleaseEvent(
                    post.post_id,
                    approved_revision,
                    post.kind,
                    "production",
                    now,
                    post.not_before,
                    post.urls,
                )
            )
    return events


def main() -> None:
    """Write a verified delivery plan to standard output for review."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", required=True, help="Full approved source commit")
    parser.add_argument(
        "--posts", type=Path, required=True, help="Approved post list JSON"
    )
    parser.add_argument(
        "--build", type=Path, required=True, help="Trusted build revision.json"
    )
    arguments = parser.parse_args()
    posts = [
        ApprovedPost(
            row["post_id"],
            row["kind"],
            datetime.fromisoformat(row["not_before"]),
            row["urls"],
        )
        for row in json.loads(arguments.posts.read_text(encoding="utf-8"))
    ]
    build = json.loads(arguments.build.read_text(encoding="utf-8"))
    events = verify_release(posts, arguments.revision, build, datetime.now(UTC))
    print(queue_payload(plan_deliveries(events)))


if __name__ == "__main__":
    main()
