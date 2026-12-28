"""Verify the cutover gate and stable, ordered social releases."""

from datetime import UTC, datetime, timedelta
from hashlib import sha256
from unittest.mock import patch
from urllib.parse import urlsplit

import pytest

from scripts.prepare_social_announcements import prepare

ORIGIN = "https://antinomia-imediata.pages.dev"
REVISION = "a" * 40
MANIFESTO = {"en": f"{ORIGIN}/en/manifesto/", "pt-br": f"{ORIGIN}/pt-br/manifesto/"}
ESSAY = {
    "en": f"{ORIGIN}/en/essays/example/",
    "pt-br": f"{ORIGIN}/pt-br/ensaios/exemplo/",
}
CAPTIONS = {"manifesto": "leia o manifesto.", "example": "leia o ensaio."}
OPENING_RUN = datetime(2027, 1, 1, 11, 7, tzinfo=UTC)


def _pages() -> dict[str, bytes]:
    return {
        url: (
            f'<html lang="{locale}"><head><link rel="canonical" href="{url}">'
            + "".join(
                f'<link rel="alternate" hreflang="{lang}" href="{target}">'
                for lang, target in pair.items()
            )
            + "</head><body>approved text</body></html>"
        ).encode()
        for pair in (MANIFESTO, ESSAY)
        for locale, url in pair.items()
    }


def _record(pages: dict[str, bytes]) -> dict[str, object]:
    return {
        "build": REVISION,
        "entries": [
            {"key": "manifesto", "date": "2027-01-01", "revision": "b" * 40},
            {"key": "example", "date": "2027-01-02", "revision": "c" * 40},
        ],
        "urls": {"manifesto": MANIFESTO, "example": ESSAY},
        "assets": {
            urlsplit(url).path[1:] + "index.html": {
                "bytes": len(body),
                "sha256": sha256(body).hexdigest(),
            }
            for url, body in pages.items()
        },
    }


def test_opening_deliveries_are_stable_across_retries() -> None:
    """Only the live manifesto can enter the queue on launch day."""
    pages = _pages()
    with patch(
        "scripts.prepare_social_announcements._read_public_page",
        side_effect=lambda url: (pages[url], ()),
    ) as read:
        initial = prepare(_record(pages), CAPTIONS, REVISION, OPENING_RUN)
        retry = prepare(
            _record(pages), CAPTIONS, REVISION, OPENING_RUN + timedelta(hours=1)
        )
    assert retry == initial
    assert {request.args[0] for request in read.call_args_list} == set(
        MANIFESTO.values()
    )
    assert [row["destination"] for row in initial] == ["facebook", "threads", "x"]
    assert [row["url"] for row in initial] == [
        MANIFESTO["pt-br"],
        MANIFESTO["pt-br"],
        MANIFESTO["en"],
    ]
    assert {row["revision"] for row in initial} == {"b" * 40}


def test_prelaunch_and_wrong_live_edition_fail_closed() -> None:
    """Publication waits for the cutover and for both verified editions."""
    pages = _pages()
    with patch("scripts.prepare_social_announcements._read_public_page") as read:
        with pytest.raises(ValueError, match="cutover has not arrived"):
            prepare(
                _record(pages), CAPTIONS, REVISION, OPENING_RUN - timedelta(hours=1)
            )
        read.assert_not_called()
        read.side_effect = lambda url: (pages[MANIFESTO["en"]], ())
        with pytest.raises(ValueError, match="differs from the approved build"):
            prepare(_record(pages), CAPTIONS, REVISION, OPENING_RUN)
