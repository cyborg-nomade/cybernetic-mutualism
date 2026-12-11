"""Rehearse social distribution from fixture releases and delivery records."""

from dataclasses import replace
from datetime import UTC, datetime

import pytest

from scripts.social_rehearsal import (
    LAUNCH_HOST,
    DeliveryKey,
    DeliveryState,
    ReleaseEvent,
    next_deliveries,
    plan_deliveries,
)


def release(post_id: str, kind: str = "announcement") -> ReleaseEvent:
    """Return a fixture based on the tentative launch date."""
    return ReleaseEvent(
        post_id=post_id,
        revision="a" * 40,
        kind=kind,
        environment="production",
        verified_at=datetime(2027, 1, 1, 11, tzinfo=UTC),
        not_before=datetime(2027, 1, 1, 12, tzinfo=UTC),
        urls={
            "en": f"https://{LAUNCH_HOST}/en/{post_id}/",
            "pt-br": f"https://{LAUNCH_HOST}/pt-br/{post_id}/",
        },
    )


def test_routes_the_manifesto_once_and_ignores_other_events():
    """Each channel receives the intended edition of the same public release."""
    manifesto = release("manifesto")
    excluded = [
        replace(manifesto, kind="wordpress_handoff"),
        replace(manifesto, kind="correction"),
        replace(manifesto, kind="translation"),
        replace(manifesto, environment="preview"),
        replace(manifesto, verified_at=None),
    ]
    assert plan_deliveries(excluded) == []

    queue = plan_deliveries([*excluded, manifesto, replace(manifesto, kind="replay")])
    assert [(item.key[1], item.locale, item.url) for item in queue] == [
        ("facebook", "pt-br", manifesto.urls["pt-br"]),
        ("threads", "pt-br", manifesto.urls["pt-br"]),
        ("x", "en", manifesto.urls["en"]),
    ]
    assert all(item.due_at == manifesto.not_before for item in queue)
    assert all(item.purpose == "announcement" for item in queue)


def test_replay_slots_follow_the_proposed_local_cadence():
    """Subsequent archive essays get the next local replay slot."""
    queue = plan_deliveries([release("first", "replay"), release("second", "replay")])
    assert {item.key: item.due_at for item in queue} == {
        ("first", "x"): datetime(2027, 1, 5, 11, tzinfo=UTC),
        ("first", "facebook"): datetime(2027, 1, 5, 15, tzinfo=UTC),
        ("first", "threads"): datetime(2027, 1, 5, 15, tzinfo=UTC),
        ("second", "x"): datetime(2027, 1, 7, 11, tzinfo=UTC),
        ("second", "facebook"): datetime(2027, 1, 7, 15, tzinfo=UTC),
        ("second", "threads"): datetime(2027, 1, 7, 15, tzinfo=UTC),
    }


def test_berlin_noon_follows_daylight_saving():
    """The Berlin clock changes while São Paulo stays at UTC-03:00."""
    event = replace(
        release("archive", "replay"), not_before=datetime(2027, 3, 29, tzinfo=UTC)
    )
    queue = plan_deliveries([event])
    assert {item.key[1]: item.due_at for item in queue} == {
        "x": datetime(2027, 3, 30, 10, tzinfo=UTC),
        "facebook": datetime(2027, 3, 30, 15, tzinfo=UTC),
        "threads": datetime(2027, 3, 30, 15, tzinfo=UTC),
    }


def test_missed_run_and_uncertain_delivery_do_not_break_reading_order():
    """Resume independently per destination after a delayed poll."""
    queue = plan_deliveries([release("manifesto"), release("point-1", "replay")])
    states: dict[DeliveryKey, DeliveryState] = {
        ("manifesto", "facebook"): "sent",
        ("manifesto", "threads"): "uncertain",
    }
    assert next_deliveries(queue, {}, datetime(2027, 1, 1, 10, tzinfo=UTC)) == []
    assert {
        item.key
        for item in next_deliveries(queue, states, datetime(2027, 1, 8, tzinfo=UTC))
    } == {("point-1", "facebook"), ("manifesto", "x")}


def test_verified_release_rejects_preview_url_or_missing_language():
    """Both localized URLs must be valid before a queue can be produced."""
    event = release("manifesto")
    for urls in (
        {
            **event.urls,
            "pt-br": "https://antinomia-imediata-review.pages.dev/pt-br/manifesto/",
        },
        {"en": event.urls["en"]},
    ):
        with pytest.raises(ValueError, match="canonical pt-br release URL"):
            plan_deliveries([replace(event, urls=urls)])


def test_rejects_ambiguous_time_and_short_revision():
    """A fixture cannot stand for a verified release without its full identity."""
    event = release("manifesto")
    with pytest.raises(ValueError, match="full source revision"):
        plan_deliveries([replace(event, revision="a" * 7)])
    with pytest.raises(ValueError, match="must include a timezone"):
        plan_deliveries([replace(event, not_before=datetime(2027, 1, 1, 12))])
