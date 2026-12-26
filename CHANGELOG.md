# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- `marker/python-lock.txt` (input `marker/python-lock.in`): a hash-locked Python requirements file for the installer's `env` step, so a fresh machine builds the marker environment from public sources only. 24 packages (runtime dependencies of `mile201` and the 13 marker modules, plus the `setuptools` and `wheel` build backends), all published file hashes per version, one file for Windows, macOS and Linux, Python 3.12. The READMEs document the `env` call and the SHA-256; `tests/test_python_lock.py` guards format and hash.
- Composition bundle `marker` (platform, pillar control, draft): the `mile201` runtime host, the shared operator GUI and the Ring-1 core modules, bound to exact public source commits in `marker/` (module catalog, component bindings, source provenance). Its provenance status is `public-source-pins-native-run-verified`: the sources are public and pinned, and a fresh installation with exactly these pins was started and checked on macOS.
- `.gitattributes` (`* -text`): no line-ending conversion, so byte-exact pins on text files (for example `marker/skills-crosswalk.json`) also match in a Windows checkout with `core.autocrlf=true`.
- `tools/bind_marker.py` with the pin file `marker/provider-pins.v1.json`: the marker overlay is generated from one versioned input (`--check` compares offline, `--fetch` refreshes manifests and hashes from GitHub). Standard library only.
- Host bundle `ocean-local-bach-host` (platform, pillar control): the BACH runtime plus the shared operator GUI. It is the local host of an OCEAN system in its BACH edition and is generic, with no machine, path or account. The bundle comes with a banner, a German page and a preview. The fixed inventory moves to 19 JSON documents, 18 hashes, 14 catalog entries and 17 receipt targets.
- Offline standard-library public projection gate for JSON, canonical hashes, catalog and contract pins, receipt targets, banners and embedded previews, with drift fixtures and bilingual usage documentation.

### Changed
- Align both setup guides and the machine-readable overview with the published marker inputs, installer commands and GUI archive. Clarify the source-only approval reference in the knowledge bundle page and preview.
- The `ellmos-system-gui` pin of the `marker` bundle moves from v0.2.46 to v0.2.47 (`796a1a06`, ZIP SHA-256 `ac416434...`, dist-manifest SHA-256 `a347694d...`): a combined history page for earlier chats, agent runs and task changes, ten-language texts for calendar and history, and aligned menu labels. The `mile201` pin moves from `2f24907` to `3b27bd94`: reports the real configured chat model on the tray routes (`#38`), serves the combined history (`#39`), adds read-only `/maintenance` status routes (`#40`), and hardens `.gitignore` (`#41`).
- The `ellmos-system-gui` pin of the `marker` bundle moves from v0.2.45 to v0.2.46: page texts in ten languages, a first start in the browser language, simple lists for rules and locks, a calendar and routines page, a clear notice on pages without a data source, and agents shown by name. The `mile201` pin moves from `b77172f` to `2f24907`: a module counts as available only after a real import, the device page speaks ten languages, and calendar and personal routines are connected. `assistant-core` goes to `3c44d2f`, which brings both. The `lock-master` pin moves from `167d052` to `bde34de`: its hook raises fewer false alarms about a push.
- The `mile201` pin of the `marker` bundle moves from `3615ef7` to `b77172f`: an agent tries a task again when the model or the host was not ready, due appointments survive a change to their schedule, and the host shows the rules, decisions and locks of the computer. The `lock-master` pin moves from `4ddcfd5` to `167d052`, whose installed package contains the lock check the host needs, and the `USMC` pin from `1eafc88` to `78dcdd9` for notes that agents may share. The database moves to schema 9; an older host refuses it, so keep the backup from before the update.
- The `mile201` pin of the `marker` bundle moves from `e350df1` to `3615ef7`: a worker that lets agents switched on for it work through the open tasks assigned to them, and the endpoints to list, install and remove modules. The database moves to schema 8; an older host refuses it, so keep the backup from before the update.
- The `marker` bundle moves to version 0.2.45 of the shared GUI and to `mile201` `e350df1`. Both are needed for schedules that start agents. The host also refuses a database that a newer version has already changed.
- The `marker` bundle offers `llm-note` 1.0.5 as an optional module, so a fresh installation gets the notes page. The Python lock gains its build backend `hatchling` (five packages, no other version moved).
- The `mile201` pin of the `marker` bundle moves from `c7895ee` to `b50af0a` (notes, stored schedules, module roles, agents that work on tasks and keep notes, model choice), the `task-master` pin from `f9ab4ee` to `6ed375c`, the `USMC` pin from `0c94978` to `1eafc88` (agents need its scoped entries). The newer `task-master` manifest is marked public, which the host requires before it offers the module's roles.
- The `mile201` pin of the `marker` bundle moves from `f07afdc` to `c7895ee` (mile201#7 chat history, mile201#8 device sign-in page). The provider manifest is unchanged; the overlay was regenerated with `tools/bind_marker.py`. No other pin moved.
- The `mile201` pin of the `marker` bundle moves from `c2c7073` to `f07afdc` (mile201#6, module probe `serve --profile marker`). The provider manifest is unchanged; the overlay was regenerated with `tools/bind_marker.py`. No other pin moved.
- Re-exported every bundle from the current composition source. Components gained roles, functions and `provides` entries. The finance bundle gained two public account modules, and the media bundle gained a storyboard module and skill plus MediaBrain. One private finance module stays out of the projection under new strip rule S10. Page hashes and component counts follow.
- Bundle IDs are checked as lowercase slugs of one or more words (single-word IDs such as `marker` are valid). The fixed projection inventory is now 20/15/18.
- `tools/export_from_source.py` honours an optional `match_pattern` on the host-name rule (S5). Host-shaped names that reach the export through file names of host-scoped source records are redacted too.
- Run the public gate before dependency installation in CI; pin checkout/setup-python to verified full commit SHAs and disable persisted checkout credentials.

## [1.0.3] - 2026-09-19

### Added
- **Composition Lifecycle Sequence Diagrams**: Added bilingual Mermaid `sequenceDiagram` to `README.md` and `README_de.md` detailing the 4-stage runtime execution flow (Discovery & Verification, Capability Graph Construction, Choice & Constraint Resolution, Runtime Activation).
- **Code Style & Test Badges**: Added Shields.io badges for Ruff code style and Pytest test suite status to both README files.
- **Mermaid Guardrail Contract Test**: Added contract test in `tests/test_repository_hygiene.py` validating Mermaid syntax integrity and presence of lifecycle sequence diagrams.

### Changed
- **Version Bump**: Bumped version to 1.0.3 in `pyproject.toml` and test assertions.
- **LLM Context & Marketing Audit**: Updated `llms.txt` check timestamp to 2026-09-19 and added Pfad B audit history in `MARKETING-LOG.txt`.

## [1.0.2] - 2026-09-14

### Added
- **CI Hardening**: Added `timeout-minutes: 15` and concurrency cancel-in-progress to `.github/workflows/ci.yml`.
- **Stale Automation Hardening**: Added `timeout-minutes: 10` and concurrency cancel-in-progress to `.github/workflows/stale.yml`.
- **Welcome Contributor Workflow**: Added `.github/workflows/welcome.yml` with `actions/first-interaction@v3` (timeout-minutes: 5, least-privilege permissions).
- **Security Policy**: Added `SECURITY.md` establishing local-first zero-network-egress guarantees, declarative manifest integrity, and 48h vulnerability response SLA.
- **Discoverability & Marketing Log**: Added `MARKETING-LOG.txt` defining value proposition, target personas, SEO queries, and ecosystem positioning.
- **Extended Contract Tests**: Added new tests in `tests/test_repository_hygiene.py` validating CI timeouts, welcome workflow, security policy SLA, marketing log, and multi-host lock exclusions.

### Changed
- **Gitignore Hardening**: Expanded `.gitignore` with comprehensive multi-host cloud-sync conflict masks (`* (kopie)*`, `* (copy)*`, `*conflicted copy*`, `*-ASUS*`, `*-WORKSTATION*`, `*.sync-conflict-*`), multi-agent locks (`LOCK`, `LOCK.*`, `*.lock`, `uv.lock`), and coverage/test caches.
- **PEP 621 Standardisation**: Harmonized `pyproject.toml` version to `1.0.2`, added URLs (`Documentation`, `LLM Ready`, `Security Policy`, `Marketing Log`), and standardized pytest `addopts`.
- **LLM Context Refresh**: Updated `llms.txt` verification timestamp to 2026-09-14 and indexed security policy and marketing log.

## [1.0.1] - 2026-09-10

### Added
- **PEP 621 Metadata**: Added `pyproject.toml` declaring package metadata, classifiers, URLs, test/dev dependencies, and pytest/ruff configuration.
- **CI Matrix Workflow**: Added GitHub Actions Multi-OS Matrix (`.github/workflows/ci.yml`) testing on Python 3.10, 3.11, and 3.12 across Ubuntu and Windows runners.
- **Stale Automation**: Added `.github/workflows/stale.yml` for automated issue and pull request lifecycle management.
- **Automated Contract & Hygiene Tests**:
  - `tests/test_repository_hygiene.py`: Contract tests for PEP 621 metadata, license integrity, multi-agent lock gitignores, CI matrix specification, and bilingual README parity.
  - `tests/test_bundle_contracts.py`: Comprehensive schema and contract validation for all 13 bundles in `manifests/bundles/`, verification of `manifests/bundles.catalog.v1.json`, contract validation against `contracts/bundle-family-contract.v1.json` and `contracts/choice-bundle-contract.v1.json`, verification of `manifests/export-receipt.v1.json` file listings, and bit-level canonical `content_hash` verification across all 17 JSON artifacts.
- **Status Badges**: Added Shields.io badges in `README.md` and `README_de.md` for CI status, supported Python versions, MIT license, bundle catalog count, schema version, public release status, llms.txt readiness, and ecosystem affiliation.

### Changed
- **Gitignore Hardening**: Added exclusions for multi-agent locks (`LOCK.*`, `*.lock`, `LOCK.permissions.json`), multi-host synchronization conflicts (`*-conflict-*`, `*-ASUS-GEI.*`, `*-WORKSTATION-LG.*`), and test/build artifacts.
- **Metadata Refresh**: Updated `llms.txt` verification timestamp to 2026-09-10.

## [1.0.0] - 2026-08-08

### Added
- **Initial Public Release (Waves 1 and 2)**: 13 bundle manifests released across two functional rings:
  - Ring 1 (Functional Core): `ellmos-working-memory-bundle`, `ellmos-memory-human-context-bundle`, `ellmos-agents-bundle`, `ellmos-coordination-choice-bundle`, `ellmos-knowledge-bundle`.
  - Ring 2 (Life, Work, and Domain Assistants): `ellmos-daily-life-bundle`, `ellmos-finance-assist-bundle`, `ellmos-health-assist-bundle`, `ellmos-doc-handler-bundle`, `ellmos-media-production-bundle`, `ellmos-voice-media-assist-bundle`, `ellmos-briefing-bundle`, `ellmos-knowledge-search-choice-bundle`.
- **Reproducible Export**: Tool `tools/export_from_source.py` projecting bundle manifests from private composition repository with bit-identical repeatability.
- **Visual Design System & Banners**: Tool `tools/generate_banner.py`, frozen design tokens (`assets/design/tokens.json`), SVG template, and dedicated banners for all 13 bundles in `assets/banners/`.
- **Contracts**: Declarative contracts in `contracts/` (`bundle-family-contract.v1.json`, `choice-bundle-contract.v1.json`).
- **Catalog & Manifests**: `manifests/bundles.catalog.v1.json` and export receipt `manifests/export-receipt.v1.json`.
- **Bilingual Documentation**: Comprehensive `README.md` and `README_de.md` with 1:1 parity and dedicated detail pages in `docs/bundles/`.
- **Machine-Readable Context**: `llms.txt` defining bundle architecture, audience, and search phrases.
