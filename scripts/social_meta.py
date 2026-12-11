"""Verify Facebook and Threads identities and transport approved announcements."""

import json
import re
from collections.abc import Mapping
from typing import Any, Literal
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import HTTPRedirectHandler, Request, build_opener

from scripts.social_rehearsal import Delivery, production_url

type MetaDestination = Literal["facebook", "threads"]

API_ROOTS: Mapping[MetaDestination, str] = {
    "facebook": "https://graph.facebook.com/v27.0",
    "threads": "https://graph.threads.net",
}
IDENTITY_FIELDS: Mapping[MetaDestination, str] = {
    "facebook": "id,name",
    "threads": "id,username",
}


class _NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args: Any, **kwargs: Any) -> None:
        """Keep the bearer credential on the intended API host."""
        return None


def _post_id(response: Mapping[str, Any]) -> str:
    value = response.get("id")
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]+(?:_[0-9]+)?", value):
        raise RuntimeError("Meta did not confirm a post or container ID")
    return value


class MetaPublisher:
    """Use a credential bound to the intended Facebook Page or Threads profile."""

    def __init__(
        self, destination: MetaDestination, account_id: str, token: str
    ) -> None:
        """Configure a single platform and require its expected account ID."""
        if not re.fullmatch(r"[0-9]+", account_id) or not token.strip():
            raise ValueError(
                "An expected Meta account ID and access token are required"
            )
        self.destination = destination
        self.account_id = account_id
        self._authorization = f"Bearer {token.strip()}"
        self._opener = build_opener(_NoRedirect())

    def _request(
        self, path: str, data: Mapping[str, str] | None = None
    ) -> dict[str, Any]:
        body = urlencode(data).encode() if data is not None else None
        request = Request(
            API_ROOTS[self.destination] + path,
            data=body,
            headers={
                "Authorization": self._authorization,
                "Content-Type": "application/x-www-form-urlencoded",
                "Accept": "application/json",
            },
        )
        try:
            with self._opener.open(request, timeout=15) as response:
                result = json.load(response)
        except HTTPError as error:
            raise RuntimeError(
                f"{self.destination} returned HTTP {error.code}"
            ) from None
        except (URLError, TimeoutError, ValueError):
            raise RuntimeError(
                f"{self.destination} response could not be verified"
            ) from None
        if not isinstance(result, dict) or "error" in result:
            raise RuntimeError(f"{self.destination} returned an unconfirmed response")
        return result

    def verify_identity(self) -> None:
        """Read the token identity and require the exact configured account."""
        fields = urlencode({"fields": IDENTITY_FIELDS[self.destination]})
        identity = self._request(f"/me?{fields}")
        if identity.get("id") != self.account_id:
            raise RuntimeError(f"{self.destination} token is for a different account")

    def publish(self, delivery: Delivery, caption: str) -> str:
        """Send the approved Portuguese caption and return the platform post ID."""
        if delivery.key[1] != self.destination or delivery.locale != "pt-br":
            raise ValueError("The delivery is for a different platform or edition")
        url = production_url(delivery.locale, delivery.url)
        text = caption.strip()
        if not text:
            raise ValueError("A reviewed caption is required for a Meta post")
        self.verify_identity()
        if self.destination == "facebook":
            return _post_id(
                self._request(
                    f"/{self.account_id}/feed",
                    {"message": text, "link": url, "published": "true"},
                )
            )

        container = _post_id(
            self._request(
                f"/{self.account_id}/threads",
                {"media_type": "TEXT", "text": f"{text}\n\n{url}"},
            )
        )
        return _post_id(
            self._request(
                f"/{self.account_id}/threads_publish", {"creation_id": container}
            )
        )
