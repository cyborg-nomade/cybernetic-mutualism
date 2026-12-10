"""Exercise the social release gate without a public deployment."""

from dataclasses import replace
from datetime import UTC, datetime, timedelta
from hashlib import sha256
from urllib.parse import urlsplit

import pytest

from scripts.social_rehearsal import LAUNCH_HOST, LOCALES, plan_deliveries
from scripts.verify_social_release import ApprovedPost, verify_release

REVISION = "a" * 40
NOW = datetime(2027, 1, 1, 12, tzinfo=UTC)


def _post(slug, kind="announcement", when=NOW):
    return ApprovedPost(
        slug,
        kind,
        when,
        {locale: f"https://{LAUNCH_HOST}/{locale}/{slug}/" for locale in LOCALES},
    )


def _site(posts, *, noindex=False):
    pages = {}
    for post in posts:
        alternates = "".join(
            f'<link rel="alternate" hreflang="{locale}" href="{urlsplit(url).path}">'
            for locale, url in post.urls.items()
        )
        for locale, url in post.urls.items():
            robots = (
                '<meta name="robots" content="noindex, nofollow">' if noindex else ""
            )
            pages[url] = (
                f'<html lang="{locale}"><head><link rel="canonical" href="{url}">'
                f"{alternates}{robots}</head><body>Reviewed text</body></html>"
            ).encode()
    files = {
        f"{urlsplit(url).path[1:]}index.html": {
            "bytes": len(body),
            "sha256": sha256(body).hexdigest(),
        }
        for url, body in pages.items()
    }
    return pages, {"revision": REVISION, "files": files}


def test_due_bilingual_release_preserves_order_and_skips_future_and_corrections():
    """Both public editions are required for each social delivery."""
    opening = _post("opening")
    replay = _post("archive", "replay")
    correction = _post("correction", "none")
    future = _post("future", when=NOW + timedelta(hours=5))
    pages, build = _site([opening, replay, correction])
    reads = []

    def read(url):
        reads.append(url)
        return pages[url], ()

    events = verify_release(
        [opening, replay, correction, future], REVISION, build, NOW, read
    )
    assert [event.post_id for event in events] == ["opening", "archive", "correction"]
    assert reads == list(pages)
    queue = plan_deliveries(events)
    assert [entry.key for entry in queue] == [
        (slug, destination)
        for slug in ("opening", "archive")
        for destination in ("facebook", "threads", "x")
    ]
    assert all(entry.due_at == NOW for entry in queue[:3])
    assert all(entry.due_at > NOW for entry in queue[3:])


def test_changed_page_rejects_the_entire_batch():
    """A subsequent merge changing one page invalidates the batch."""
    opening = _post("opening")
    second = _post("second")
    pages, build = _site([opening, second])
    url = second.urls["pt-br"]
    pages[url] = pages[url].replace(b"Reviewed text", b"Unreviewed text")
    with pytest.raises(ValueError, match="public page differs"):
        verify_release(
            [opening, second], REVISION, build, NOW, lambda url: (pages[url], ())
        )


@pytest.mark.parametrize("via_header", [False, True])
def test_indexing_block_rejects_even_matching_content(via_header):
    """A build's digests cannot override preview or indexing controls."""
    post = _post("opening")
    pages, build = _site([post], noindex=not via_header)
    headers = ("googlebot: noindex",) if via_header else ()
    with pytest.raises(ValueError, match="indexable"):
        verify_release([post], REVISION, build, NOW, lambda url: (pages[url], headers))


@pytest.mark.parametrize(
    ("old", "new", "error"),
    [
        (b'rel="canonical"', b'rel="irrelevant"', "canonical link"),
        (b'/pt-br/opening/">', b'/pt-br/wrong/">', "pt-br alternate link"),
    ],
)
def test_missing_canonical_and_wrong_alternate_are_rejected(old, new, error):
    """Published routes must identify the approved bilingual pair."""
    post = _post("opening")
    pages, build = _site([post])
    url = post.urls["en"]
    key = f"{urlsplit(url).path[1:]}index.html"
    broken = pages[url].replace(old, new)
    build["files"][key] = {
        "bytes": len(broken),
        "sha256": sha256(broken).hexdigest(),
    }
    with pytest.raises(ValueError, match=error):
        verify_release([post], REVISION, build, NOW, lambda _: (broken, ()))


def test_revision_mismatch_preview_url_and_duplicate_urls_fail():
    """The gate rejects a different commit, a preview, and repeated routes."""
    post = _post("opening")
    pages, build = _site([post])
    with pytest.raises(ValueError, match="full approved revision"):
        verify_release([post], "b" * 40, build, NOW)
    preview = replace(
        post,
        urls={
            locale: url.replace(LAUNCH_HOST, "review.pages.dev")
            for locale, url in post.urls.items()
        },
    )
    with pytest.raises(ValueError, match="canonical en release URL"):
        verify_release([preview], REVISION, build, NOW)
    with pytest.raises(ValueError, match="same release URL"):
        verify_release(
            [post, replace(post, post_id="second")],
            REVISION,
            build,
            NOW,
            lambda url: (pages[url], ()),
        )
