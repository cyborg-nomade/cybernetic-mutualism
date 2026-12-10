"""Rehearse the due-time sender with a persistent queue and synthetic transports."""

import json
from dataclasses import replace
from datetime import UTC, datetime, timedelta

import pytest

from scripts.manage_social_queue import main as manage_queue
from scripts.run_due_social import deliver_due, main
from scripts.social_delivery_ledger import DeliveryLedger, queue_payload
from scripts.social_rehearsal import LAUNCH_HOST, LOCALES, ReleaseEvent, plan_deliveries

NOW = datetime(2027, 1, 1, 12, tzinfo=UTC)


@pytest.fixture
def prepared_queue(tmp_path):
    """Set up two due posts, with approved captions pinned to each delivery."""
    ledger = DeliveryLedger(tmp_path / "social.sqlite3")
    queue = plan_deliveries(
        ReleaseEvent(
            slug,
            "a" * 40,
            "announcement",
            "production",
            NOW,
            NOW,
            {locale: f"https://{LAUNCH_HOST}/{locale}/{slug}/" for locale in LOCALES},
        )
        for slug in ("opening", "second")
    )
    ledger.enqueue(queue)
    return ledger, dict.fromkeys(queue, "Reviewed caption")


def test_dry_run_future_and_late_clock_never_claim(prepared_queue):
    """A dry run shows what is due and can flag a missed posting window."""
    ledger, captions = prepared_queue
    assert (
        deliver_due(ledger, "facebook", captions, NOW - timedelta(seconds=1)).outcome
        == "idle"
    )
    assert deliver_due(ledger, "facebook", captions, NOW).outcome == "ready"
    assert (
        deliver_due(
            ledger,
            "facebook",
            captions,
            NOW + timedelta(hours=10),
            maximum_delay=timedelta(minutes=30),
            publish=lambda *_: pytest.fail("overdue transport called"),
        ).outcome
        == "overdue"
    )
    assert {record.state for record in ledger.records()} == {"pending"}


def test_only_exact_caption_record_can_send(prepared_queue):
    """A caption from another revision cannot authorize a delivery attempt."""
    ledger, captions = prepared_queue
    first = ledger.records()[0].delivery
    captions[replace(first, revision="b" * 40)] = captions.pop(first)
    outcome = deliver_due(
        ledger,
        "facebook",
        captions,
        NOW,
        publish=lambda *_: pytest.fail("transport called with the wrong approval"),
    )
    assert outcome.outcome == "missing-caption"
    assert {record.state for record in ledger.records()} == {"pending"}


def test_uncertain_threads_holds_one_channel_and_leaves_x_for_manual_use(
    prepared_queue,
):
    """A lost response cannot repeat or block a separate destination."""
    ledger, captions = prepared_queue

    def timeout(*_):
        raise RuntimeError("synthetic timeout")

    assert (
        deliver_due(ledger, "threads", captions, NOW, publish=timeout).outcome
        == "unconfirmed"
    )
    assert (
        deliver_due(ledger, "threads", captions, NOW, publish=timeout).outcome
        == "blocked"
    )
    first = deliver_due(ledger, "facebook", captions, NOW, publish=lambda *_: "101")
    second = deliver_due(ledger, "facebook", captions, NOW, publish=lambda *_: "102")
    assert (first.post_id, second.post_id) == ("opening", "second")
    assert [
        (record.state, record.platform_post_id)
        for record in ledger.records()
        if record.delivery.key[1] == "facebook"
    ] == [("sent", "101"), ("sent", "102")]
    assert {
        record.state for record in ledger.records() if record.delivery.key[1] == "x"
    } == {"pending"}


def test_selected_reservation_never_advances_if_another_worker_wins(prepared_queue):
    """The worker cannot reserve a later post using the earlier post's caption."""
    ledger, _ = prepared_queue
    (first,) = ledger.claim_due(NOW, key=("opening", "facebook"))
    ledger.record_sent(first, "123")
    assert ledger.claim_due(NOW, key=first.delivery.key) == []
    assert (ledger.records()[3].state, ledger.records()[3].attempt_id) == (
        "pending",
        None,
    )


def test_cli_holds_send_while_delivery_is_paused(monkeypatch, capsys):
    """The send command stops before loading any credential or contacting a service."""
    monkeypatch.delenv("SOCIAL_DELIVERY_ENABLED", raising=False)
    monkeypatch.setattr(
        "sys.argv",
        ["run_due_social", "facebook", "--send", "--captions", "unused.json"],
    )
    with pytest.raises(SystemExit):
        main()
    assert "Social delivery is paused" in capsys.readouterr().err


def test_operator_can_append_reserve_and_confirm_manual_x(
    monkeypatch, prepared_queue, tmp_path, capsys
):
    """The operator can record one X send and cannot claim that post again."""
    original, _ = prepared_queue
    ledger = DeliveryLedger(tmp_path / "operator.sqlite3")
    monkeypatch.setattr(
        "scripts.manage_social_queue.D1DeliveryLedger.from_environment", lambda: ledger
    )
    receipt = tmp_path / "verified.json"
    receipt.write_text(
        queue_payload(
            replace(record.delivery, due_at=datetime(2026, 1, 1, tzinfo=UTC))
            for record in original.records()
        )
    )

    def run(*arguments):
        monkeypatch.setattr("sys.argv", ["manage_social_queue", *arguments])
        manage_queue()

    run("append", str(receipt))
    run("append", str(receipt))
    run("reserve-x", "opening")
    attempt, url = capsys.readouterr().out.split()
    assert url.endswith("/en/opening/")
    run("confirm", "x", "opening", attempt, "456")
    with pytest.raises(SystemExit, match="not available"):
        run("reserve-x", "opening")
    assert ledger.records()[2].platform_post_id == "456"
    unverified_rows = json.loads(receipt.read_text())
    unverified_rows[0]["url"] = (
        "https://antinomia-imediata-review.pages.dev/pt-br/opening/"
    )
    receipt.write_text(json.dumps(unverified_rows))
    with pytest.raises(ValueError, match="canonical"):
        run("append", str(receipt))
