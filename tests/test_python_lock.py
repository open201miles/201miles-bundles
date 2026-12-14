"""marker/python-lock.txt is bound by SHA-256 in the READMEs and must stay in the installer's lock format."""
from __future__ import annotations

import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCK = ROOT / "marker" / "python-lock.txt"
ENTRY = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*==[A-Za-z0-9._+!-]+(?: --hash=sha256:[0-9a-f]{64})+")


def _entries() -> list[str]:
    """Join continuation lines; every other non-comment, non-blank line must be an entry."""
    out: list[str] = []
    pending = ""
    for line in LOCK.read_text(encoding="ascii").split("\n"):
        if not pending and (not line.strip() or line.lstrip().startswith("#")):
            continue
        pending += (line[:-1] if line.endswith("\\") else line).strip() + " "
        if not line.endswith("\\"):
            out.append(pending.strip())
            pending = ""
    assert not pending
    return out


def test_lock_is_plain_lf_ascii_in_the_installer_format() -> None:
    data = LOCK.read_bytes()
    assert b"\r" not in data and data.endswith(b"\n")
    assert data.startswith(b"# ocean-python: 3.12\n")
    entries = _entries()
    assert entries and all(ENTRY.fullmatch(e) for e in entries)
    names = [re.sub(r"[-_.]+", "-", e.split("==")[0]).lower() for e in entries]
    assert len(names) == len(set(names))


def test_lock_pins_the_build_backends_and_the_host_stack() -> None:
    names = {e.split("==")[0].lower() for e in _entries()}
    assert {"setuptools", "wheel", "fastapi", "uvicorn", "pydantic", "pydantic-core"} <= names


def test_readmes_name_the_current_lock_hash() -> None:
    digest = hashlib.sha256(LOCK.read_bytes()).hexdigest()
    for name in ("README.md", "README_de.md"):
        assert digest in (ROOT / name).read_text(encoding="utf-8"), f"{name}: stale lock SHA-256"
