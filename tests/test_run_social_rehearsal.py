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
