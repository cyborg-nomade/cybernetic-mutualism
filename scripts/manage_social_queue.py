"""Append verified releases or record manual delivery and recovery in D1."""

import argparse
import json
import re
from datetime import UTC, datetime
from pathlib import Path

from scripts.d1_social_delivery_ledger import D1DeliveryLedger
from scripts.social_delivery_ledger import DeliveryClaim, read_delivery
from scripts.social_rehearsal import ROUTES, DeliveryKey, production_url


def _append(ledger: D1DeliveryLedger, receipt: Path) -> None:
    deliveries = [
        read_delivery(row) for row in json.loads(receipt.read_text(encoding="utf-8"))
    ]
    locales = {destination: locale for destination, locale, _ in ROUTES}
    for delivery in deliveries:
        if (
            locales.get(delivery.key[1]) != delivery.locale
            or delivery.purpose not in ("announcement", "replay")
            or not re.fullmatch(r"[a-z0-9][a-z0-9-]*", delivery.key[0])
            or not re.fullmatch(r"[a-f0-9]{40}", delivery.revision)
        ):
            raise ValueError(f"Invalid verified release record for {delivery.key}")
        production_url(delivery.locale, delivery.url)
    ledger.enqueue(deliveries)


def _recover(ledger: D1DeliveryLedger, args: argparse.Namespace) -> None:
    key: DeliveryKey = (args.post_id, args.destination)
    matching = next(
        (record for record in ledger.records() if record.delivery.key == key), None
    )
    if matching is None or matching.attempt_id != args.attempt_id:
        raise ValueError("The selected delivery attempt is stale or does not exist")
    claim = DeliveryClaim(matching.delivery, args.attempt_id)
    if args.command == "requeue":
        ledger.reconcile_not_sent(claim)
    else:
        ledger.record_sent(claim, args.platform_post_id)


def _arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("initialize", help="Create the queue table")
    commands.add_parser("list", help="List the queue and current outcomes")
    append = commands.add_parser("append", help="Append a saved release receipt")
    append.add_argument("receipt", type=Path)
    reserve = commands.add_parser(
        "reserve-x", help="Reserve the due X entry before manual posting"
    )
    reserve.add_argument("post_id")
    for command in ("confirm", "requeue"):
        outcome = commands.add_parser(command)
        outcome.add_argument(
            "destination", choices=[destination for destination, _, _ in ROUTES]
        )
        outcome.add_argument("post_id")
        outcome.add_argument("attempt_id")
        if command == "confirm":
            outcome.add_argument("platform_post_id")
    return parser.parse_args()


def main() -> None:
    """Use explicit queue operations without contacting a social platform."""
    args = _arguments()
    ledger = D1DeliveryLedger.from_environment()
    match args.command:
        case "initialize":
            ledger.initialize()
        case "append":
            _append(ledger, args.receipt)
        case "list":
            for record in ledger.records():
                print(
                    record.state,
                    *record.delivery.key,
                    record.delivery.due_at.isoformat(),
                    record.delivery.url,
                    record.attempt_id or "-",
                    record.platform_post_id or "-",
                )
        case "reserve-x":
            claims = ledger.claim_due(datetime.now(UTC), key=(args.post_id, "x"))
            if not claims:
                raise SystemExit("The X delivery is not available")
            (claim,) = claims
            print(claim.attempt_id, claim.delivery.url)
        case _:
            _recover(ledger, args)


if __name__ == "__main__":
    main()
