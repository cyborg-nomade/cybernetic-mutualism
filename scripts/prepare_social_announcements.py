"""Prepare the captioned production queue after verifying both editions are live."""

import argparse
import json
from collections.abc import Mapping
from datetime import UTC, date, datetime, time
from pathlib import Path
from typing import Any
from zoneinfo import ZoneInfo

from scripts.social_delivery_ledger import queue_payload
from scripts.social_rehearsal import ROUTES, Delivery
from scripts.verify_social_release import (
    ApprovedPost,
    _read_public_page,
    verify_release,
)

BERLIN = ZoneInfo("Europe/Berlin")
EARLIEST = date(2027, 1, 1)


def prepare(
    record: Mapping[str, Any],
    captions: Mapping[str, str],
    revision: str,
    now: datetime,
) -> list[dict[str, Any]]:
    """Bind reviewed captions to live releases and produce stable queue rows."""
    opening = date.fromisoformat(record["entries"][0]["date"])
    if opening < EARLIEST or now < datetime.combine(opening, time(12), BERLIN):
        raise ValueError("The social publishing cutover has not arrived")
    entries = {entry["key"]: entry for entry in record["entries"]}
    posts = [
        ApprovedPost(
            key,
            "announcement",
            datetime.combine(date.fromisoformat(entry["date"]), time(12), BERLIN),
            record["urls"][key],
        )
        for key, entry in entries.items()
        if key in captions
    ]
    events = verify_release(
        posts,
        revision,
        {"revision": record["build"], "files": record["assets"]},
        now,
        _read_public_page,
    )
    deliveries = [
        Delivery(
            (event.post_id, destination),
            locale,
            "announcement",
            entries[event.post_id]["revision"],
            event.urls[locale],
            event.not_before.astimezone(UTC),
        )
        for event in events
        for destination, locale, _ in ROUTES
    ]
    rows: list[dict[str, Any]] = json.loads(queue_payload(deliveries))
    for row in rows:
        row["caption"] = captions[row["post_id"]].strip()
        if not row["caption"]:
            raise ValueError(f"Missing approved caption for {row['post_id']}")
    return rows


def main() -> None:
    """Write a queue receipt without contacting D1 or social platforms."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", required=True, type=Path)
    parser.add_argument("--captions", required=True, type=Path)
    parser.add_argument("--revision", required=True)
    args = parser.parse_args()
    rows = prepare(
        json.loads(args.build.read_text(encoding="utf-8")),
        json.loads(args.captions.read_text(encoding="utf-8")),
        args.revision,
        datetime.now(UTC),
    )
    print(json.dumps(rows, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
