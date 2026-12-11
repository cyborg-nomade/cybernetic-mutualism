"""Check which Meta account a publishing credential represents without posting."""

import argparse
import os
from collections.abc import Mapping

from scripts.social_meta import MetaDestination, MetaPublisher

SETTINGS: Mapping[MetaDestination, tuple[str, str]] = {
    "facebook": ("FACEBOOK_PAGE_ID", "FACEBOOK_PAGE_TOKEN"),
    "threads": ("THREADS_USER_ID", "THREADS_ACCESS_TOKEN"),
}


def _setting(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise RuntimeError(f"Set {name} in the social-rehearsal environment")
    return value


def main() -> None:
    """Verify the selected account's identity using its dedicated credential."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", choices=SETTINGS)
    args = parser.parse_args()
    destination: MetaDestination = args.destination
    account, token = SETTINGS[destination]
    MetaPublisher(destination, _setting(account), _setting(token)).verify_identity()
    print(f"Verified the configured {destination} identity without a post.")


if __name__ == "__main__":
    main()
