"""The marker overlay is generated from marker/provider-pins.v1.json and must stay in step with it."""
from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools" / "bind_marker.py"


def run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-I", "-S", str(TOOL), *args], capture_output=True,
                          text=True, encoding="utf-8", check=False)


def test_overlay_matches_the_pins_offline() -> None:
    result = run("--check")
    assert result.returncode == 0, result.stdout + result.stderr


def test_changed_pin_is_reported_as_drift(tmp_path: Path) -> None:
    shutil.copytree(ROOT / "marker", tmp_path / "marker")
    recipe = tmp_path / "manifests" / "bundles" / "marker"
    recipe.mkdir(parents=True)
    shutil.copy(ROOT / "manifests" / "bundles" / "marker" / "bundle.v1.json", recipe)
    pins_path = tmp_path / "marker" / "provider-pins.v1.json"
    pins = json.loads(pins_path.read_text(encoding="utf-8"))
    pins["providers"][0]["commit"] = "0" * 40
    pins_path.write_text(json.dumps(pins, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    result = run("--check", "--root", str(tmp_path))
    assert result.returncode == 1
    assert "marker/component-bindings.json" in result.stdout


def test_recipe_names_the_version_of_the_pinned_gui_release() -> None:
    pins = json.loads((ROOT / "marker/provider-pins.v1.json").read_text(encoding="utf-8"))
    recipe = json.loads((ROOT / "manifests/bundles/marker/bundle.v1.json").read_text(encoding="utf-8"))
    versions = {row["ref"]["ref"]: row["ref"]["version"] for row in recipe["components"]}
    assert "v" + versions["module:ellmos-system-gui"] == pins["gui_release"]["tag"]


def test_marker_keeps_role_and_desktop_selections_independent() -> None:
    def document(name: str) -> dict:
        return json.loads((ROOT / name).read_bytes())

    bundle = document("manifests/bundles/marker/bundle.v1.json")
    rows = {item["ref"]["ref"]: item for item in bundle["components"]}
    assert bundle["default_profile"] == "server"
    roles = {"module:agents-heart", "module:clutch"}
    ping = {"skill:pingpong"}
    assert set(bundle["profiles"]) == {"server", "desktop", "roles", "full", "roles-pingpong"}
    assert set(bundle["profiles"]["server"]["exclude"]) == {"module:ellmos-tray"} | roles | ping
    assert set(bundle["profiles"]["desktop"]["exclude"]) == roles | ping
    assert set(bundle["profiles"]["roles"]["exclude"]) == {"module:ellmos-tray"} | ping
    assert bundle["profiles"]["roles-pingpong"]["exclude"] == ["module:ellmos-tray"]
    assert set(bundle["profiles"]["full"]["exclude"]) == ping
    assert bundle["authority"]["runtime_authority"] is False
    assert all(rows[name]["requirement"] == "optional" for name in roles)
    assert rows["module:ellmos-tray"]["requirement"] == "optional"
    pins = document("marker/provider-pins.v1.json")
    assert set(rows) == {"module:" + row["id"] for row in pins["providers"]} | ping
    assert len(rows) == len(bundle["components"]) == len(pins["providers"]) + 1
    for row in pins["providers"]:
        assert rows["module:" + row["id"]]["ref"]["version"] == (row["manifest"].get("version") or row["commit"])
    bindings = document("marker/component-bindings.json")["bindings"]
    for name, capability in (("agents-heart", "control.agents.assignment-auth"), ("clutch", "routing.model")):
        selected = bindings["module:" + name]
        assert selected["required_provides"] == [capability]
        assert selected["repository"] == "https://github.com/open201miles/" + name
        assert selected["catalog_id"] == selected["placement_id"] == name
    tray = bindings["module:ellmos-tray"]
    assert tray["required_provides"] == ["system-tray"]
    assert tray["repository"] == "https://github.com/open201miles/201miles-tray"
    assert tray["provider_manifest"] == "ellmos-module.v2.json"
    assert tray["catalog_id"] == tray["placement_id"] == "ellmos-tray"
    evidence = document("marker/source-provenance.json")
    for mode in ("server", "desktop", "roles", "full", "roles-pingpong"):
        file = "system.v1.json" if mode == "server" else f"system.{mode}.v1.json"
        system = document("marker/" + file)
        assert system["id"] == "marker" and system["authority"]["runtime_authority"] is False
        assert system["bundle_refs"] == [{"ref": "marker", "content_hash": bundle["content_hash"], "profile": mode}]
        assert evidence["inputs_sha256"][file] == hashlib.sha256((ROOT / "marker" / file).read_bytes()).hexdigest()


def test_desktop_locks_preserve_the_server_and_select_the_platform() -> None:
    def versions(name: str) -> dict[str, str]:
        lines = (ROOT / "marker" / name).read_text(encoding="utf-8").splitlines()
        assert "# ocean-python: 3.12" in lines
        return dict(line.split(" ", 1)[0].split("==") for line in lines if line and line[0].isalnum())

    server = versions("python-lock.txt")
    assert not server.keys() & {"keyring", "pillow", "pystray"}
    evidence = json.loads((ROOT / "marker/source-provenance.json").read_bytes())
    for target, backend in (
        ("macos-arm64", "pyobjc-framework-quartz"), ("windows-x64", "pywin32-ctypes"), ("linux-x64", "python-xlib"),
    ):
        name = f"python-desktop-{target}.txt"
        packages = versions(name)
        assert server.items() <= packages.items()
        assert {"keyring", "pillow", "pystray", backend} <= packages.keys()
        assert evidence["inputs_sha256"][name] == hashlib.sha256((ROOT / "marker" / name).read_bytes()).hexdigest()


def test_role_locks_add_providers_without_changing_server_or_desktop_versions() -> None:
    hashes = json.loads((ROOT / "marker/source-provenance.json").read_bytes())["inputs_sha256"]

    def versions(name: str) -> dict[str, str]:
        raw = (ROOT / "marker" / name).read_bytes()
        assert hashes[name] == hashlib.sha256(raw).hexdigest()
        assert raw.startswith(b"# ocean-python: 3.12\n")
        rows = [line.split(" ", 1)[0].split("==") for line in raw.decode().splitlines() if line and line[0].isalnum()]
        assert rows and len(dict(rows)) == len(rows)
        return dict(rows)

    roles = versions("python-roles.txt")
    assert versions("python-lock.txt").items() <= roles.items()
    assert {"anthropic", "google-genai", "requests"} <= roles.keys()
    assert not roles.keys() & {"keyring", "pillow", "pystray"}
    for platform in ("macos-arm64", "windows-x64", "linux-x64"):
        desktop = versions(f"python-desktop-{platform}.txt")
        full = versions(f"python-full-{platform}.txt")
        assert full.items() == desktop.items() | roles.items()


def test_desktop_lock_drift_is_detected_offline(tmp_path: Path) -> None:
    shutil.copytree(ROOT / "marker", tmp_path / "marker")
    recipe = Path("manifests/bundles/marker/bundle.v1.json")
    (tmp_path / recipe.parent).mkdir(parents=True)
    shutil.copy(ROOT / recipe, tmp_path / recipe)
    lock = tmp_path / "marker/python-desktop-linux-x64.txt"
    lock.write_bytes(lock.read_bytes() + b"# unexpected change\n")
    result = run("--check", "--root", str(tmp_path))
    assert result.returncode == 1
    assert "marker/source-provenance.json" in result.stdout

def test_pingpong_is_a_bound_template_without_capability_or_default_install() -> None:
    marker = ROOT / "marker"
    pins = json.loads((marker / "provider-pins.v1.json").read_bytes())
    recipe = json.loads((ROOT / "manifests/bundles/marker/bundle.v1.json").read_bytes())
    skills = [c for c in recipe["components"] if c["type"] == "skill"]
    assert pins["skills_registry"]["marker_skill_references"] == len(skills) == 1
    skill = skills[0]
    assert skill["requirement"] == "optional" and skill["provides"] == skill["consumes"] == []
    assert skill["ref"] == {"ref": "skill:pingpong", "version": "1.1.0"}
    proof = (marker / "skills-crosswalk.json").read_bytes()
    crosswalk = json.loads(proof)
    assert crosswalk == {"skills": [{
        "ref": "skill:pingpong", "registry_id": "protocol:infrastructure:pingpong",
        "path": "skills/infrastructure/pingpong/SKILL.md", "version": skill["ref"]["version"],
    }]}
    sources = json.loads((marker / "registry-bindings.json").read_bytes())["sources"]
    assert sources["crosswalk:skills"]["sha256"] == hashlib.sha256(proof).hexdigest()
    assert sources["registry:skills-components"]["sha256"] == pins["skills_registry"]["sha256"]
    assert skill["ref"]["ref"] not in json.loads((marker / "component-bindings.json").read_bytes())["bindings"]


def test_reseal_rejects_an_implicit_or_privileged_skill(tmp_path: Path) -> None:
    shutil.copytree(ROOT / "marker", tmp_path / "marker")
    shutil.copytree(ROOT / "manifests", tmp_path / "manifests")
    recipe = tmp_path / "manifests/bundles/marker/bundle.v1.json"
    initial = recipe.read_bytes()
    for change in ("include", "default", "capability", "remove"):
        bundle = json.loads(initial)
        skill, = (c for c in bundle["components"] if c["type"] == "skill")
        if change == "include":
            bundle["profiles"]["full"]["exclude"].remove("skill:pingpong")
        elif change == "default":
            bundle["default_profile"] = "roles-pingpong"
        elif change == "capability":
            skill["provides"].append("write")
        else:
            bundle["components"].remove(skill)
        data = json.dumps(bundle).encode()
        recipe.write_bytes(data)
        result = run("--sync-recipe", "--root", str(tmp_path))
        assert result.returncode != 0 and "skill" in result.stderr.lower(), change
        assert recipe.read_bytes() == data


def test_skill_registry_refresh_requires_one_exact_active_entry() -> None:
    import runpy
    verify = runpy.run_path(str(TOOL))["pingpong_entry"]
    pins = json.loads((ROOT / "marker/provider-pins.v1.json").read_bytes())
    row, = pins["marker_skills"]
    assert verify({"components": [row]}) == row
    for entries in ([], [row, row], [dict(row, id="other")], [dict(row, status="archived")],
                    [dict(row, path="bad")], [row, dict(row, name="other")], [dict(row, name="other")]):
        try:
            verify({"components": entries})
        except SystemExit as exc:
            assert "skill" in str(exc)
        else:
            raise AssertionError("ambiguous or wrong skill accepted")
