"""Read-only regressions for catalog retention. All examples use synthetic data."""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from tools import export_from_source as exporter


def catalog(*names: str) -> str:
    return json.dumps({"schema": "ellmos.bundles.catalog.v1", "bundles": [{"id": name} for name in names]})


def checkout(root: Path, text: str) -> Path:
    path = root / exporter.CATALOG
    path.parent.mkdir(parents=True)
    path.write_text(text, encoding="utf-8")
    return path


def test_loss_is_detected_even_when_replacements_keep_the_same_count(tmp_path: Path) -> None:
    current = checkout(tmp_path, catalog("zulu", "bravo", "alpha"))
    before = current.read_bytes()
    proposed = {exporter.CATALOG: catalog("alpha", "charlie", "delta")}
    with pytest.raises(exporter.ExportError, match="remove registered bundles: bravo, zulu$"):
        exporter.check_catalog(tmp_path, proposed)
    assert current.read_bytes() == before


def test_new_catalog_and_additions_are_permitted_without_writes(tmp_path: Path) -> None:
    proposal = {exporter.CATALOG: catalog("two", "one")}
    assert exporter.check_catalog(tmp_path, proposal) == (0, 2)
    assert not (tmp_path / "manifests").exists()
    current = checkout(tmp_path, catalog("one"))
    assert exporter.check_catalog(tmp_path, proposal) == (1, 1)
    assert exporter.check_catalog(tmp_path, {exporter.CATALOG: catalog("one")}) == (1, 0)
    assert current.read_text(encoding="utf-8") == catalog("one")


@pytest.mark.parametrize("evidence", ["export-receipt.v1.json", "bundles"])
def test_missing_baseline_blocks_a_partial_checkout(tmp_path: Path, evidence: str) -> None:
    folder = tmp_path / "manifests"
    folder.mkdir()
    if evidence == "bundles":
        (folder / evidence).mkdir()
    else:
        (folder / evidence).write_text("{}", encoding="utf-8")
    with pytest.raises(exporter.ExportError, match="no readable bundle catalog"):
        exporter.check_catalog(tmp_path, {exporter.CATALOG: catalog("one")})


@pytest.mark.parametrize("raw", [
    "{}", "[]", catalog("one", "one"), catalog(" "), catalog("x/y"), catalog("one").replace('"one"', "true"),
    '{"schema":"ellmos.bundles.catalog.v1","bundles":null}',
    '{"schema":"ellmos.bundles.catalog.v1","bundles":[],"bundles":[]}',
])
def test_bad_ids_and_ambiguous_documents_cannot_hide_a_loss(tmp_path: Path, raw: str) -> None:
    file = checkout(tmp_path, raw)
    with pytest.raises(exporter.ExportError):
        exporter.check_catalog(tmp_path, {exporter.CATALOG: catalog("one")})
    file.write_text(catalog("one"), encoding="utf-8")
    with pytest.raises(exporter.ExportError):
        exporter.check_catalog(tmp_path, {exporter.CATALOG: raw})


def test_unreadable_catalog_is_not_a_new_projection(tmp_path: Path) -> None:
    path = checkout(tmp_path, "{")
    with pytest.raises(exporter.ExportError, match="cannot read"):
        exporter.check_catalog(tmp_path, {exporter.CATALOG: catalog("one")})
    assert path.read_text(encoding="utf-8") == "{"
    with pytest.raises(exporter.ExportError, match="projection has no bundle catalog"):
        exporter.check_catalog(tmp_path, {})


def test_cli_checks_actual_projected_ids_before_reporting_drift(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str],
) -> None:
    current = checkout(tmp_path, catalog("alpha", "marker"))
    source = tmp_path / "source"
    contract = source / exporter.CONTRACT_PATH
    contract.parent.mkdir(parents=True)
    contract.write_text("{}", encoding="utf-8")
    files = {"first.json": "{}", exporter.CATALOG: catalog("alpha")}
    monkeypatch.setattr(exporter, "ROOT", tmp_path)
    monkeypatch.setattr(exporter, "build", lambda source: files)
    monkeypatch.setattr(sys, "argv", ["export", "--source", str(source), "--check"])

    with pytest.raises(exporter.ExportError, match="remove registered bundles: marker$"):
        exporter.main()
    assert not capsys.readouterr().out
    files[exporter.CATALOG] = catalog("marker", "alpha")
    assert exporter.main() == 1
    assert "2 existing bundle IDs retained" in capsys.readouterr().out
    assert current.read_text(encoding="utf-8") == catalog("alpha", "marker")
    assert not (tmp_path / "first.json").exists()
    files.clear()
    files[exporter.CATALOG] = current.read_text(encoding="utf-8")
    assert exporter.main() == 0
    assert "export is current" in capsys.readouterr().out


@pytest.mark.parametrize("value", [
    "no-option", "absent", "no-contract", "{}", "{", "[]",
    '{"export_scope":{"bundles":[]}}',
    '{"export_scope":{"bundles":null},"strip_rules":[]}',
    '{"export_scope":{"bundles":"alpha"},"strip_rules":[]}',
    '{"export_scope":{"bundles":[]},"strip_rules":[{}]}',
    '{"export_scope":{"bundles":[null]},"strip_rules":[]}',
])
def test_bad_inputs_are_not_reported_as_ordinary_drift(tmp_path: Path, value: str) -> None:
    source = tmp_path / "source"
    args = [sys.executable, "-I", "-S", "-B", str(Path(exporter.__file__).resolve()), "--check"]
    if value != "no-option":
        args += ["--source", str(source)]
    if value not in {"no-option", "absent"}:
        source.mkdir()
        if value != "no-contract":
            contract = source / exporter.CONTRACT_PATH
            contract.parent.mkdir(parents=True)
            contract.write_text(value, encoding="utf-8")
    env = {k: v for k, v in os.environ.items() if k.upper() != exporter.SOURCE_ENV.upper()}
    proc = subprocess.run(args, cwd=tmp_path, env=env, check=False, capture_output=True, text=True, timeout=30)
    assert proc.returncode == 2, proc.stderr
    assert "error:" in proc.stderr and "Traceback" not in proc.stderr
    assert not proc.stdout


@pytest.mark.parametrize(("rule", "manifest", "message"), [
    ({"action": "replace-value", "match": "sample", "replacement": None}, {"id": "sample"}, "rule"),
    ({"action": "replace-value", "match": 7, "replacement": "public"}, {"id": "sample"}, "rule"),
    ({"action": "replace-terms", "terms": ["sample"], "replacement": None}, {"id": "sample"}, "rule"),
    ({"action": "replace-terms", "terms": "sample", "replacement": "public"}, {"id": "sample"}, "rule"),
    ({"action": "replace-field", "fields": {"provenance.repository": 8}}, {"id": "sample"}, "rule"),
    ({"action": "strip-field", "fields": "title"}, {"id": "sample"}, "rule"),
    ({"action": "rewrite-path", "match": [None]}, {"id": "sample"}, "rule"),
    ({"action": "exclude-file", "targets": "sample"}, {"id": "sample"}, "rule"),
    (None, None, "manifest"),
    (None, [], "manifest"),
    (None, {"functional_contracts": None}, "functional_contracts"),
    (None, {"functional_contracts": [None]}, "functional_contracts"),
    (None, {"functional_contracts": [{"path": 3}]}, "functional_contracts"),
])
def test_bad_nested_inputs_stop_before_projection(tmp_path: Path, rule, manifest, message: str) -> None:
    contract = tmp_path / exporter.CONTRACT_PATH
    contract.parent.mkdir(parents=True)
    contract.write_text(json.dumps({
        "export_scope": {"bundles": ["sample"]},
        "strip_rules": [{"id": "R1", **rule}] if rule else [],
    }), encoding="utf-8")
    bundle = tmp_path / "manifests/bundles/sample/bundle.v1.json"
    bundle.parent.mkdir(parents=True)
    bundle.write_text(json.dumps(manifest), encoding="utf-8")
    proc = subprocess.run(
        [sys.executable, "-I", "-S", "-B", str(Path(exporter.__file__).resolve()),
         "--check", "--source", str(tmp_path)],
        cwd=tmp_path, check=False, capture_output=True, text=True, timeout=30,
    )
    assert proc.returncode == 2, proc.stderr
    assert "error:" in proc.stderr and message in proc.stderr and "Traceback" not in proc.stderr
    assert not proc.stdout
    with pytest.raises(exporter.ExportError, match=message):
        exporter.build(tmp_path)
