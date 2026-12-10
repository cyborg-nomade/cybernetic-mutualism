"""Exercise the D1 request and response contract against SQLite."""

import json
import sqlite3
from contextlib import closing
from dataclasses import replace
from datetime import UTC, datetime
from io import BytesIO
from urllib.error import HTTPError

import pytest

from scripts.d1_social_delivery_ledger import D1DeliveryLedger
from scripts.social_rehearsal import LAUNCH_HOST, LOCALES, ReleaseEvent, plan_deliveries

ACCOUNT = "a" * 32
DATABASE = "12345678-0000-0000-0000-000000000000"
TOKEN = "sample-d1-token"
NOW = datetime(2027, 1, 1, 12, tzinfo=UTC)


def _queue():
    return plan_deliveries(
        ReleaseEvent(
            post,
            "a" * 40,
            "announcement",
            "production",
            NOW,
            NOW,
            {locale: f"https://{LAUNCH_HOST}/{locale}/{post}/" for locale in LOCALES},
        )
        for post in ("manifesto", "after-dark-mutualism")
    )


class _D1Api:
    def __init__(self, path):
        self.path = path
        self.lose_response = False

    def open(self, request, *, timeout):
        """Verify wire input, commit its SQL, and return a D1-shaped response."""
        assert timeout > 0
        assert request.full_url == (
            f"https://api.cloudflare.com/client/v4/accounts/{ACCOUNT}"
            f"/d1/database/{DATABASE}/query"
        )
        assert request.method == "POST"
        assert request.get_header("Authorization") == f"Bearer {TOKEN}"
        assert request.get_header("Content-type") == "application/json"
        body = json.loads(request.data)
        assert all(isinstance(item, str) for item in body["params"])
        with closing(sqlite3.connect(self.path, autocommit=True)) as db:
            db.row_factory = sqlite3.Row
            rows = db.execute(body["sql"], body["params"]).fetchall()
        if self.lose_response:
            raise TimeoutError
        return BytesIO(
            json.dumps(
                {
                    "success": True,
                    "result": [
                        {"success": True, "results": [dict(row) for row in rows]}
                    ],
                }
            ).encode()
        )


@pytest.fixture
def api(monkeypatch, tmp_path):
    """Use a separate SQLite connection for each simulated HTTP request."""
    api = _D1Api(tmp_path / "d1.sqlite3")
    monkeypatch.setattr("scripts.d1_social_delivery_ledger.build_opener", lambda _: api)
    return api


def test_d1_queue_survives_workers_and_preserves_channel_order(api):
    """A new worker can reopen the same queue and continue the unblocked channel."""
    queue = _queue()
    first = D1DeliveryLedger(ACCOUNT, DATABASE, TOKEN)
    first.initialize()
    first.enqueue(queue)
    claims = {item.delivery.key[1]: item for item in first.claim_due(NOW)}
    first.record_sent(claims["facebook"], "sample-post-id")
    first.record_sent(claims["facebook"], "sample-post-id")
    first.reconcile_not_sent(claims["x"])

    second = D1DeliveryLedger(ACCOUNT, DATABASE, TOKEN)
    second.enqueue(queue)
    assert [
        item.platform_post_id for item in second.records() if item.state == "sent"
    ] == ["sample-post-id"]
    assert {item.delivery.key for item in second.claim_due(NOW)} == {
        ("after-dark-mutualism", "facebook"),
        ("manifesto", "x"),
    }
    with pytest.raises(ValueError, match="stale"):
        second.record_sent(claims["x"], "late-response")
    with pytest.raises(ValueError, match="current uncertain attempt"):
        second.reconcile_not_sent(claims["x"])


def test_d1_reserves_only_the_requested_destination_and_post(api):
    """A targeted reservation leaves the other destinations available."""
    ledger = D1DeliveryLedger(ACCOUNT, DATABASE, TOKEN)
    ledger.initialize()
    ledger.enqueue(_queue())
    key = ("manifesto", "threads")
    (first,) = ledger.claim_due(NOW, key=key)
    ledger.record_sent(first, "synthetic-post")
    assert ledger.claim_due(NOW, key=key) == []
    assert [record.state for record in ledger.records()] == [
        "pending",
        "sent",
        "pending",
        "pending",
        "pending",
        "pending",
    ]


def test_conflicting_d1_batch_does_not_append_any_rows(api):
    """A conflicting existing revision rejects the whole batch in one statement."""
    ledger = D1DeliveryLedger(ACCOUNT, DATABASE, TOKEN)
    ledger.initialize()
    first, *rest = _queue()
    ledger.enqueue([first])
    with pytest.raises(ValueError, match="different content"):
        ledger.enqueue([*rest, replace(first, revision="b" * 40)])
    assert [record.delivery for record in ledger.records()] == [first]


def test_confirming_a_d1_claim_requires_a_response(api):
    """A response lost after commit cannot hand a reservation to another worker."""
    ledger = D1DeliveryLedger(ACCOUNT, DATABASE, TOKEN)
    ledger.initialize()
    ledger.enqueue(_queue())
    api.lose_response = True
    with pytest.raises(RuntimeError, match="could not be verified"):
        ledger.claim_due(NOW)
    api.lose_response = False
    assert ledger.claim_due(NOW) == []
    assert [
        record.state
        for record in ledger.records()
        if record.delivery.key[0] == "manifesto"
    ] == ["uncertain", "uncertain", "uncertain"]


def test_d1_rejects_failed_or_malformed_responses(monkeypatch):
    """An unsuccessful query cannot be interpreted as a committed reservation."""
    ledger = D1DeliveryLedger(ACCOUNT, DATABASE, TOKEN)
    for response in (
        {"success": False},
        {"success": True, "result": []},
        {"success": True, "result": [{"success": False}]},
        {"success": True, "result": [{"success": True, "results": [None]}]},
    ):
        monkeypatch.setattr(
            ledger._opener,
            "open",
            lambda *a, response=response, **k: BytesIO(json.dumps(response).encode()),
        )
        with pytest.raises(RuntimeError, match="D1"):
            ledger.claim_due(NOW)

    def forbidden(*args, **kwargs):
        raise HTTPError("https://api.cloudflare.com/", 403, "Forbidden", None, None)

    monkeypatch.setattr(ledger._opener, "open", forbidden)
    with pytest.raises(RuntimeError, match="HTTP 403"):
        ledger.records()


def test_d1_requires_account_id_database_id_and_token():
    """Configuration must identify the expected API and account."""
    for account, database, token in (
        ("../", DATABASE, TOKEN),
        (ACCOUNT, "../", TOKEN),
        (ACCOUNT, DATABASE, ""),
    ):
        with pytest.raises(ValueError):
            D1DeliveryLedger(account, database, token)
