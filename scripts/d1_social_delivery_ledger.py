"""Store social delivery state in Cloudflare D1 through its authenticated API."""

import json
import os
import re
from collections.abc import Iterable
from datetime import datetime
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener
from uuid import UUID

from scripts.social_delivery_ledger import (
    APPEND_QUEUE,
    CLAIM_DUE,
    READ_QUEUE,
    RECORD_SENT,
    REQUEUE,
    SCHEMA,
    DeliveryClaim,
    DeliveryRecord,
    claim_parameters,
    prepare_queue,
    queue_payload,
    read_claims,
    read_record,
    sent_parameters,
    verify_queue,
)
from scripts.social_rehearsal import Delivery, DeliveryKey


class _NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args: Any, **kwargs: Any) -> None:
        """Keep the bearer token scoped to the expected Cloudflare API origin."""
        return None


def _result(document: Any) -> list[dict[str, Any]]:
    if not isinstance(document, dict) or document.get("success") is not True:
        raise RuntimeError("D1 did not confirm the query")
    results = document.get("result")
    if not isinstance(results, list) or len(results) != 1:
        raise RuntimeError("D1 returned an unexpected number of query results")
    query = results[0]
    if not isinstance(query, dict) or query.get("success") is not True:
        raise RuntimeError("D1 did not confirm the query result")
    rows = query.get("results")
    if not isinstance(rows, list) or any(not isinstance(row, dict) for row in rows):
        raise RuntimeError("D1 returned invalid result rows")
    return rows


class D1DeliveryLedger:
    """Share the queue across jobs with a D1 database on the primary instance."""

    def __init__(self, account_id: str, database_id: str, api_token: str) -> None:
        """Configure an account-scoped connection without querying the database."""
        if not re.fullmatch(r"[a-f0-9]{32}", account_id) or not api_token.strip():
            raise ValueError("D1 requires a Cloudflare account ID and API token")
        self._url = (
            f"https://api.cloudflare.com/client/v4/accounts/{account_id}"
            f"/d1/database/{UUID(database_id)}/query"
        )
        self._authorization = f"Bearer {api_token.strip()}"
        self._opener = build_opener(_NoRedirect())

    @classmethod
    def from_environment(cls) -> "D1DeliveryLedger":
        """Open the queue selected by the operator's environment settings."""
        return cls(
            os.environ["D1_ACCOUNT_ID"],
            os.environ["D1_DATABASE_ID"],
            os.environ["D1_API_TOKEN"],
        )

    def _query(self, sql: str, params: tuple[str, ...] = ()) -> list[dict[str, Any]]:
        request = Request(
            self._url,
            data=json.dumps({"sql": sql, "params": params}).encode("utf-8"),
            headers={
                "Authorization": self._authorization,
                "Content-Type": "application/json",
            },
            method="POST",
        )
        try:
            with self._opener.open(request, timeout=15) as response:
                return _result(json.load(response))
        except HTTPError as error:
            raise RuntimeError(f"D1 query returned HTTP {error.code}") from None
        except (URLError, TimeoutError, ValueError):
            raise RuntimeError("D1 query could not be verified") from None

    def initialize(self) -> None:
        """Create the queue table on a database designated for this project."""
        self._query(SCHEMA)

    def enqueue(self, queue: Iterable[Delivery]) -> None:
        """Atomically append the complete batch and read back its immutable fields."""
        expected = prepare_queue(queue)
        self._query(APPEND_QUEUE, (queue_payload(expected.values()),))
        verify_queue(expected, self.records())

    def records(self) -> list[DeliveryRecord]:
        """Read the queue and outcomes in their recorded order."""
        return [read_record(row) for row in self._query(READ_QUEUE)]

    def claim_due(
        self, now: datetime, *, key: DeliveryKey | None = None
    ) -> list[DeliveryClaim]:
        """Commit a reservation for a selected due entry or each due channel head."""
        return read_claims(self._query(CLAIM_DUE, claim_parameters(now, key)))

    def record_sent(self, claim: DeliveryClaim, platform_post_id: str) -> None:
        """Persist a confirmed platform post ID against its current attempt."""
        if not self._query(RECORD_SENT, sent_parameters(claim, platform_post_id)):
            raise ValueError("The attempt is stale or already has a different outcome")

    def reconcile_not_sent(self, claim: DeliveryClaim) -> None:
        """Requeue an attempt confirmed to have finished without a post."""
        if not self._query(REQUEUE, (*claim.delivery.key, claim.attempt_id)):
            raise ValueError("Only the current uncertain attempt can be requeued")
