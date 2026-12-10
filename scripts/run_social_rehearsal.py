"""Report a sample social queue using the same planner as the rehearsal tests."""

import argparse
import json
from dataclasses import asdict
from datetime import UTC, datetime
from pathlib import Path
from tempfile import TemporaryDirectory
from zoneinfo import ZoneInfo

from scripts.run_due_social import DeliveryResult, deliver_due
from scripts.social_delivery_ledger import DeliveryLedger, DeliveryRecord
from scripts.social_meta import MetaDestination
from scripts.social_rehearsal import (
    LAUNCH_HOST,
    Delivery,
    DeliveryState,
    ReleaseEvent,
    next_deliveries,
    plan_deliveries,
)

SAMPLE_TIME = "2027-01-05T15:15:00Z"
SAMPLE_RELEASE_TIME = datetime(2027, 1, 1, 12, tzinfo=UTC)
ZONES = ("Europe/Berlin", "America/Sao_Paulo")
META_DESTINATIONS: tuple[MetaDestination, ...] = ("facebook", "threads")


def _sample_release(post_id: str, kind: str) -> ReleaseEvent:
    return ReleaseEvent(
        post_id=post_id,
        revision="a" * 40,
        kind=kind,
        environment="production",
        verified_at=SAMPLE_RELEASE_TIME,
        not_before=SAMPLE_RELEASE_TIME,
        urls={
            "en": f"https://{LAUNCH_HOST}/en/{post_id}/",
            "pt-br": f"https://{LAUNCH_HOST}/pt-br/{post_id}/",
        },
    )


def _delivery(item: Delivery, state: DeliveryState) -> dict[str, str]:
    post, destination = item.key
    return {
        "post": post,
        "destination": destination,
        "locale": item.locale,
        "purpose": item.purpose,
        "due_at": item.due_at.isoformat(),
        "status": state,
    }


def _as_of(argument: str) -> datetime:
    try:
        parsed = datetime.fromisoformat(argument)
    except ValueError as error:
        raise argparse.ArgumentTypeError("Use ISO 8601 with a time offset") from error
    if parsed.utcoffset() is None:
        raise argparse.ArgumentTypeError("Use ISO 8601 with a time offset")
    return parsed.astimezone(UTC)


def _sample_records(
    now: datetime,
) -> tuple[list[DeliveryRecord], dict[MetaDestination, DeliveryResult]]:
    queue = plan_deliveries(
        [
            _sample_release("sample-manifesto", "announcement"),
            _sample_release("sample-archive-1", "replay"),
            _sample_release("sample-archive-2", "replay"),
        ]
    )
    with TemporaryDirectory() as directory:
        path = Path(directory) / "deliveries.sqlite3"
        ledger = DeliveryLedger(path)
        ledger.enqueue(queue)
        for claim in ledger.claim_due(SAMPLE_RELEASE_TIME):
            destination = claim.delivery.key[1]
            if destination != "threads":
                ledger.record_sent(claim, f"sample-{destination}-post")
        reopened = DeliveryLedger(path)
        records = reopened.records()
        captions = dict.fromkeys(queue, "Synthetic rehearsal caption")
        decisions = {
            destination: deliver_due(reopened, destination, captions, now)
            for destination in META_DESTINATIONS
        }
        if reopened.records() != records:
            raise RuntimeError("The dry-run delivery check changed the sample queue")
        return records, decisions


def main() -> None:
    """Print the sample queue, its due items, and the runner's clocks."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--as-of", type=_as_of, default=SAMPLE_TIME)
    parser.add_argument(
        "--cron", default="", help="Cron expression that triggered the run"
    )
    parser.add_argument("--scheduled-for", type=_as_of)
    parser.add_argument("--timer-started-at", type=_as_of)
    args = parser.parse_args()
    observed_at = datetime.now(UTC)
    if (args.scheduled_for is None) != (args.timer_started_at is None):
        parser.error("The handoff requires both the scheduled time and timer start")
    if (
        args.scheduled_for
        and not args.scheduled_for <= args.timer_started_at <= observed_at
    ):
        parser.error("The timer timestamps must precede the runner and follow the slot")
    as_of: datetime = args.as_of
    records, decisions = _sample_records(as_of)
    queue = [record.delivery for record in records]
    states = {record.delivery.key: record.state for record in records}
    report = {
        "mode": "rehearsal",
        "as_of": as_of.isoformat(),
        "trigger_cron": args.cron or None,
        "observed_at": observed_at.isoformat(),
        "handoff": {
            "scheduled_for": args.scheduled_for.isoformat(),
            "timer_started_at": args.timer_started_at.isoformat(),
            "runner_delay_seconds": (observed_at - args.scheduled_for).total_seconds(),
        }
        if args.scheduled_for
        else None,
        "delivery_runner": {
            destination: asdict(result) for destination, result in decisions.items()
        },
        "local_clocks": {
            zone: observed_at.astimezone(ZoneInfo(zone)).isoformat() for zone in ZONES
        },
        "queue": [_delivery(item, states.get(item.key, "pending")) for item in queue],
        "due": [
            _delivery(item, "pending") for item in next_deliveries(queue, states, as_of)
        ],
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
