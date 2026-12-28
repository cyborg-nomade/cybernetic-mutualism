"""Open and clear the next bilingual essay in the local editorial checkout."""

import argparse
import json
import re
import shlex
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

INVENTORY = "research/data/cycle-5/wordpress-inventory-2026-12-07.json"
ORDER = "site/src/essay-order.json"
CLEARANCE = "Clear essay for publication: "
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def git(root: Path, *args: str) -> str:
    """Run Git in the editorial checkout."""
    return subprocess.check_output(
        ["git", "-C", str(root), *args], text=True, stderr=subprocess.PIPE
    ).strip()


def ordered_keys(root: Path) -> list[str]:
    """Read the editorial order from the series and the archive inventory."""
    order = json.loads(git(root, "show", f"HEAD:{ORDER}"))
    inventory = json.loads(git(root, "show", f"HEAD:{INVENTORY}"))
    archive = [
        Path(entry["source"]["path"]).stem
        for field in ("publicWordPressPosts", "scheduledWordPressPostsToReconcile")
        for entry in inventory[field]
        if entry["source"]["path"].startswith("posts/")
    ]
    keys = list(dict.fromkeys([*order["points"], *archive, *order["intake"]]))
    if not keys or any(not SLUG.fullmatch(key) for key in keys):
        raise ValueError("the checkout does not contain a valid essay order")
    return keys


def paths_for(key: str) -> tuple[str, str]:
    """Return the English and Brazilian Portuguese source paths."""
    return f"posts/{key}.md", f"site/content/essays/{key}.pt-BR.md"


def clearances(root: Path) -> dict[str, str]:
    """Find the most recent clearance commit for each essay on this branch."""
    log = git(
        root, "log", "--fixed-strings", f"--grep={CLEARANCE}", "--format=%H%x09%s"
    )
    result: dict[str, str] = {}
    for line in log.splitlines():
        revision, subject = line.split("\t", 1)
        if subject.startswith(CLEARANCE):
            result.setdefault(subject.removeprefix(CLEARANCE), revision)
    return result


def state(root: Path, key: str, approved: dict[str, str]) -> str:
    """Confirm that a clearance still matches both working files."""
    revision = approved.get(key)
    if revision is None:
        return "for review"
    for path in paths_for(key):
        if not (root / path).is_file() or git(root, "hash-object", path) != git(
            root, "rev-parse", f"{revision}:{path}"
        ):
            return "edited since clearance"
    return "cleared"


def open_pair(root: Path, key: str) -> None:
    """Open both Markdown files in VS Code."""
    files = [str(root / name) for name in paths_for(key)]
    if shutil.which("code"):
        subprocess.run(["code", *files], check=True)
    elif sys.platform == "darwin":
        subprocess.run(["open", "-a", "Visual Studio Code", *files], check=True)
    else:
        print(shlex.join(["code", *files]))


def clear_pair(root: Path, key: str) -> str:
    """Record both saved files in a local clearance commit."""
    paths = paths_for(key)
    title = []
    for name in paths:
        text = (root / name).read_text(encoding="utf-8")
        opening, metadata, body = text.split("+++", 2)
        if opening.strip() or not body.strip():
            raise ValueError(f"{name} must have TOML front matter and a body")
        title.append(tomllib.loads(metadata)["title"])
    git(
        root,
        "commit",
        "--only",
        "--allow-empty",
        "-m",
        f"{CLEARANCE}{key}",
        "-m",
        f"English: {title[0]}\nPortuguês (Brasil): {title[1]}",
        "--",
        *paths,
    )
    return git(root, "rev-parse", "HEAD")


def review(root: Path, action: str, selected_key: str | None) -> None:
    """Display the release order or act on its first uncleared essay."""
    keys = ordered_keys(root)
    approved = clearances(root)
    queue = [(key, state(root, key, approved)) for key in keys]
    if action == "list":
        for index, (key, status) in enumerate(queue, start=1):
            print(f"{index:02}. {key} [{status}]")
        return
    upcoming = next((key for key, status in queue if status != "cleared"), None)
    if upcoming is None:
        print("All essays are cleared.")
        return
    if action == "clear":
        if selected_key != upcoming:
            raise ValueError(f"the next essay to clear is {upcoming}")
        print(f"Cleared {upcoming} at {clear_pair(root, upcoming)}")
        return
    print(f"{keys.index(upcoming) + 1:02}. {upcoming}")
    for path in paths_for(upcoming):
        print(root / path)
    if action == "open":
        open_pair(root, upcoming)


def main() -> int:
    """Run the local editorial workflow without contacting any service."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checkout", type=Path, default=Path.cwd())
    subcommands = parser.add_subparsers(dest="action", required=True)
    for action in ("list", "next", "open"):
        subcommands.add_parser(action)
    subcommands.add_parser("clear").add_argument("key")
    args = parser.parse_args()
    try:
        root = Path(git(args.checkout, "rev-parse", "--show-toplevel"))
        review(root, args.action, getattr(args, "key", None))
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        detail = getattr(error, "stderr", None) or str(error)
        print(detail, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
