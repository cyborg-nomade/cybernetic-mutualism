"""Plan release announcements and archive replay without sending social posts."""

import re
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from datetime import UTC, datetime, time, timedelta
from typing import Literal
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo

type Destination = Literal["facebook", "threads", "x"]
type Locale = Literal["en", "pt-br"]
type Purpose = Literal["announcement", "replay"]
type DeliveryState = Literal["pending", "sent", "uncertain"]
type DeliveryKey = tuple[str, Destination]

LAUNCH_HOST = "antinomia-imediata.pages.dev"
REPLAY_WEEKDAYS = {1, 3}  # Tuesday and Thursday
LOCALES: tuple[Locale, ...] = ("en", "pt-br")
ROUTES: tuple[tuple[Destination, Locale, str], ...] = (
    ("facebook", "pt-br", "America/Sao_Paulo"),
    ("threads", "pt-br", "America/Sao_Paulo"),
    ("x", "en", "Europe/Berlin"),
)


@dataclass(frozen=True)
class ReleaseEvent:
    """Evidence supplied by the release verifier and the approved schedule."""

    post_id: str
    revision: str
    kind: str
    environment: str
    verified_at: datetime | None
    not_before: datetime
    urls: Mapping[Locale, str]


@dataclass(frozen=True)
class Delivery:
    """One proposed delivery. The key stays stable across retries and corrections."""

    key: DeliveryKey
    locale: Locale
    purpose: Purpose
    revision: str
    url: str
    due_at: datetime


def _utc(value: datetime) -> datetime:
    if value.utcoffset() is None:
        raise ValueError("Release and rehearsal times must include a timezone")
    return value.astimezone(UTC)


def production_url(locale: Locale, url: str) -> str:
    """Require a canonical URL for one edition of the launch site."""
    parts = urlsplit(url)
    prefix = f"/{locale}/"
    if (
        parts.scheme != "https"
        or parts.netloc != LAUNCH_HOST
        or not parts.path.startswith(prefix)
        or parts.path == prefix
        or parts.query
        or parts.fragment
    ):
        raise ValueError(f"Expected a canonical {locale} release URL")
    return url


def _replay_time(not_before: datetime, zone: str) -> datetime:
    local_zone = ZoneInfo(zone)
    day = not_before.astimezone(local_zone).date()
    while True:
        slot = datetime.combine(day, time(12), local_zone)
        if day.weekday() in REPLAY_WEEKDAYS and slot >= not_before:
            return _utc(slot)
        day += timedelta(days=1)


def _verified_links(event: ReleaseEvent) -> dict[Locale, str]:
    if not event.post_id or not re.fullmatch(r"[a-f0-9]{40}", event.revision):
        raise ValueError("A verified release needs a post ID and full source revision")
    return {
        locale: production_url(locale, event.urls.get(locale, "")) for locale in LOCALES
    }


def plan_deliveries(events: Iterable[ReleaseEvent]) -> list[Delivery]:
    """Build the opening queue in reading order from verified production events."""
    queue: dict[DeliveryKey, Delivery] = {}
    last_replay: dict[Destination, datetime] = {}
    for event in events:
        if event.kind not in ("announcement", "replay"):
            continue
        if event.environment != "production" or event.verified_at is None:
            continue
        urls = _verified_links(event)
        initial_due = max(_utc(event.verified_at), _utc(event.not_before))
        purpose: Purpose = "replay" if event.kind == "replay" else "announcement"
        for destination, locale, zone in ROUTES:
            key = (event.post_id, destination)
            if key in queue:
                continue
            due = initial_due
            if purpose == "replay":
                if destination in last_replay:
                    due = max(due, last_replay[destination] + timedelta(seconds=1))
                due = _replay_time(due, zone)
                last_replay[destination] = due
            queue[key] = Delivery(
                key, locale, purpose, event.revision, urls[locale], due
            )
    return list(queue.values())


def next_deliveries(
    queue: Iterable[Delivery],
    states: Mapping[DeliveryKey, DeliveryState],
    now: datetime,
) -> list[Delivery]:
    """Find the first due entry per channel and hold uncertain deliveries."""
    now = _utc(now)
    first: dict[Destination, Delivery] = {}
    for item in queue:
        if states.get(item.key) != "sent":
            first.setdefault(item.key[1], item)
    return [
        item
        for item in first.values()
        if item.due_at <= now and states.get(item.key) != "uncertain"
    ]
