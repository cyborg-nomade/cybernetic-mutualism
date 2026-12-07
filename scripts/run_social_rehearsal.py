"""Report a sample social queue using the same planner as the rehearsal tests."""

import argparse
import json
from datetime import UTC, datetime
from pathlib import Path
from tempfile import TemporaryDirectory
from zoneinfo import ZoneInfo

from scripts.social_delivery_ledger import DeliveryLedger, DeliveryRecord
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


def _sample_records() -> list[DeliveryRecord]:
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
        return DeliveryLedger(path).records()


def main() -> None:
    """Print the sample queue, its due items, and the runner's clocks."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--as-of", type=_as_of, default=SAMPLE_TIME)
    parser.add_argument(
        "--cron", default="", help="Cron expression that triggered the run"
    )
    args = parser.parse_args()
    as_of: datetime = args.as_of
    records = _sample_records()
    queue = [record.delivery for record in records]
    states = {record.delivery.key: record.state for record in records}
    observed_at = datetime.now(UTC)
    report = {
        "mode": "rehearsal",
        "as_of": as_of.isoformat(),
        "trigger_cron": args.cron or None,
        "observed_at": observed_at.isoformat(),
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
