"""Check the read-only verification entry point for the hosted D1 rehearsal."""

from dataclasses import replace
from datetime import UTC, datetime

import pytest

from scripts.check_d1_rehearsal import main, verify_sample
from scripts.social_delivery_ledger import DeliveryLedger
from scripts.social_rehearsal import LAUNCH_HOST, LOCALES, ReleaseEvent, plan_deliveries


@pytest.fixture
def records(tmp_path):
    """Recreate the six sample rows from the hosted console check."""
    moment = datetime(2027, 1, 1, 12, tzinfo=UTC)
    ledger = DeliveryLedger(tmp_path / "sample.sqlite3")
    ledger.enqueue(
        plan_deliveries(
            ReleaseEvent(
                post,
                "a" * 40,
                "announcement",
                "production",
                moment,
                moment,
                {
                    locale: f"https://{LAUNCH_HOST}/{locale}/{post}/"
                    for locale in LOCALES
                },
            )
            for post in ("sample-opening", "sample-next")
        )
    )
    first_claims = ledger.claim_due(moment)
    ledger.record_sent(first_claims[0], "sample-platform-post")
    ledger.claim_due(moment)
    return ledger.records()


def test_read_only_command_verifies_sample_outcomes(records, monkeypatch, capsys):
    """A client with only a read method can complete the check."""

    class ReadOnlyClient:
        @staticmethod
        def records():
            return records

    monkeypatch.setenv("D1_ACCOUNT_ID", "sample-account")
    monkeypatch.setenv("D1_DATABASE_ID", "sample-database")
    monkeypatch.setenv("D1_READ_TOKEN", "sample-token")

    def connect(account, database, token):
        assert (account, database, token) == (
            "sample-account",
            "sample-database",
            "sample-token",
        )
        return ReadOnlyClient()

    monkeypatch.setattr("scripts.check_d1_rehearsal.D1DeliveryLedger", connect)
    main()
    captured = capsys.readouterr().out
    assert "one sent, three uncertain, two pending" in captured
    assert "sample-token" not in captured


def test_changed_or_extra_rehearsal_rows_fail(records):
    """Fail if the rows differ in count, order, or confirmed platform post ID."""
    for changed in (
        [*records, records[0]],
        list(reversed(records)),
        [replace(records[0], platform_post_id=None), *records[1:]],
    ):
        with pytest.raises(RuntimeError, match="Unexpected records"):
            verify_sample(changed)


def test_requires_environment_configuration(monkeypatch):
    """Fail before connecting when the environment has no credential."""
    monkeypatch.setenv("D1_ACCOUNT_ID", "sample-account")
    monkeypatch.setenv("D1_DATABASE_ID", "sample-database")
    monkeypatch.delenv("D1_READ_TOKEN", raising=False)
    with pytest.raises(RuntimeError, match="Set D1_READ_TOKEN"):
        main()
