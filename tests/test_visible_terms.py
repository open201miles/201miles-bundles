"""Guard: visible prose uses open201miles/mile201 names, not the retired brand names."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = ("README.md", "README_de.md", "llms.txt")
RETIRED = re.compile(r"ocean|\bbach\b|ellmos", re.IGNORECASE)

# Each exception is an identifier or an explicit bridge to the old name, not prose.
ALLOWED = (
    r"ellmos-[a-z-]+-bundle",  # recipe IDs and catalogue paths stay until stage 3 of the migration plan
    r"ocean-local-bach-host",  # recipe ID of the host bundle (same reason)
    r"ellmos\.bundle\.v1",  # wire schema pinned by contracts and content hashes
    r"ellmos-core",  # name of a not yet migrated repository
    r"\((?:formerly|früher) BACH\)",  # bridge for readers who know the old name
    r"ocean\.py",  # file name of the installer CLI; it is renamed in the installer repository, not here
)


def _visible_text(name: str) -> str:
    text = (ROOT / name).read_text(encoding="utf-8")
    for pattern in ALLOWED:
        text = re.sub(pattern, "", text)
    return text


def test_visible_prose_has_no_retired_brand_names() -> None:
    for name in FILES:
        hits = [
            f"{name}:{n}: {line.strip()[:80]}"
            for n, line in enumerate(_visible_text(name).splitlines(), 1)
            if RETIRED.search(line)
        ]
        assert not hits, "retired brand name in visible prose:\n" + "\n".join(hits)
