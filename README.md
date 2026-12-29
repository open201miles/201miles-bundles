<img src="assets/banner-201miles.png" width="100%" alt="201miles bundles banner: colour-grouped buoy sets led by an orange marker buoy">
<!-- alternate banners: assets/banner-b.png, assets/banner-c.png (swap on occasion) -->

# bundles

The recipe layer of the open201miles ecosystem (mile201): bundle manifests, catalogues, and composition
knowledge.

[![CI](https://github.com/open201miles/201miles-bundles/actions/workflows/ci.yml/badge.svg)](https://github.com/open201miles/201miles-bundles/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/)
[![Code style: ruff](https://img.shields.io/badge/code%20style-ruff-000000.svg)](https://github.com/astral-sh/ruff)
[![Tests: pytest](https://img.shields.io/badge/tests-pytest-blue.svg)](tests)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Bundles: 15](https://img.shields.io/badge/bundles-15%20manifests-informational.svg)](manifests/bundles.catalog.v1.json)
[![Schema: v1](https://img.shields.io/badge/schema-ellmos.bundle.v1-blueviolet.svg)](contracts/bundle-family-contract.v1.json)
[![Status: Public Release](https://img.shields.io/badge/status-public%20release-success.svg)](README.md#read-this-first-what-a-bundle-is-and-what-it-is-not)
[![llms.txt](https://img.shields.io/badge/llms.txt-ready-blue.svg)](llms.txt)
[![Ecosystem: open201miles](https://img.shields.io/badge/ecosystem-open201miles-orange.svg)](https://github.com/open201miles)

*[Deutsch](README_de.md)*

> **Public release — Waves 1 and 2.** All thirteen bundles currently in this repository were
> released on 2026-08-08 after their publication check and an explicit owner decision. Later
> waves remain individually gated — see *[Release conditions](#release-conditions)*.

> [!NOTE]
> **AI / LLM Integration**: For machine-readable context and LLM search terms, see
> [`llms.txt`](./llms.txt).

---

## Read this first: what a bundle is, and what it is not

**A bundle is a recipe, not a program.** These files describe which components form a working
unit, which role each fills, what it provides and consumes, and which alternatives were weighed.
They are machine-readable and you can compute with them — but nothing here starts.

For **mile201**, the [201miles-adaptive-installer](https://github.com/open201miles/201miles-adaptive-installer) reads the `marker` recipe,
places the sources and prepares the local host. Start with the
[installation steps below](#run-the-marker-composition-from-public-sources).
The other recipes document how to compose components. Check each component's
setup instructions before using it.

## Why a recipe is worth publishing at all

A bundle manifest is a **recipe = seed + ingredient list**.

The ingredient list is the easy half. Every bundle resolves completely into a flat list of
repositories, skills and agent roles — and every one of those is public and findable on its own.

The **seed** is the half that does not resolve: which parts belong together, which role each
fills, which alternative was chosen under which criteria, in what order things are built. That
knowledge is not recoverable from the ingredient list. **Having all the modules is not having the
system** — which is exactly why the recipes are the interesting thing to publish and not an
afterthought.

## What is in here today

15 bundles: two rings, one local host (formerly BACH) and the `marker` composition. Every component of every one of them is publicly available today,
optional components included — that is the admission criterion.

**Ring 1 — the functional core.** The smallest set that adds up to a working system: memory both
short and long, access to an agent, selection knowledge, and a way to acquire knowledge.

| Bundle | Class | Pillar | Components | What it carries |
|---|---|---|---|---|
| `ellmos-working-memory-bundle` | platform | memory | 5 | session state: what was captured, what is still open |
| `ellmos-memory-human-context-bundle` | platform | memory | 6 | durable memory and the user model |
| `ellmos-agents-bundle` | platform | control | 7 | access to the runtime — the stand-in for a runtime of our own |
| `ellmos-coordination-choice-bundle` | choice | control | 2 | selection knowledge: the visible proof a recipe beats a list |
| `ellmos-knowledge-bundle` | platform | — | 8 | finding and preparing knowledge |

**Ring 2 — breadth at no extra risk.** Equally clean, and useful from day one.

| Bundle | Class | Pillar | Components |
|---|---|---|---|
| `ellmos-doc-handler-bundle` | domain | domain | 11 |
| `ellmos-media-production-bundle` | domain | — | 9 |
| `ellmos-daily-life-bundle` | domain | uas | 6 |
| `ellmos-voice-media-assist-bundle` | domain | uas | 3 |
| `ellmos-health-assist-bundle` | domain | uas | 2 |
| `ellmos-briefing-bundle` | domain | uas | 1 |
| `ellmos-finance-assist-bundle` | domain | uas | 3 |
| `ellmos-knowledge-search-choice-bundle` | choice | — | 1 |

**Host — where the rings run.** The local host of a mile201 system in its legacy mile200 edition (formerly BACH). A composition
combines its capability bundles with exactly one host.

| Bundle | Class | Pillar | Components | What it carries |
|---|---|---|---|---|
| `ocean-local-bach-host` | platform | control | 3 | the mile200 runtime (formerly BACH) and the shared operator GUI it serves |
| [`marker`](docs/bundles/marker.md) | platform | control | 19 | mile201 host, shared GUI, optional tray, role control and PingPong template |

The catalog lists 86 component slots across all bundles. A slot can refer to a module used in several bundles.
See `manifests/bundles.catalog.v1.json` for the index.

**What is deliberately absent:** bundles whose components are not all public yet. A recipe with
its alternatives trimmed away to make it publishable loses the very seed that made it worth
having, so those wait rather than ship diminished.

## Run the `marker` composition from public sources

The `marker` bundle binds the `mile201` runtime host and its modules to exact public commits (`marker/provider-pins.v1.json`; the overlay in `marker/` is generated from it by `tools/bind_marker.py`). The Python side is locked as well, so a fresh machine needs public sources only:

- `marker/python-lock.txt` is a hash-locked requirements file, generated with `uv` from `marker/python-lock.in`. It pins the runtime dependencies of the 14 source modules (the `mile201` host plus 13 additional modules), including FastAPI, Uvicorn, Pydantic, httpx and cryptography and the build backends the modules build with (`setuptools`, `wheel`, `hatchling`): 29 packages, every published file hash of each version. The same file serves Windows, macOS and Linux. It is made for Python 3.12; its first line says so, and the installer refuses another minor version.
- The GUI is a separate release archive. Use the installer's [quickstart](https://github.com/open201miles/201miles-adaptive-installer#quickstart--usage)
  to obtain its matching recipe and skills registry, inspect `plan` and place the
  components with `up --apply --place-only` before building the Python environment. The installer pins a specific recipe commit.
  Run the following in the installer checkout with the bundles checkout at
  `../bundles` and the workspace at `../mile201-workspace`. Check the expected
  digest against that release before applying. Pair only the intended local device.

```bash
python ocean.py env --workspace ../mile201-workspace --lock ../bundles/marker/python-lock.txt \
  --lock-sha256 5c5dfaf0799678f1c58bf44229c1219fdf5ee0daa38f358e7e3343ff9ffaf167 --apply
python ocean.py start --workspace ../mile201-workspace
python ocean.py pair --workspace ../mile201-workspace
```

`env --apply` installs the locked packages with `--require-hashes --only-binary=:all:` (the one step that downloads wheels) and builds the 14 modules from their placed sources against the locked backends, without dependencies or an index. The file needs LF line endings; `.gitattributes` keeps them in a Windows checkout, and a different hash is refused.

To move a pin or a dependency: edit `marker/python-lock.in` or the pins, regenerate with `uv pip compile --generate-hashes --python-version 3.12 --no-header --no-annotate marker/python-lock.in` (the output is the same for `--python-platform x86_64-pc-windows-msvc`, `aarch64-apple-darwin` and `x86_64-unknown-linux-gnu`), keep the three comment lines at the top of the lock, and update the SHA-256 here and in `README_de.md`. `tests/test_python_lock.py` fails until both agree.

**Desktop profile.** The server keeps 14 source modules. The desktop profile adds the tray for
15 source modules and the same GUI archive. Select `marker/system.desktop.v1.json` for both
`plan` and `up` and use the [matching desktop lock](docs/bundles/marker.md) for `env`.
Verify its SHA-256 against `marker/source-provenance.json` at the pinned bundle commit.
Start the tray separately in the local desktop session using the
[installer instructions](https://github.com/open201miles/201miles-adaptive-installer/blob/main/docs/desktop-tray.md).
No tray or login item starts with the service.

**Local role control.** Choose `marker/system.roles.v1.json` with `marker/python-roles.txt`
for 16 source modules, including agents-heart and clutch. Choose `marker/system.full.v1.json`
with the platform-specific full lock for 17 source modules including the tray. All profiles
use the same GUI archive. Enable role dispatch separately for the intended workspace.
See [profile selection](docs/bundles/marker.md) for the operator settings.

**Optional PingPong template.** Use `marker/system.roles-pingpong.v1.json` with
`marker/python-roles.txt` to add one template to the roles profile. Supply
`--skills-registry` from the exact standalone Git checkout of the skills repository.
The installer needs its GUI extra for YAML support. Only the two Markdown files
are installed. No scripts run and no tool rights are granted. All other profiles,
including full, omit this skill. Preview changes with `python ocean.py update` before
confirming a new selection or revision with `--skill-selection pingpong`, or
removal with `--skill-selection none`.

## How to read a manifest

| Field | What it tells you |
|---|---|
| `components[]` | the ingredient list: modules, skills, access surfaces, software apps |
| `requirement` | `required`, `recommended` or `optional` — what a deployment may leave out |
| `provides` / `consumes` | the capability each component brings and needs; this is what makes the list a graph rather than a pile |
| `role` | what a component is here *for*, which is not the same as what it is |
| `choice_groups` | alternatives for a role, with the criteria to pick between them; cardinality is owned by the composition rules, not by the bundle |
| `pillar` | the family: memory keeps state, control steers it, uas serves the person, domain carries subject matter |
| `class` | `platform`, `domain` and `hosted-private` are functional; `choice` is a selection register; `synthetic` expands to its members |
| `content_hash` | over the manifest without the field itself, so it can be verified in place |

## From the marker recipe to a running workspace

```mermaid
sequenceDiagram
    actor Operator
    participant Installer as 201miles-adaptive-installer
    participant Recipe as marker
    participant Workspace
    Operator ->> Installer: plan
    Installer ->> Recipe: Check source pins and bindings
    Installer -->> Operator: Report selected sources and blockers
    Operator ->> Installer: up --apply
    Installer ->> Workspace: Place verified modules and GUI
    Operator ->> Installer: env --apply
    Installer ->> Workspace: Prepare Python environment
    Operator ->> Installer: start
    Workspace -->> Operator: Local service status
```

Check the installed workspace with `python ocean.py status --workspace ../mile201-workspace`.
Verify the reported components and the GUI in a paired session. A catalog entry
alone establishes neither installation nor access to a capability.

## Status: the traffic light

Rollout is incremental, not a big bang. A bundle goes green when each of its components is public
and checked.

| | |
|---|---|
| Bundles green-capable | **15** |
| Blocked by components that are not public | 17 further bundles |
| Largest single lever | largely resolved on 2026-08-08 — three of the four repositories are public; `ellmos-core` alone still blocks three bundles |

Whether `ellmos-core` follows is a decision for the owner of the ecosystem, and no automated
process anticipates it.

## Release conditions

A wave is released when all three of these are met:

1. **Branding package complete** — repository cut, banner, how bundles appear on the organisation
   profile.
2. **Publication check passed** — law, privacy and licensing reviewed for the wave, no blockers.
3. **User click for this wave** — each wave is released on an explicit decision, and a released
   wave says nothing about the next one.

### Released so far

**Waves 1 and 2 — 2026-08-08, all thirteen bundles currently in this repository.**

| Condition | How it was met |
|---|---|
| 1 Branding | Banner, German page and self-contained preview exist for every bundle, plus an index over all thirteen; the design was reviewed and frozen by the owner on 2026-08-08. |
| 2 Publication check | `repo-publish-check` run over the full repository — every tracked file *and* the complete commit history scanned for credentials, local paths and hostnames; no blockers. Licence: MIT. |
| 3 User click | Explicit owner decision on 2026-08-08, covering waves 1 and 2 together (wave 2 had been gated only on a privacy fix, which was closed at source beforehand). |

The gate file `PRIVATE.txt` was removed in the same step — it existed to prevent an accidental
publication, and that risk ends where the repository becomes public.

**What still applies to later waves.** Condition 3 does not carry over: new recipes are not added
because the last wave went well. Each further wave is checked again under condition 2 **before it
is committed** — in a public repository the commit *is* the publication, so the check moves ahead
of it rather than ahead of a visibility switch.

## How these files got here

The recipes are not maintained here. They are **projected** out of a private composition
repository by `tools/export_from_source.py`, and what gets removed or rewritten on the way is
declared as data in an export contract rather than buried in the script:

- host names, internal paths and unresolvable internal identifiers are stripped or neutralised
- components carrying operating data of a real organisation are excluded — the source keeps them,
  this projection does not
- the private source repository is never named

Two properties make the result checkable rather than merely asserted:

- **Reproducible.** Run the export twice against the same source state and the second run
  produces no diff. `--check` reports drift instead of writing.
- **Verifiable.** Every manifest carries a `content_hash` over its exported form, and
  `manifests/export-receipt.v1.json` records the source state each file came from. A hash that
  belonged to the unexported original would make an honest file look tampered with, so the export
  re-pins them.

```bash
python tools/export_from_source.py --source <path-to-source> --check
```

The exporter compares bundle IDs before writing any file. If an ID would disappear,
it lists the affected bundles and stops. Review the source catalog and export scope.
For an intentional retirement, review the catalog change separately first.
`--check` never writes files. Exit codes are 0 for an exact match, 1 for differences
and 2 for a blocked export or invalid input. Retained IDs alone do not verify versions.

### Check the public projection offline

From a checkout, Python 3.10+ is enough; no installation, network access or private
source is needed:

```bash
python -I -S tools/validate_projection.py
```

This read-only gate parses all 20 public JSON documents and verifies the 19 declared
canonical SHA-256 hashes: UTF-8 JSON, sorted keys, compact separators, and only the
document's own `content_hash` removed. Nested hashes remain reference pins. It checks
the 15 catalog entries against manifest paths, IDs and hashes, public contract and
choice-bundle pins, and the receipt's 18 unique public targets. Target paths must stay
inside the checkout, including resolved symbolic links.

It also checks all 15 SVG banners and embedded previews against the frozen renderer,
with the two catalog-backed pillar/chip exceptions described in
[`assets/design/README.md`](assets/design/README.md). Missing pillar evidence fails;
the gate never assigns a new pillar or changes an asset. Errors name the relative
file and violated invariant and exit nonzero. The unchanged released projection exits
zero. CI runs this same command on pull requests and pushes to `main`/`master`, before
installing test dependencies; its actions are pinned to full commit SHAs.

The receipt's `source_sha256` fields hash private original bytes, not exported bytes.
The gate checks their format and the public targets, without resolving `source_path`
or the private export contract. It proves public internal consistency and banner
reproducibility; source authenticity, redaction completeness and private composition
semantics remain with the source checks. The fixed 20/15/18 inventory covers this
released projection and grants no authority to publish further recipes.

## Banners and pages

**Status: the series is complete.** All 15 bundles have a banner, a page in German and a
self-contained local preview. The design was ratified on the pilot
(`ellmos-daily-life-bundle`) and is frozen since: palettes, template and generator do not move
any more, the series only adds scenes and polishes over the catalogue.

**→ [`docs/bundles/README.md`](docs/bundles/README.md) is the index**, grouped by pillar, with
every banner in it.

### The series at a glance

**Deep water — `memory`**

<p>
  <a href="docs/bundles/ellmos-working-memory-bundle.md"><img src="assets/banners/ellmos-working-memory-bundle.svg" width="404" alt="Working Memory Bundle — deep water"></a>
  <a href="docs/bundles/ellmos-memory-human-context-bundle.md"><img src="assets/banners/ellmos-memory-human-context-bundle.svg" width="404" alt="Memory Human Context Bundle — deep water"></a>
</p>

**Clear water — `control`**

<p>
  <a href="docs/bundles/ellmos-agents-bundle.md"><img src="assets/banners/ellmos-agents-bundle.svg" width="404" alt="Agents Bundle — clear water"></a>
  <a href="docs/bundles/ellmos-coordination-choice-bundle.md"><img src="assets/banners/ellmos-coordination-choice-bundle.svg" width="404" alt="Coordination Choice Bundle — clear water"></a>
  <a href="docs/bundles/ocean-local-bach-host.md"><img src="assets/banners/ocean-local-bach-host.svg" width="404" alt="mile201 Local Host (mile200) — clear water"></a>
</p>

**The harbour — `uas`**

<p>
  <a href="docs/bundles/ellmos-daily-life-bundle.md"><img src="assets/banners/ellmos-daily-life-bundle.svg" width="404" alt="Daily Life Bundle — the harbour"></a>
  <a href="docs/bundles/ellmos-voice-media-assist-bundle.md"><img src="assets/banners/ellmos-voice-media-assist-bundle.svg" width="404" alt="Voice and Media Assist Bundle — the harbour"></a>
  <a href="docs/bundles/ellmos-health-assist-bundle.md"><img src="assets/banners/ellmos-health-assist-bundle.svg" width="404" alt="Health Assist Bundle — the harbour"></a>
  <a href="docs/bundles/ellmos-briefing-bundle.md"><img src="assets/banners/ellmos-briefing-bundle.svg" width="404" alt="Briefing Bundle — the harbour"></a>
  <a href="docs/bundles/ellmos-finance-assist-bundle.md"><img src="assets/banners/ellmos-finance-assist-bundle.svg" width="404" alt="Finance Assist Bundle — the harbour"></a>
</p>

**Freight water — `domain`**

<p>
  <a href="docs/bundles/ellmos-doc-handler-bundle.md"><img src="assets/banners/ellmos-doc-handler-bundle.svg" width="404" alt="Document Handler Bundle — freight water"></a>
  <a href="docs/bundles/ellmos-knowledge-bundle.md"><img src="assets/banners/ellmos-knowledge-bundle.svg" width="404" alt="Knowledge Bundle — freight water, pillar derived"></a>
  <a href="docs/bundles/ellmos-media-production-bundle.md"><img src="assets/banners/ellmos-media-production-bundle.svg" width="404" alt="Media Production Bundle — freight water, pillar derived"></a>
</p>

**Across two pillars**

<p>
  <a href="docs/bundles/ellmos-knowledge-search-choice-bundle.md"><img src="assets/banners/ellmos-knowledge-search-choice-bundle.svg" width="404" alt="Knowledge Search Choice Bundle — choice register across memory and domain"></a>
</p>

The visual language comes from the ecosystem's water lexicon: each of the four pillars is a
body of water with its own light and its own symbol.

| Pillar | Water | The picture |
|---|---|---|
| `memory` | deep water | the boat and the track opening astern — the memory carries, and it is the distance covered |
| `control` | clear water | the helm, one spoke marked: steering means making one course legible |
| `uas` | the harbour | different nets catch different fish; the species are the end products as one gets them |
| `domain` | freight water | crane, barge, containers — one piece of freight moves at a time |

`assets/design/README.md` carries the rules the series keeps, including what happens when a
manifest names no pillar; `assets/design/tokens.json` is the single place a colour is decided.

```bash
python tools/generate_banner.py <bundle-id>          # title and pillar from the manifest
python tools/generate_banner.py <bundle-id> --check  # drift instead of writing
```

Banners are drawn here rather than projected from the source, and they are reproducible the
same way the manifests are: no timestamps, no random placement, run twice and the second run
produces no diff. Every banner is self-contained SVG — no external fonts, no raster images,
no network references.

## Licence

MIT, chosen by the owner on 2026-08-08 and committed as [`LICENSE`](LICENSE). It covers
everything in this repository — manifests, contracts, documentation and tools alike; there is no
third-party code here to license separately, since the scripts under `tools/` use only the Python
standard library. That settles the licence part of the publication check; its law and privacy
parts stay open, per wave.
