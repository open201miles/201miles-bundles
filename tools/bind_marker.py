"""Rebuild the marker overlay (marker/*.json) from the versioned source pins.

The marker recipe names its components by module version only. The exact public
commit of each component, the SHA-256 of its provider manifest and the derived
catalog, bindings and provenance live in ``marker/``. They are generated from one
set of source pins, a versioned recipe, and the published Python locks.

    python tools/bind_marker.py            # write the overlay from the pins (offline)
    python tools/bind_marker.py --check    # exit 1 when the overlay differs (offline)
    python tools/bind_marker.py --fetch    # refresh manifests + hashes in the pins from GitHub
    python tools/bind_marker.py --fetch --check   # compare the pins with GitHub, write nothing

To move a pin: change ``commit`` of a provider (and ``scope`` if needed) in the pins
file, run ``--fetch`` (network), then run with ``--sync-recipe`` to update the versions and overlay. Standard library only.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import urllib.request
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
PINS = "marker/provider-pins.v1.json"
RECIPE = "manifests/bundles/marker/bundle.v1.json"
RAW = "https://raw.githubusercontent.com/"
GUI_ID = "ellmos-system-gui"  # bound through its release archive, not a provider commit
VISIBLE = {"public", "public-candidate"}


def canonical_hash(value: dict[str, Any]) -> str:
    """Same algorithm as the export tool: sorted keys, compact separators, no own content_hash."""
    unsigned = {k: v for k, v in value.items() if k != "content_hash"}
    payload = json.dumps(unsigned, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def dump(value: dict[str, Any], *, seal: bool = False) -> bytes:
    if seal:
        value["content_hash"] = canonical_hash(value)
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


CATALOG = "manifests/bundles.catalog.v1.json"
LOCKS = (
    "python-lock.txt", "python-desktop-windows-x64.txt",
    "python-desktop-macos-arm64.txt", "python-desktop-linux-x64.txt",
    "python-roles.txt", "python-full-windows-x64.txt",
    "python-full-macos-arm64.txt", "python-full-linux-x64.txt",
)
SYSTEMS = {
    "server": "system.v1.json", "desktop": "system.desktop.v1.json",
    "roles": "system.roles.v1.json", "full": "system.full.v1.json",
    "roles-pingpong": "system.roles-pingpong.v1.json",
}


PINGPONG = "skill:pingpong"
PINGPONG_PROFILE = "roles-pingpong"
PINGPONG_ID = "protocol:infrastructure:pingpong"
PINGPONG_PATH = "skills/infrastructure/pingpong/SKILL.md"


def pingpong_entry(registry: dict[str, Any]) -> dict[str, str]:
    """Bind the same unique name, path and component identity as the installer."""
    entries = registry.get("components")
    if not isinstance(entries, list) or not all(isinstance(item, dict) for item in entries):
        raise SystemExit("error: invalid skill registry")
    candidates = [s for s in entries if s.get("name") == "pingpong" or
                  s.get("id") == PINGPONG_ID or s.get("path") == PINGPONG_PATH]
    expected = {"name": "pingpong", "id": PINGPONG_ID, "category": "infrastructure",
                "type": "protocol", "path": PINGPONG_PATH, "status": "active"}
    if len(candidates) != 1 or any(candidates[0].get(k) != v for k, v in expected.items()):
        raise SystemExit("error: expected one active public pingpong skill")
    version = candidates[0].get("version")
    if not isinstance(version, str) or not version.strip():
        raise SystemExit("error: missing pingpong skill version")
    return {**expected, "version": version}


def marker_skill(pins: dict[str, Any], recipe: dict[str, Any]) -> dict[str, str]:
    """Only the dedicated opt-in profile may select this template."""
    entries = pins["marker_skills"]
    if len(entries) != 1 or pins["skills_registry"]["marker_skill_references"] != 1:
        raise SystemExit("error: marker needs exactly one skill pin")
    entry = pingpong_entry({"components": entries})
    skills = [item for item in recipe["components"] if item.get("type") == "skill"]
    if (len(skills) != 1 or skills[0].get("ref", {}).get("ref") != PINGPONG
            or skills[0].get("requirement") != "optional" or skills[0].get("provides") != []
            or skills[0].get("consumes") != []):
        raise SystemExit("error: expected an optional pingpong skill without capabilities")
    if recipe.get("default_profile") != "server" or recipe["profiles"].keys() != SYSTEMS.keys():
        raise SystemExit("error: unexpected skill profiles or default")
    for profile, row in recipe["profiles"].items():
        if (row.get("include") != [] or row.get("overrides") != {}
                or row["exclude"].count(PINGPONG) != int(profile != PINGPONG_PROFILE)):
            raise SystemExit("error: only roles-pingpong may include the pingpong skill")
    return {"ref": PINGPONG, "registry_id": entry["id"], "path": entry["path"], "version": entry["version"]}


def recipe_files(root: Path) -> dict[str, bytes]:
    """Reseal the public marker manifest and only its own entry in the catalog."""
    pins = read_json(root / PINS)
    versions = {"module:" + row["id"]: row["manifest"].get("version") or row["commit"]
                for row in pins["providers"]}
    if len(versions) != len(pins["providers"]) or "v" + versions["module:" + GUI_ID] != pins["gui_release"]["tag"]:
        raise SystemExit("error: check duplicate providers and the pinned GUI version")
    recipe = read_json(root / RECIPE)
    versions[PINGPONG] = marker_skill(pins, recipe)["version"]
    components = recipe["components"]
    if {item["ref"]["ref"] for item in components} != versions.keys() or len(components) != len(versions):
        raise SystemExit("error: marker components do not match the provider pins")
    for item in components:
        item["ref"]["version"] = versions[item["ref"]["ref"]]
    result = {RECIPE: dump(recipe, seal=True)}
    catalog = read_json(root / CATALOG)
    entries = [item for item in catalog["bundles"] if item.get("id") == "marker"]
    if len(entries) != 1 or entries[0]["path"] != RECIPE:
        raise SystemExit("error: expected one canonical marker catalog entry")
    entries[0]["content_hash"] = recipe["content_hash"]
    result[CATALOG] = dump(catalog, seal=True)
    return result


def build(root: Path) -> dict[str, bytes]:
    """Build the overlay from the published pins, recipe and platform locks."""
    pins = read_json(root / PINS)
    recipe = read_json(root / RECIPE)
    rows = pins["providers"]
    hosts = [row["id"] for row in rows if "runtime.host" in row["manifest"]["provides"]]
    if hosts != ["mile201"]:
        raise SystemExit(f"error: exactly one runtime.host (mile201) expected, found {hosts}")

    skill = marker_skill(pins, recipe)
    files: dict[str, bytes] = {"skills-crosswalk.json": dump({"skills": [skill]})}
    registry = pins["skills_registry"]
    files["registry-bindings.json"] = dump({
        "schema": "ellmos.component-registry-bindings.v1",
        "sources": {
            "registry:skills-components": {"uri": registry["uri"], "sha256": registry["sha256"]},
            "crosswalk:skills": {"uri": "repo://marker/skills-crosswalk.json",
                                 "sha256": sha256(files["skills-crosswalk.json"])},
        },
    }, seal=True)

    modules: list[dict[str, Any]] = []
    bindings: dict[str, Any] = {}
    evidence: list[dict[str, Any]] = []
    for row in rows:
        module, raw = row["id"], row["manifest"]
        if raw["id"] != module or raw["visibility"] not in VISIBLE:
            raise SystemExit(f"error: {module}: manifest id or visibility does not fit the pin")
        modules.append({**raw,
                        "source_of_truth": {"type": "git-repository", "path": ".", "repository": row["repository"]},
                        "commit_sha": row["commit"]})
        evidence.append({"id": module, "repository": row["repository"], "commit": row["commit"],
                         "source_availability": row["scope"], "provider_manifest_sha256": row["manifest_sha256"],
                         "provider_declared_source": raw["source_of_truth"]})
        if module == GUI_ID:
            continue
        capability = row["required_capability"] or raw["provides"][0]
        if capability not in raw["provides"]:
            raise SystemExit(f"error: {module}: required capability {capability} is not provided")
        bindings[f"module:{module}"] = {
            "component_type": "module", "catalog_id": module, "repository": row["repository"],
            "commit": row["commit"], "placement_id": module, "required_provides": [capability],
            "provider_manifest": row["manifest_path"]}

    files["modules.catalog.json"] = dump({"modules": modules})
    files["component-bindings.json"] = dump({
        "schema": "ellmos.open-ocean-component-bindings.v1", "id": "marker-local-provider-bindings",
        "version": "1.0.0", "authority": {"kind": "integration-overlay", "runtime_authority": False},
        "bindings": bindings}, seal=True)
    for profile, name in SYSTEMS.items():
        files[name] = dump({
            "schema": "ellmos.system.v1", "id": "marker", "authority": {"runtime_authority": False},
            "bundle_refs": [{"ref": "marker", "content_hash": recipe["content_hash"], "profile": profile}]})
    files["source-provenance.json"] = dump({
        "status": pins["status"],
        "github_publication_pending": pins["github_publication_pending"],
        "skills_registry": registry,
        "gui_release": pins["gui_release"],
        "providers": evidence,
        "inputs_sha256": {
            **{name: sha256(files[name]) for name in (
                *SYSTEMS.values(), "modules.catalog.json", "component-bindings.json",
            )},
            **{name: sha256((root / "marker" / name).read_bytes()) for name in LOCKS},
        },
    })
    return files


def get(url: str) -> bytes:
    try:
        with urllib.request.urlopen(url, timeout=60) as response:
            return response.read()
    except OSError as exc:  # HTTPError and URLError are both OSError
        raise SystemExit(f"error: cannot read {url}: {exc}") from exc


def refreshed(root: Path) -> dict[str, Any]:
    """The pins with manifest bodies and hashes re-read from GitHub at the pinned commits."""
    pins = read_json(root / PINS)
    for row in pins["providers"]:
        path = row["repository"].removeprefix("https://github.com/")
        data = get(f"{RAW}{path}/{row['commit']}/{row['manifest_path']}")
        row["manifest_sha256"], row["manifest"] = sha256(data), json.loads(data)
    registry = pins["skills_registry"]
    owner_repo, _, rest = registry["uri"].removeprefix("repo://").partition("@")
    commit, _, file_path = rest.partition("/")
    data = get(f"{RAW}{owner_repo}/{commit}/{file_path}")
    pins["marker_skills"] = [pingpong_entry(json.loads(data))]
    registry["sha256"] = sha256(data)
    registry["git_blob"] = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
    return pins


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="report drift instead of writing; exit 1 on drift")
    parser.add_argument("--fetch", action="store_true", help="refresh manifests and hashes in the pins from GitHub")
    parser.add_argument("--sync-recipe", action="store_true", help="sync versions and seal the marker catalog entry")
    parser.add_argument("--root", type=Path, default=ROOT, help="repository root (default: this checkout)")
    args = parser.parse_args(argv)
    root = args.root

    if args.fetch and args.sync_recipe:
        parser.error("use --fetch first, then --sync-recipe")
    if args.fetch:
        new = dump(refreshed(root))
        old = (root / PINS).read_bytes()
        if args.check:
            print("pins match GitHub" if new == old else f"drift: {PINS} differs from GitHub")
            return 0 if new == old else 1
        (root / PINS).write_bytes(new)
        print(f"{PINS} {'unchanged' if new == old else 'updated'}")
        return 0

    if args.sync_recipe:
        changed = {path: raw for path, raw in recipe_files(root).items() if (root / path).read_bytes() != raw}
        if args.check and changed:
            print("drift: " + ", ".join(changed))
            return 1
        for path, raw in changed.items():
            (root / path).write_bytes(raw)
    files = build(root)
    drift = [name for name, data in files.items()
             if not (root / "marker" / name).is_file() or (root / "marker" / name).read_bytes() != data]
    if args.check:
        print("marker overlay current" if not drift else "drift: " + ", ".join(f"marker/{n}" for n in drift))
        return 1 if drift else 0
    for name in drift:
        (root / "marker" / name).write_bytes(files[name])
    print(f"marker overlay written ({len(drift)} changed)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
