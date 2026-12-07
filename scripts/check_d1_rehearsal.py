"""Verify the hosted D1 rehearsal records using read-only API access."""

import os
from collections.abc import Iterable

from scripts.d1_social_delivery_ledger import D1DeliveryLedger
from scripts.social_delivery_ledger import DeliveryRecord
from scripts.social_rehearsal import DeliveryKey, DeliveryState, Locale

type Observation = tuple[DeliveryKey, Locale, DeliveryState, str | None]

EXPECTED: list[Observation] = [
    (("sample-opening", "facebook"), "pt-br", "sent", "sample-platform-post"),
    (("sample-opening", "threads"), "pt-br", "uncertain", None),
    (("sample-opening", "x"), "en", "uncertain", None),
    (("sample-next", "facebook"), "pt-br", "uncertain", None),
    (("sample-next", "threads"), "pt-br", "pending", None),
    (("sample-next", "x"), "en", "pending", None),
]


def verify_sample(records: Iterable[DeliveryRecord]) -> None:
    """Require the complete sample queue in its recorded order."""
    observed = [
        (
            record.delivery.key,
            record.delivery.locale,
            record.state,
            record.platform_post_id,
        )
        for record in records
    ]
    if observed != EXPECTED:
        raise RuntimeError("Unexpected records or delivery states in the D1 rehearsal")


def _read_configuration(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise RuntimeError(f"Set {name} in the d1-rehearsal environment")
    return value


def main() -> None:
    """Check the existing records without creating or changing any rows."""
    ledger = D1DeliveryLedger(
        _read_configuration("D1_ACCOUNT_ID"),
        _read_configuration("D1_DATABASE_ID"),
        _read_configuration("D1_READ_TOKEN"),
    )
    verify_sample(ledger.records())
    print("Verified six D1 sample records: one sent, three uncertain, two pending.")


if __name__ == "__main__":
    main()
