"""Verify social queue persistence, exclusive claims, and reconciliation."""

import sqlite3
from concurrent.futures import ThreadPoolExecutor
from dataclasses import replace
from datetime import UTC, datetime, timedelta
from threading import Barrier

import pytest

from scripts.social_delivery_ledger import DeliveryClaim, DeliveryLedger
from scripts.social_rehearsal import LAUNCH_HOST, LOCALES, ReleaseEvent, plan_deliveries

RELEASE_TIME = datetime(2027, 1, 1, 12, tzinfo=UTC)
POLL_TIMEOUT = 5


def event(post_id: str) -> ReleaseEvent:
    """Return a sample release with both canonical URLs."""
    return ReleaseEvent(
        post_id=post_id,
        revision="a" * 40,
        kind="announcement",
        environment="production",
        verified_at=RELEASE_TIME,
        not_before=RELEASE_TIME,
        urls={
            locale: f"https://{LAUNCH_HOST}/{locale}/{post_id}/" for locale in LOCALES
        },
    )


def test_restart_retains_platform_ids_and_only_holds_uncertain_channel(tmp_path):
    """Known results survive reopening, and one uncertain reply holds its channel."""
    path = tmp_path / "deliveries.sqlite3"
    queue = plan_deliveries([event("manifesto"), event("after-dark-mutualism")])
    ledger = DeliveryLedger(path)
    ledger.enqueue(queue)
    assert ledger.claim_due(RELEASE_TIME - timedelta(seconds=1)) == []
    claims = {claim.delivery.key[1]: claim for claim in ledger.claim_due(RELEASE_TIME)}
    ledger.record_sent(claims["facebook"], "facebook-1")
    ledger.record_sent(claims["x"], "x-1")

    reopened = DeliveryLedger(path)
    reopened.enqueue(queue)
    records = reopened.records()
    assert [record.delivery for record in records] == queue
    assert [record.platform_post_id for record in records[:3]] == [
        "facebook-1",
        None,
        "x-1",
    ]
    assert records[1].state == "uncertain"
    assert {claim.delivery.key for claim in reopened.claim_due(RELEASE_TIME)} == {
        ("after-dark-mutualism", "facebook"),
        ("after-dark-mutualism", "x"),
    }


def test_concurrent_workers_cannot_claim_the_same_delivery(tmp_path):
    """Workers contending for the same database cannot claim the same row."""
    path = tmp_path / "deliveries.sqlite3"
    first_worker = DeliveryLedger(path)
    second_worker = DeliveryLedger(path)
    queue = plan_deliveries([event("manifesto")])
    first_worker.enqueue(queue)
    ready = Barrier(2)

    def claim(ledger: DeliveryLedger) -> list[DeliveryClaim]:
        ready.wait(timeout=POLL_TIMEOUT)
        return ledger.claim_due(RELEASE_TIME)

    with ThreadPoolExecutor(max_workers=2) as pool:
        left, right = pool.map(claim, (first_worker, second_worker))
    assert not left or not right
    assert [item.delivery for item in left + right] == queue


def test_reconciliation_prevents_an_old_attempt_from_changing_a_retry(tmp_path):
    """A confirmed absence releases the entry, and the next claim has a new token."""
    ledger = DeliveryLedger(tmp_path / "deliveries.sqlite3")
    ledger.enqueue(plan_deliveries([event("manifesto")])[:1])
    (first,) = ledger.claim_due(RELEASE_TIME)
    assert ledger.claim_due(RELEASE_TIME) == []
    ledger.reconcile_not_sent(first)
    (retry,) = ledger.claim_due(RELEASE_TIME)
    assert retry.attempt_id != first.attempt_id
    with pytest.raises(ValueError, match="stale"):
        ledger.record_sent(first, "late-response")
    with pytest.raises(ValueError, match="current uncertain attempt"):
        ledger.reconcile_not_sent(first)
    with pytest.raises(ValueError, match="platform post ID"):
        ledger.record_sent(retry, " ")
    ledger.record_sent(retry, "confirmed-retry")
    ledger.record_sent(retry, "confirmed-retry")
    with pytest.raises(ValueError, match="different outcome"):
        ledger.record_sent(retry, "different-post")
    assert ledger.records()[0].platform_post_id == "confirmed-retry"
    assert ledger.claim_due(RELEASE_TIME) == []


def test_enqueue_rolls_back_a_batch_that_changes_a_recorded_revision(tmp_path):
    """A rejected queue change does not partially append new entries."""
    ledger = DeliveryLedger(tmp_path / "deliveries.sqlite3")
    first, *_ = plan_deliveries([event("manifesto")])
    new, *_ = plan_deliveries([event("new")])
    ledger.enqueue([first])
    with pytest.raises(ValueError, match="different content"):
        ledger.enqueue([new, replace(first, revision="b" * 40)])
    with pytest.raises(ValueError, match="must include a timezone"):
        ledger.enqueue([replace(new, due_at=RELEASE_TIME.replace(tzinfo=None))])
    assert [record.delivery for record in ledger.records()] == [first]


def test_one_platform_post_cannot_confirm_two_entries_for_that_platform(tmp_path):
    """A duplicate returned platform ID keeps the second attempt uncertain."""
    ledger = DeliveryLedger(tmp_path / "deliveries.sqlite3")
    queue = plan_deliveries([event("first"), event("second")])
    ledger.enqueue(item for item in queue if item.key[1] == "facebook")
    (first,) = ledger.claim_due(RELEASE_TIME)
    ledger.record_sent(first, "facebook-1")
    (second,) = ledger.claim_due(RELEASE_TIME)
    with pytest.raises(sqlite3.IntegrityError, match="UNIQUE"):
        ledger.record_sent(second, "facebook-1")
    assert ledger.records()[1].state == "uncertain"
    assert ledger.claim_due(RELEASE_TIME) == []


def test_future_head_holds_later_due_entries_in_reading_order(tmp_path):
    """The atomic claim does not skip an earlier entry with a future due time."""
    ledger = DeliveryLedger(tmp_path / "deliveries.sqlite3")
    first, second = (
        item
        for item in plan_deliveries([event("first"), event("second")])
        if item.key[1] == "threads"
    )
    earlier = replace(first, due_at=RELEASE_TIME + timedelta(minutes=1))
    ledger.enqueue([earlier, second])
    assert ledger.claim_due(RELEASE_TIME) == []
    (claim,) = ledger.claim_due(earlier.due_at)
    assert claim.delivery == earlier
    with pytest.raises(ValueError, match="must include a timezone"):
        ledger.claim_due(RELEASE_TIME.replace(tzinfo=None))
