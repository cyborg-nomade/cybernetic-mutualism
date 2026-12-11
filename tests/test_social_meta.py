"""Exercise the Meta account check and publishing protocol without posting."""

import json
from dataclasses import replace
from datetime import UTC, datetime
from io import BytesIO
from urllib.parse import parse_qs, urlsplit
from urllib.request import Request

import pytest

from scripts.check_social_account import main
from scripts.social_meta import MetaPublisher
from scripts.social_rehearsal import LAUNCH_HOST, Delivery

ACCOUNT_ID = "123456"
TOKEN = "sample-meta-secret"
URL = f"https://{LAUNCH_HOST}/pt-br/manifesto/"


class _MetaApi:
    def __init__(self) -> None:
        self.requests: list[Request] = []
        self.responses: list[dict[str, str]] = []

    def open(self, request: Request, *, timeout: float) -> BytesIO:
        """Record each outbound request and return the next synthetic response."""
        assert timeout > 0
        assert request.get_header("Authorization") == f"Bearer {TOKEN}"
        assert TOKEN not in request.full_url
        self.requests.append(request)
        return BytesIO(json.dumps(self.responses.pop(0)).encode())


@pytest.fixture
def api(monkeypatch):
    """Prevent the client from connecting to Meta during unit tests."""
    api = _MetaApi()
    monkeypatch.setattr("scripts.social_meta.build_opener", lambda _: api)
    return api


def delivery(destination):
    """Return a fixture for one localized release."""
    return Delivery(
        ("manifesto", destination),
        "pt-br",
        "announcement",
        "a" * 40,
        URL,
        datetime(2027, 1, 1, tzinfo=UTC),
    )


def test_facebook_verifies_page_before_publishing_its_link(api):
    """Use the Portuguese caption and page identity with the correct API."""
    api.responses = [{"id": ACCOUNT_ID, "name": "Sample Page"}, {"id": "123456_789"}]
    client = MetaPublisher("facebook", ACCOUNT_ID, TOKEN)
    assert client.publish(delivery("facebook"), "anúncio revisado") == "123456_789"
    identity, publish = api.requests
    assert identity.full_url == "https://graph.facebook.com/v27.0/me?fields=id%2Cname"
    assert identity.get_method() == "GET"
    assert publish.full_url == "https://graph.facebook.com/v27.0/123456/feed"
    assert publish.get_method() == "POST"
    assert parse_qs(publish.data.decode()) == {
        "message": ["anúncio revisado"],
        "link": [URL],
        "published": ["true"],
    }


def test_threads_records_public_post_id_instead_of_container_id(api):
    """Create and publish the text container without mixing up their IDs."""
    api.responses = [
        {"id": ACCOUNT_ID, "username": "sample"},
        {"id": "700"},
        {"id": "701"},
    ]
    client = MetaPublisher("threads", ACCOUNT_ID, TOKEN)
    assert client.publish(delivery("threads"), "anúncio revisado") == "701"
    identity, container, publish = api.requests
    assert identity.full_url == "https://graph.threads.net/me?fields=id%2Cusername"
    assert urlsplit(container.full_url).path == "/123456/threads"
    assert parse_qs(container.data.decode()) == {
        "media_type": ["TEXT"],
        "text": [f"anúncio revisado\n\n{URL}"],
    }
    assert urlsplit(publish.full_url).path == "/123456/threads_publish"
    assert parse_qs(publish.data.decode()) == {"creation_id": ["700"]}


def test_rejects_preview_and_unmatched_account_before_posting(api):
    """Fail closed when the URL is a preview or the token's identity differs."""
    client = MetaPublisher("facebook", ACCOUNT_ID, TOKEN)
    reviewed = delivery("facebook")
    with pytest.raises(ValueError, match="different platform"):
        client.publish(delivery("threads"), "caption")
    with pytest.raises(ValueError, match="canonical"):
        client.publish(
            replace(reviewed, url="https://preview.example/pt-br/manifesto/"), "caption"
        )
    with pytest.raises(ValueError, match="reviewed caption"):
        client.publish(reviewed, " ")
    assert api.requests == []
    api.responses = [{"id": "9999"}]
    with pytest.raises(RuntimeError, match="different account"):
        client.publish(reviewed, "caption")
    assert [request.get_method() for request in api.requests] == ["GET"]


def test_threads_does_not_send_publish_request_for_unconfirmed_container(api):
    """Leave uncertainty with the delivery worker when Meta omits the ID."""
    api.responses = [{"id": ACCOUNT_ID, "username": "sample"}, {}]
    with pytest.raises(RuntimeError, match="did not confirm"):
        MetaPublisher("threads", ACCOUNT_ID, TOKEN).publish(
            delivery("threads"), "caption"
        )
    assert [request.get_method() for request in api.requests] == ["GET", "POST"]


def test_actions_account_check_uses_only_the_read_endpoint(api, monkeypatch, capsys):
    """The account-verification entry point checks identity without invoking publish."""
    api.responses = [{"id": ACCOUNT_ID, "name": "Sample Page"}]
    monkeypatch.setattr("sys.argv", ["check_social_account", "facebook"])
    monkeypatch.setenv("FACEBOOK_PAGE_ID", ACCOUNT_ID)
    monkeypatch.setenv("FACEBOOK_PAGE_TOKEN", TOKEN)
    main()
    assert "Verified the configured facebook identity" in capsys.readouterr().out
    assert [request.get_method() for request in api.requests] == ["GET"]
