"""Exercise the scheduler rehearsal entry point used in GitHub Actions."""

import json
import sys
from datetime import datetime

import pytest

from scripts.run_social_rehearsal import main


def command(monkeypatch: pytest.MonkeyPatch, *args: str) -> None:
    """Run the rehearsal command with no delivery configuration."""
    monkeypatch.setattr(sys, "argv", ["scripts.run_social_rehearsal", *args])
    main()


def test_default_report_matches_the_sample_slot(monkeypatch, capsys):
    """The report distinguishes the test clock from actual runner time."""
    cron = "11 12 * * 2,4"
    command(monkeypatch, "--cron", cron)
    report = json.loads(capsys.readouterr().out)
    assert report["mode"] == "rehearsal"
    assert report["trigger_cron"] == cron
    assert report["handoff"] is None
    assert report["as_of"] == "2027-01-05T15:15:00+00:00"
    assert {item["destination"] for item in report["due"]} == {"facebook", "x"}
    assert {item["post"] for item in report["due"]} == {"sample-archive-1"}
    assert {
        item["destination"] for item in report["queue"] if item["status"] == "uncertain"
    } == {"threads"}
    observed_at = datetime.fromisoformat(report["observed_at"])
    assert set(report["local_clocks"]) == {"Europe/Berlin", "America/Sao_Paulo"}
    assert all(
        datetime.fromisoformat(local_time) == observed_at
        for local_time in report["local_clocks"].values()
    )
    assert report["delivery_runner"] == {
        "facebook": {"outcome": "ready", "post_id": "sample-archive-1", "detail": ""},
        "threads": {"outcome": "blocked", "post_id": "sample-manifesto", "detail": ""},
    }


def test_handoff_records_both_clocks_and_runner_delay(monkeypatch, capsys):
    """The report separates the cron slot from the two actual start clocks."""
    command(
        monkeypatch,
        "--scheduled-for",
        "2024-01-01T12:06:00Z",
        "--timer-started-at",
        "2024-01-01T12:06:34.120Z",
    )
    report = json.loads(capsys.readouterr().out)
    handoff = report["handoff"]
    assert handoff["scheduled_for"] == "2024-01-01T12:06:00+00:00"
    assert handoff["timer_started_at"] == "2024-01-01T12:06:34.120000+00:00"
    assert (
        handoff["runner_delay_seconds"]
        == (
            datetime.fromisoformat(report["observed_at"])
            - datetime.fromisoformat(handoff["scheduled_for"])
        ).total_seconds()
    )


@pytest.mark.parametrize("timer_start", [None, "2024-01-01T12:05:59Z"])
def test_handoff_rejects_missing_or_inconsistent_clocks(
    monkeypatch, capsys, timer_start
):
    """Malformed handoff data cannot be reported as a successful timing sample."""
    flags = ["--scheduled-for", "2024-01-01T12:06:00Z"]
    if timer_start:
        flags.extend(["--timer-started-at", timer_start])
    with pytest.raises(SystemExit):
        command(monkeypatch, *flags)
    assert "timer" in capsys.readouterr().err


def test_manual_run_can_rehearse_a_later_poll(monkeypatch, capsys):
    """A missed run preserves the first due slot in each channel."""
    command(monkeypatch, "--as-of", "2027-01-08T12:15:00+01:00")
    report = json.loads(capsys.readouterr().out)
    assert report["as_of"] == "2027-01-08T11:15:00+00:00"
    assert sorted(item["destination"] for item in report["due"]) == ["facebook", "x"]
    assert {item["post"] for item in report["due"]} == {"sample-archive-1"}


def test_manual_run_rejects_an_ambiguous_time(monkeypatch, capsys):
    """The CLI requires an explicit timezone for a manual fixture override."""
    for argument in ("2027-01-05T15:15:00", "tomorrow"):
        with pytest.raises(SystemExit) as error:
            command(monkeypatch, "--as-of", argument)
        assert error.value.code
        assert "Use ISO 8601 with a time offset" in capsys.readouterr().err
