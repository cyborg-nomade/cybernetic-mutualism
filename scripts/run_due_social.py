"""Check or deliver one due Facebook or Threads announcement from the shared queue."""

import argparse
import json
import os
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Literal, Protocol

from scripts.check_social_account import SETTINGS
from scripts.d1_social_delivery_ledger import D1DeliveryLedger
from scripts.social_delivery_ledger import (
    DeliveryClaim,
    DeliveryRecord,
    as_utc,
    read_delivery,
)
from scripts.social_meta import MetaDestination, MetaPublisher
from scripts.social_rehearsal import Delivery, DeliveryKey

type Publish = Callable[[Delivery, str], str]
type Outcome = Literal[
    "idle", "blocked", "overdue", "missing-caption", "ready", "unconfirmed", "sent"
]


class Queue(Protocol):
    """The queue operations shared by SQLite and D1."""

    def records(self) -> list[DeliveryRecord]:
        """Read the records in approved order."""

    def claim_due(
        self, now: datetime, *, key: DeliveryKey | None = None
    ) -> list[DeliveryClaim]:
        """Reserve the selected due delivery if it is still available."""

    def record_sent(self, claim: DeliveryClaim, platform_post_id: str) -> None:
        """Record the platform confirmation."""


@dataclass(frozen=True)
class DeliveryResult:
    """The outcome of one check or attempt, with no credential or caption data."""

    outcome: Outcome
    post_id: str = ""
    detail: str = ""


def deliver_due(
    queue: Queue,
    destination: MetaDestination,
    approved_captions: Mapping[Delivery, str],
    now: datetime,
    *,
    maximum_delay: timedelta | None = None,
    publish: Publish | None = None,
) -> DeliveryResult:
    """Check the channel's head and reserve it only for an authorized attempt."""
    now = as_utc(now)
    head = next(
        (
            record
            for record in queue.records()
            if record.delivery.key[1] == destination and record.state != "sent"
        ),
        None,
    )
    if head is None or head.delivery.due_at > now:
        return DeliveryResult("idle")
    delivery = head.delivery
    post_id = delivery.key[0]
    if head.state == "uncertain":
        return DeliveryResult("blocked", post_id)
    if maximum_delay is not None and now - delivery.due_at > maximum_delay:
        return DeliveryResult("overdue", post_id)
    caption = approved_captions.get(delivery, "").strip()
    if not caption:
        return DeliveryResult("missing-caption", post_id)
    if publish is None:
        return DeliveryResult("ready", post_id)
    return _publish_claim(queue, delivery, now, caption, publish)


def _publish_claim(
    queue: Queue, delivery: Delivery, now: datetime, caption: str, publish: Publish
) -> DeliveryResult:
    key = delivery.key
    claims = queue.claim_due(now, key=key)
    if not claims:
        return DeliveryResult("idle")
    (claim,) = claims
    if claim.delivery != delivery:
        return DeliveryResult(
            "unconfirmed", key[0], "Delivery changed during reservation"
        )
    try:
        platform_id = publish(claim.delivery, caption)
        queue.record_sent(claim, platform_id)
    except (RuntimeError, ValueError) as error:
        return DeliveryResult("unconfirmed", key[0], str(error))
    return DeliveryResult("sent", key[0], platform_id)


def _environment(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise ValueError(f"Set {name} for the social delivery runner")
    return value


def _read_captions(path: Path) -> dict[Delivery, str]:
    captions: dict[Delivery, str] = {}
    for row in json.loads(path.read_text(encoding="utf-8")):
        delivery = read_delivery(row)
        caption = row["caption"].strip()
        if not caption or captions.setdefault(delivery, caption) != caption:
            raise ValueError(f"Missing or conflicting caption for {delivery.key}")
    return captions


def main() -> None:
    """Report by default and require explicit configuration for external posts."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", choices=SETTINGS)
    parser.add_argument("--captions", type=Path, required=True)
    parser.add_argument("--max-delay-minutes", type=int)
    parser.add_argument("--send", action="store_true", help="Attempt a public post")
    args = parser.parse_args()
    if args.send and os.getenv("SOCIAL_DELIVERY_ENABLED") != "true":
        parser.error("Social delivery is paused")
    if args.max_delay_minutes is not None and args.max_delay_minutes < 0:
        parser.error("Maximum delay must be zero or more minutes")
    destination: MetaDestination = args.destination
    account, token = SETTINGS[destination]
    queue = D1DeliveryLedger.from_environment()
    publish = (
        MetaPublisher(destination, _environment(account), _environment(token)).publish
        if args.send
        else None
    )
    maximum_delay = (
        timedelta(minutes=args.max_delay_minutes)
        if args.max_delay_minutes is not None
        else None
    )
    result = deliver_due(
        queue,
        destination,
        _read_captions(args.captions),
        datetime.now(UTC),
        maximum_delay=maximum_delay,
        publish=publish,
    )
    print(
        " ".join(
            part
            for part in (destination, result.outcome, result.post_id, result.detail)
            if part
        )
    )
    if result.outcome in ("unconfirmed", "missing-caption", "overdue", "blocked"):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
