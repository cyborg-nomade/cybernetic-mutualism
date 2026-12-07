"""Persist the social queue and reconcile delivery attempts without sending posts."""

import sqlite3
from collections.abc import Iterable, Iterator
from contextlib import closing, contextmanager
from dataclasses import dataclass, replace
from datetime import UTC, datetime
from pathlib import Path
from typing import cast
from uuid import uuid4

from scripts.social_rehearsal import (
    Delivery,
    DeliveryState,
    Destination,
    Locale,
    Purpose,
    next_deliveries,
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


def _read_record(row: sqlite3.Row) -> DeliveryRecord:
    delivery = Delivery(
        key=(row["post_id"], cast(Destination, row["destination"])),
        locale=cast(Locale, row["locale"]),
        purpose=cast(Purpose, row["purpose"]),
        revision=row["revision"],
        url=row["url"],
        due_at=datetime.fromisoformat(row["due_at"]),
    )
    return DeliveryRecord(
        delivery,
        cast(DeliveryState, row["state"]),
        row["attempt_id"],
        row["platform_post_id"],
    )


def _records(db: sqlite3.Connection) -> list[DeliveryRecord]:
    return [
        _read_record(row)
        for row in db.execute("SELECT * FROM deliveries ORDER BY position")
    ]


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
        with self._transaction() as db:
            existing = {record.delivery.key: record.delivery for record in _records(db)}
            for item in queue:
                if item.due_at.utcoffset() is None:
                    raise ValueError("Delivery due time must include a timezone")
                delivery = replace(item, due_at=item.due_at.astimezone(UTC))
                prior = existing.get(delivery.key)
                if prior is not None:
                    if prior != delivery:
                        raise ValueError(
                            f"Queue entry {delivery.key} already has different content"
                        )
                    continue
                db.execute(
                    """INSERT INTO deliveries
                       (post_id, destination, locale, purpose, revision, url, due_at)
                       VALUES (?, ?, ?, ?, ?, ?, ?)""",
                    (
                        *delivery.key,
                        delivery.locale,
                        delivery.purpose,
                        delivery.revision,
                        delivery.url,
                        delivery.due_at.isoformat(),
                    ),
                )
                existing[delivery.key] = delivery

    def records(self) -> list[DeliveryRecord]:
        """Return the durable queue in its recorded reading order."""
        with closing(sqlite3.connect(self.path)) as db:
            db.row_factory = sqlite3.Row
            return _records(db)

    def claim_due(self, now: datetime) -> list[DeliveryClaim]:
        """Reserve one due entry per destination and commit its uncertain state."""
        with self._transaction() as db:
            records = _records(db)
            due = next_deliveries(
                (record.delivery for record in records),
                {record.delivery.key: record.state for record in records},
                now,
            )
            claims = [DeliveryClaim(delivery, uuid4().hex) for delivery in due]
            db.executemany(
                """UPDATE deliveries SET state = 'uncertain', attempt_id = ?
                   WHERE post_id = ? AND destination = ?""",
                [(claim.attempt_id, *claim.delivery.key) for claim in claims],
            )
            return claims

    def record_sent(self, claim: DeliveryClaim, platform_post_id: str) -> None:
        """Record a confirmed platform post, accepting the same confirmation twice."""
        platform_post_id = platform_post_id.strip()
        if not platform_post_id:
            raise ValueError("A confirmed delivery needs a platform post ID")
        with self._transaction() as db:
            result = db.execute(
                """UPDATE deliveries SET state = 'sent', platform_post_id = ?
                   WHERE post_id = ? AND destination = ? AND attempt_id = ?
                   AND (state = 'uncertain'
                        OR (state = 'sent' AND platform_post_id = ?))""",
                (
                    platform_post_id,
                    *claim.delivery.key,
                    claim.attempt_id,
                    platform_post_id,
                ),
            )
            if result.rowcount != 1:
                raise ValueError(
                    "The attempt is stale or already has a different outcome"
                )

    def reconcile_not_sent(self, claim: DeliveryClaim) -> None:
        """Requeue an attempt confirmed to have finished without a post."""
        with self._transaction() as db:
            result = db.execute(
                """UPDATE deliveries SET state = 'pending', attempt_id = NULL
                   WHERE post_id = ? AND destination = ? AND attempt_id = ?
                   AND state = 'uncertain'""",
                (*claim.delivery.key, claim.attempt_id),
            )
            if result.rowcount != 1:
                raise ValueError("Only the current uncertain attempt can be requeued")
