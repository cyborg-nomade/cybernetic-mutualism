"""Persist the social queue and reconcile delivery attempts without sending posts."""

import json
import sqlite3
from collections.abc import Iterable, Iterator, Mapping
from contextlib import closing, contextmanager
from dataclasses import dataclass, replace
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, cast
from uuid import uuid4

from scripts.social_rehearsal import (
    Delivery,
    DeliveryKey,
    DeliveryState,
    Destination,
    Locale,
    Purpose,
)

SCHEMA = """
CREATE TABLE IF NOT EXISTS deliveries (
    position INTEGER PRIMARY KEY,
    post_id TEXT NOT NULL,
    destination TEXT NOT NULL,
    locale TEXT NOT NULL,
    purpose TEXT NOT NULL,
    revision TEXT NOT NULL,
    url TEXT NOT NULL,
    due_at TEXT NOT NULL,
    state TEXT NOT NULL DEFAULT 'pending',
    attempt_id TEXT,
    platform_post_id TEXT,
    UNIQUE (post_id, destination),
    UNIQUE (destination, platform_post_id),
    CHECK (
        (state = 'pending' AND attempt_id IS NULL AND platform_post_id IS NULL) OR
        (state = 'uncertain' AND attempt_id IS NOT NULL AND platform_post_id IS NULL) OR
        (state = 'sent' AND attempt_id IS NOT NULL AND platform_post_id IS NOT NULL)
    )
)
"""

# Claim the first unsent entry per destination. An uncertain or future head
# keeps later entries behind it.
CLAIM_DUE = """
UPDATE deliveries
SET state = 'uncertain', attempt_id = ? || '-' || position
WHERE state = 'pending' AND due_at <= ?
AND (? = '' OR (post_id = ? AND destination = ?))
AND NOT EXISTS (
    SELECT 1 FROM deliveries AS earlier
    WHERE earlier.destination = deliveries.destination
      AND earlier.position < deliveries.position
      AND earlier.state <> 'sent'
)
RETURNING *
"""

READ_QUEUE = "SELECT * FROM deliveries ORDER BY position"

APPEND_QUEUE = """
WITH incoming AS (
    SELECT CAST(key AS INTEGER) AS sequence,
           json_extract(value, '$.post_id') AS post_id,
           json_extract(value, '$.destination') AS destination,
           json_extract(value, '$.locale') AS locale,
           json_extract(value, '$.purpose') AS purpose,
           json_extract(value, '$.revision') AS revision,
           json_extract(value, '$.url') AS url,
           json_extract(value, '$.due_at') AS due_at
    FROM json_each(?)
)
INSERT INTO deliveries (post_id, destination, locale, purpose, revision, url, due_at)
SELECT post_id, destination, locale, purpose, revision, url, due_at
FROM incoming
WHERE NOT EXISTS (
    SELECT 1 FROM incoming AS wanted
    JOIN deliveries AS stored USING (post_id, destination)
    WHERE (wanted.locale, wanted.purpose, wanted.revision, wanted.url, wanted.due_at)
       <> (stored.locale, stored.purpose, stored.revision, stored.url, stored.due_at)
)
ORDER BY sequence
ON CONFLICT (post_id, destination) DO NOTHING
"""

RECORD_SENT = """
UPDATE deliveries SET state = 'sent', platform_post_id = ?
WHERE post_id = ? AND destination = ? AND attempt_id = ?
AND (state = 'uncertain' OR (state = 'sent' AND platform_post_id = ?))
RETURNING position
"""

REQUEUE = """
UPDATE deliveries SET state = 'pending', attempt_id = NULL
WHERE post_id = ? AND destination = ? AND attempt_id = ? AND state = 'uncertain'
RETURNING position
"""


@dataclass(frozen=True)
class DeliveryRecord:
    """The planned delivery and its most recent recorded outcome."""

    delivery: Delivery
    state: DeliveryState
    attempt_id: str | None
    platform_post_id: str | None


@dataclass(frozen=True)
class DeliveryClaim:
    """One exclusive attempt, with a token for recording its outcome."""

    delivery: Delivery
    attempt_id: str


def read_delivery(row: Mapping[str, Any]) -> Delivery:
    """Read the immutable delivery fields from a queue row or release receipt."""
    return Delivery(
        key=(row["post_id"], cast(Destination, row["destination"])),
        locale=cast(Locale, row["locale"]),
        purpose=cast(Purpose, row["purpose"]),
        revision=row["revision"],
        url=row["url"],
        due_at=datetime.fromisoformat(row["due_at"]),
    )


def read_record(row: Mapping[str, Any]) -> DeliveryRecord:
    """Convert a SQLite result row into a delivery and its state."""
    return DeliveryRecord(
        read_delivery(row),
        cast(DeliveryState, row["state"]),
        row["attempt_id"],
        row["platform_post_id"],
    )


def as_utc(value: datetime) -> datetime:
    """Normalize a timezone-aware instant for chronological SQLite comparisons."""
    if value.utcoffset() is None:
        raise ValueError("Delivery time must include a timezone")
    return value.astimezone(UTC)


def prepare_queue(queue: Iterable[Delivery]) -> dict[DeliveryKey, Delivery]:
    """Normalize due times and reject conflicting entries in the same input."""
    prepared: dict[DeliveryKey, Delivery] = {}
    for item in queue:
        delivery = replace(item, due_at=as_utc(item.due_at))
        if prepared.setdefault(delivery.key, delivery) != delivery:
            raise ValueError(f"Queue entry {delivery.key} has different content")
    return prepared


def queue_payload(queue: Iterable[Delivery]) -> str:
    """Serialize ordered entries as one bound SQL parameter."""
    return json.dumps(
        [
            {
                "post_id": item.key[0],
                "destination": item.key[1],
                "locale": item.locale,
                "purpose": item.purpose,
                "revision": item.revision,
                "url": item.url,
                "due_at": item.due_at.isoformat(),
            }
            for item in queue
        ]
    )


def verify_queue(
    expected: Mapping[DeliveryKey, Delivery], records: Iterable[DeliveryRecord]
) -> None:
    """Check that an append stored the complete batch with its original contents."""
    stored = {record.delivery.key: record.delivery for record in records}
    for key, delivery in expected.items():
        if stored.get(key) != delivery:
            raise ValueError(
                f"Queue entry {key} has different content or could not be added"
            )


def read_claims(rows: Iterable[Mapping[str, Any]]) -> list[DeliveryClaim]:
    """Restore reading order, since SQLite does not order RETURNING rows."""
    return [
        DeliveryClaim(read_record(row).delivery, row["attempt_id"])
        for row in sorted(rows, key=lambda row: row["position"])
    ]


def claim_parameters(now: datetime, key: DeliveryKey | None) -> tuple[str, ...]:
    """Bind an optional selection to the same statement that reserves the entry."""
    post, destination = key or ("", "")
    return (uuid4().hex, as_utc(now).isoformat(), destination, post, destination)


def sent_parameters(claim: DeliveryClaim, platform_post_id: str) -> tuple[str, ...]:
    """Validate the platform ID and bind it to the current attempt."""
    platform_post_id = platform_post_id.strip()
    if not platform_post_id:
        raise ValueError("A confirmed delivery needs a platform post ID")
    return (platform_post_id, *claim.delivery.key, claim.attempt_id, platform_post_id)


def _records(db: sqlite3.Connection) -> list[DeliveryRecord]:
    return [read_record(dict(row)) for row in db.execute(READ_QUEUE)]


class DeliveryLedger:
    """Keep the queue and attempt state in a SQLite file shared by local workers."""

    def __init__(self, path: Path) -> None:
        """Open or initialize the persistent queue at the supplied path."""
        self.path = path
        with self._transaction() as db:
            db.execute(SCHEMA)

    @contextmanager
    def _transaction(self) -> Iterator[sqlite3.Connection]:
        with closing(sqlite3.connect(self.path, autocommit=True)) as db:
            db.row_factory = sqlite3.Row
            db.execute("BEGIN IMMEDIATE")
            try:
                yield db
                db.execute("COMMIT")
            finally:
                if db.in_transaction:
                    db.execute("ROLLBACK")

    def enqueue(self, queue: Iterable[Delivery]) -> None:
        """Append deliveries in reading order and accept identical replays."""
        expected = prepare_queue(queue)
        with self._transaction() as db:
            db.execute(APPEND_QUEUE, (queue_payload(expected.values()),))
            verify_queue(expected, _records(db))

    def records(self) -> list[DeliveryRecord]:
        """Return the durable queue in its recorded reading order."""
        with closing(sqlite3.connect(self.path)) as db:
            db.row_factory = sqlite3.Row
            return _records(db)

    def claim_due(
        self, now: datetime, *, key: DeliveryKey | None = None
    ) -> list[DeliveryClaim]:
        """Commit a reservation for a selected due entry or each due channel head."""
        with self._transaction() as db:
            rows = db.execute(CLAIM_DUE, claim_parameters(now, key)).fetchall()
        return read_claims(dict(row) for row in rows)

    def record_sent(self, claim: DeliveryClaim, platform_post_id: str) -> None:
        """Record a confirmed platform post, accepting the same confirmation twice."""
        parameters = sent_parameters(claim, platform_post_id)
        with self._transaction() as db:
            if not db.execute(RECORD_SENT, parameters).fetchall():
                raise ValueError(
                    "The attempt is stale or already has a different outcome"
                )

    def reconcile_not_sent(self, claim: DeliveryClaim) -> None:
        """Requeue an attempt confirmed to have finished without a post."""
        with self._transaction() as db:
            if not db.execute(
                REQUEUE, (*claim.delivery.key, claim.attempt_id)
            ).fetchall():
                raise ValueError("Only the current uncertain attempt can be requeued")
