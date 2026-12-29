<img src="assets/banner-201miles.png" width="100%" alt="201miles bundles banner: colour-grouped buoy sets led by an orange marker buoy">
<!-- alternate banners: assets/banner-b.png, assets/banner-c.png (swap on occasion) -->

# bundles

Die Rezept-Schicht des open201miles-Ökosystems (mile201): Bundle-Manifeste, Kataloge und Kompositionswissen.

[![CI](https://github.com/open201miles/201miles-bundles/actions/workflows/ci.yml/badge.svg)](https://github.com/open201miles/201miles-bundles/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/)
[![Code-Stil: ruff](https://img.shields.io/badge/Code--Stil-ruff-000000.svg)](https://github.com/astral-sh/ruff)
[![Tests: pytest](https://img.shields.io/badge/Tests-pytest-blue.svg)](tests)
[![Lizenz: MIT](https://img.shields.io/badge/Lizenz-MIT-green.svg)](LICENSE)
[![Bundles: 15](https://img.shields.io/badge/Bundles-15%20Manifeste-informational.svg)](manifests/bundles.catalog.v1.json)
[![Schema: v1](https://img.shields.io/badge/Schema-ellmos.bundle.v1-blueviolet.svg)](contracts/bundle-family-contract.v1.json)
[![Status: Öffentliche Freigabe](https://img.shields.io/badge/Status-%C3%96ffentliche%20Freigabe-success.svg)](README_de.md#zuerst-lesen-was-ein-bundle-ist-und-was-nicht)
[![llms.txt](https://img.shields.io/badge/llms.txt-bereit-blue.svg)](llms.txt)
[![Ökosystem: open201miles](https://img.shields.io/badge/%C3%96kosystem-open201miles-orange.svg)](https://github.com/open201miles)

*[English](README.md)*

> **Öffentlich freigegeben — Wellen 1 und 2.** Alle dreizehn derzeit in diesem Repository
> enthaltenen Bundles wurden am 2026-08-08 nach ihrer Publikationsprüfung und einer ausdrücklichen
> Entscheidung des Eigentümers veröffentlicht. Spätere Wellen bleiben einzeln gegatet — siehe
> *[Freigabebedingungen](#freigabebedingungen)*.

> [!NOTE]
> **KI / LLM Integration**: Maschinenlesbare Kontexte und LLM-Suchbegriffe finden sich in
> [`llms.txt`](./llms.txt).

---

## Zuerst lesen: was ein Bundle ist und was nicht

**Ein Bundle ist ein Rezept, kein Programm.** Diese Dateien beschreiben, welche Komponenten eine
arbeitsfähige Einheit bilden, welche Rolle jede füllt, was sie bereitstellt und verbraucht und
welche Alternativen abgewogen wurden. Sie sind maschinenlesbar, man kann mit ihnen rechnen — aber
hier startet nichts.

Für **mile201** liest der [201miles-adaptive-installer](https://github.com/open201miles/201miles-adaptive-installer) das Rezept `marker`,
legt die Quellen ab und richtet den lokalen Host ein. Die
[Installationsanleitung](#die-komposition-marker-aus-öffentlichen-quellen-starten)
steht weiter unten. Die übrigen Rezepte beschreiben, wie sich Komponenten kombinieren
lassen. Prüfe vor dem Einsatz die Anleitung der jeweiligen Komponente.

## Warum ein Rezept überhaupt veröffentlichenswert ist

Ein Bundle-Manifest ist ein **Rezept = Seed + Zutatenliste**.

Die Zutatenliste ist die leichte Hälfte. Jedes Bundle löst sich vollständig in eine flache Liste
aus Repositories, Skills und Agentenrollen auf — und jedes davon ist einzeln öffentlich und
auffindbar.

Der **Seed** ist die Hälfte, die sich nicht auflöst: welche Teile zusammengehören, welche Rolle
jedes füllt, welche Alternative unter welchen Kriterien gewählt wurde, in welcher Reihenfolge
gebaut wird. Dieses Wissen lässt sich aus der Zutatenliste nicht rekonstruieren. **Wer alle Module
hat, hat damit noch nicht das System** — und genau deshalb sind die Rezepte das Interessante an
dieser Veröffentlichung und kein Beiwerk.

## Was heute darin liegt

15 Bundles: zwei Ringe, ein lokaler Host (früher BACH) und die Komposition `marker`. Von jedem einzelnen ist jede Komponente heute öffentlich verfügbar,
auch die optionalen — das ist das Aufnahmekriterium.

**Ring 1 — der Funktionskern.** Das Minimum, das zusammen ein arbeitsfähiges System ergibt:
Gedächtnis kurz und lang, Zugang zu einem Agenten, Auswahlwissen, Wissensbeschaffung.

| Bundle | Klasse | Säule | Komponenten | Was es trägt |
|---|---|---|---|---|
| `ellmos-working-memory-bundle` | platform | memory | 5 | Sitzungszustand: was erfasst wurde, was offen ist |
| `ellmos-memory-human-context-bundle` | platform | memory | 6 | dauerhaftes Gedächtnis und Nutzermodell |
| `ellmos-agents-bundle` | platform | control | 7 | Zugang zur Laufzeit — der Ersatz für eine eigene |
| `ellmos-coordination-choice-bundle` | choice | control | 2 | Auswahlwissen: der sichtbare Beweis, dass ein Rezept mehr ist als eine Liste |
| `ellmos-knowledge-bundle` | platform | — | 8 | Wissen finden und aufbereiten |

**Ring 2 — Breite ohne Zusatzrisiko.** Ebenso sauber und ab Tag 1 nützlich.

| Bundle | Klasse | Säule | Komponenten |
|---|---|---|---|
| `ellmos-doc-handler-bundle` | domain | domain | 11 |
| `ellmos-media-production-bundle` | domain | — | 9 |
| `ellmos-daily-life-bundle` | domain | uas | 6 |
| `ellmos-voice-media-assist-bundle` | domain | uas | 3 |
| `ellmos-health-assist-bundle` | domain | uas | 2 |
| `ellmos-briefing-bundle` | domain | uas | 1 |
| `ellmos-finance-assist-bundle` | domain | uas | 3 |
| `ellmos-knowledge-search-choice-bundle` | choice | — | 1 |

**Host — wo die Ringe laufen.** Der lokale Host eines mile201-Systems in der Legacy-Ausgabe mile200 (früher BACH). Eine Komposition
verbindet ihre Fähigkeits-Bundles mit genau einem Host.

| Bundle | Klasse | Säule | Komponenten | Was es trägt |
|---|---|---|---|---|
| `ocean-local-bach-host` | platform | control | 3 | die mile200-Laufzeit (früher BACH) und die gemeinsame Bedienoberfläche, die sie ausliefert |
| [`marker`](docs/bundles/marker.md) | platform | control | 19 | mile201-Host, gemeinsame GUI, optionales Tray, Rollensteuerung und PingPong-Vorlage |

Der Katalog enthält 86 Komponentenplätze. Ein Modul kann in mehreren Bundles vorkommen.
Das Register steht in `manifests/bundles.catalog.v1.json`.

**Was bewusst fehlt:** Bundles, deren Komponenten noch nicht alle öffentlich sind. Ein Rezept, dem
man die Alternativen wegkürzt, damit es publizierbar wird, verliert genau den Seed, der es
wertvoll macht — solche warten lieber, statt beschnitten zu erscheinen.

## Die Komposition `marker` aus öffentlichen Quellen starten

Das Bundle `marker` bindet den Laufzeit-Host `mile201` und seine Module an exakte öffentliche Commits (`marker/provider-pins.v1.json`; die Überlagerung in `marker/` erzeugt `tools/bind_marker.py` daraus). Auch die Python-Seite ist gesperrt, eine frische Maschine braucht also nur öffentliche Quellen:

- `marker/python-lock.txt` ist eine Requirements-Datei mit Hashes, mit `uv` aus `marker/python-lock.in` erzeugt. Sie enthält die Abhängigkeiten für 14 Quellmodule (den Host `mile201` und 13 weitere Module), darunter FastAPI, Uvicorn, Pydantic, httpx und cryptography, sowie die Werkzeuge zum Bauen der Module (`setuptools`, `wheel`, `hatchling`): 29 Pakete, je Version alle veröffentlichten Dateihashes. Dieselbe Datei gilt für Windows, macOS und Linux. Sie ist für Python 3.12 gemacht; die erste Zeile sagt es, und der Installer weist eine andere Nebenversion ab.
- Die Oberfläche kommt aus einem separaten Release-Archiv. Hole nach der
  [Anleitung des Installers](https://github.com/open201miles/201miles-adaptive-installer#quickstart--usage) das dazu passende Rezept
  und das Skill-Verzeichnis. Prüfe den Plan mit `plan` und richte die Komponenten
  mit `up --apply --place-only` ein. Baue anschließend die Python-Umgebung auf.
  Der Installer gibt den genauen Rezeptstand vor.
  Führe die folgenden Befehle im Verzeichnis des Installers aus. Das Rezept
  liegt hier unter `../bundles`, der Arbeitsbereich unter `../mile201-workspace`.
  Vergleiche den erwarteten Hash mit dem zugehörigen Release. Kopple nur das
  vorgesehene lokale Gerät.

```bash
python ocean.py env --workspace ../mile201-workspace --lock ../bundles/marker/python-lock.txt \
  --lock-sha256 5c5dfaf0799678f1c58bf44229c1219fdf5ee0daa38f358e7e3343ff9ffaf167 --apply
python ocean.py start --workspace ../mile201-workspace
python ocean.py pair --workspace ../mile201-workspace
```

`env --apply` installiert die gesperrten Pakete mit `--require-hashes --only-binary=:all:` (der einzige Schritt, der Wheels herunterlädt) und baut die 14 Module aus ihren platzierten Quellen gegen die gesperrten Backends, ohne Abhängigkeiten und ohne Index. Die Datei braucht LF-Zeilenenden; `.gitattributes` erhält sie im Windows-Checkout, ein abweichender Hash wird abgewiesen.

Einen Pin oder eine Abhängigkeit ändern: `marker/python-lock.in` oder die Pins anpassen, mit `uv pip compile --generate-hashes --python-version 3.12 --no-header --no-annotate marker/python-lock.in` neu erzeugen (die Ausgabe ist für `--python-platform x86_64-pc-windows-msvc`, `aarch64-apple-darwin` und `x86_64-unknown-linux-gnu` gleich), die drei Kommentarzeilen am Anfang der Lock-Datei beibehalten und den SHA-256 hier und in `README.md` nachziehen. `tests/test_python_lock.py` schlägt fehl, bis beide übereinstimmen.

**Desktop-Profil.** Der Server behält seine 14 Quellmodule. Mit dem Tray umfasst das Desktop-Profil
15 Quellmodule und dasselbe GUI-Archiv. Wähle für `plan` und `up` die Datei
`marker/system.desktop.v1.json` und für `env` die [Paketliste deines Systems](docs/bundles/marker.md).
Vergleiche die SHA-256-Prüfsumme mit `marker/source-provenance.json` im festgelegten Bundle-Stand.
Starte das Tray separat in deiner lokalen Desktop-Sitzung nach der
[Anleitung des Installers](https://github.com/open201miles/201miles-adaptive-installer/blob/main/docs/desktop-tray.md).
Beim Dienststart öffnet sich kein Tray. Es wird kein Autostart eingerichtet.

**Lokale Rollensteuerung.** Wähle `marker/system.roles.v1.json` mit `marker/python-roles.txt`
für 16 Quellmodule einschließlich agents-heart und clutch. Wähle `marker/system.full.v1.json`
mit der vollständigen Paketliste deines Systems für 17 Quellmodule einschließlich Tray.
Alle Profile verwenden dasselbe GUI-Archiv. Aktiviere die Steuerung für den gewünschten
Arbeitsordner gesondert. Die [Profilübersicht](docs/bundles/marker.md) beschreibt die Einstellungen.

**Optionale PingPong-Vorlage.** Wähle `marker/system.roles-pingpong.v1.json`
mit `marker/python-roles.txt`, um das Rollenprofil um eine Vorlage zu ergänzen.
Gib bei `--skills-registry` die Datei aus einem eigenen Git-Klon des Skills-Repositorys
am festgelegten Stand an. Das GUI-Extra des Installers stellt den YAML-Parser bereit.
Der Installer übernimmt nur die beiden Markdown-Dateien. Die Vorlage führt keine
Skripte aus und erteilt keine Werkzeugrechte. Alle anderen Profile einschließlich
„Vollständig“ lassen sie aus. Prüfe vor einem Wechsel die Vorschau mit `python ocean.py update`.
Bestätige die Aufnahme oder einen Versionswechsel mit `--skill-selection pingpong`
und die Entfernung mit `--skill-selection none`.

## Wie man ein Manifest liest

| Feld | Was es sagt |
|---|---|
| `components[]` | die Zutatenliste: Module, Skills, Zugangsflächen, Software-Apps |
| `requirement` | `required`, `recommended` oder `optional` — was ein Deployment weglassen darf |
| `provides` / `consumes` | welche Fähigkeit eine Komponente mitbringt und welche sie braucht; das macht aus der Liste einen Graphen statt eines Haufens |
| `role` | wofür eine Komponente hier da ist — nicht dasselbe wie das, was sie ist |
| `choice_groups` | Alternativen für eine Rolle samt Auswahlkriterien; die Kardinalität gehört den Kompositionsregeln, nicht dem Bundle |
| `pillar` | die Familie: memory hält Zustand, control steuert ihn, uas bedient die Person, domain trägt Fachlichkeit |
| `class` | `platform`, `domain` und `hosted-private` sind funktional; `choice` ist ein Auswahlregister; `synthetic` expandiert auf seine Mitglieder |
| `content_hash` | über das Manifest ohne dieses Feld — dadurch an Ort und Stelle prüfbar |

## Vom Marker-Rezept zum laufenden Arbeitsbereich

```mermaid
sequenceDiagram
    actor Betreiber
    participant Installer as 201miles-adaptive-installer
    participant Rezept as marker
    participant Arbeitsbereich
    Betreiber ->> Installer: plan
    Installer ->> Rezept: Quellen und Zuordnungen prüfen
    Installer -->> Betreiber: Auswahl und Hindernisse anzeigen
    Betreiber ->> Installer: up --apply
    Installer ->> Arbeitsbereich: Geprüfte Module und Oberfläche ablegen
    Betreiber ->> Installer: env --apply
    Installer ->> Arbeitsbereich: Python-Umgebung einrichten
    Betreiber ->> Installer: start
    Arbeitsbereich -->> Betreiber: Status des lokalen Dienstes
```

Prüfe die Installation mit `python ocean.py status --workspace ../mile201-workspace`.
Kontrolliere die gemeldeten Komponenten und die Oberfläche in einer gekoppelten Sitzung.
Ob ein Modul installiert ist und welche Rechte es hat, zeigt erst der tatsächlich
eingerichtete Arbeitsbereich.

## Status: die Ampel

Der Rollout ist inkrementell, kein Big Bang. Ein Bundle geht grün, wenn jede seiner Komponenten
öffentlich und geprüft ist.

| | |
|---|---|
| Bundles grün-fähig | **15** |
| Blockiert durch nicht-öffentliche Komponenten | 17 weitere Bundles |
| Größter Einzelhebel | am 2026-08-08 weitgehend aufgelöst — drei der vier Repositories sind öffentlich; allein `ellmos-core` blockiert noch drei Bundles |

Ob `ellmos-core` nachzieht, entscheidet der Eigentümer des Ökosystems; kein automatischer
Prozess nimmt das vorweg.

## Freigabebedingungen

Eine Welle wird freigegeben, wenn alle drei Bedingungen erfüllt sind:

1. **Branding-Paket fertig** — Repo-Schnitt, Banner, Auftritt der Bundles auf dem
   Organisationsprofil.
2. **Publikationsprüfung bestanden** — Recht, Privacy und Lizenz für die Welle geprüft, keine
   Blocker.
3. **User-Klick für diese Welle** — jede Welle wird einzeln freigegeben; eine gelungene Welle sagt
   nichts über die nächste.

### Bisher freigegeben

**Wellen 1 und 2 — 2026-08-08, alle dreizehn derzeit hier liegenden Bundles.**

| Bedingung | Wie sie erfüllt wurde |
|---|---|
| 1 Branding | Banner, deutsche Seite und eigenständige Vorschau für jedes Bundle, dazu ein Index über alle dreizehn; das Design wurde am 2026-08-08 vom Eigentümer abgenommen und eingefroren. |
| 2 Publikationsprüfung | `repo-publish-check` über das gesamte Repository — jede getrackte Datei **und** die vollständige Commit-Historie auf Zugangsdaten, lokale Pfade und Hostnamen geprüft; keine Blocker. Lizenz: MIT. |
| 3 User-Klick | Ausdrückliche Entscheidung des Eigentümers am 2026-08-08 für Welle 1 und 2 gemeinsam (Welle 2 hing nur an einem Privacy-Fix, der zuvor an der Quelle geschlossen wurde). |

Die Gate-Datei `PRIVATE.txt` wurde im selben Schritt entfernt — sie existierte, um eine
versehentliche Veröffentlichung zu verhindern, und dieses Risiko endet dort, wo das Repository
öffentlich wird.

**Was für spätere Wellen weiter gilt.** Bedingung 3 überträgt sich nicht: Neue Rezepte kommen nicht
hinzu, weil die letzte Welle gut lief. Jede weitere Welle wird erneut nach Bedingung 2 geprüft —
und zwar **bevor sie committet wird**, denn in einem öffentlichen Repository *ist* der Commit die
Veröffentlichung; die Prüfung rückt damit vor den Commit statt vor einen Sichtbarkeitsschalter.

## Wie diese Dateien hierher kommen

Die Rezepte werden nicht hier gepflegt. Sie werden aus einem privaten Kompositions-Repository
**projiziert**, durch `tools/export_from_source.py`; und was dabei entfernt oder umgeschrieben
wird, steht als Daten in einem Export-Vertrag statt versteckt im Skript:

- Hostnamen, interne Pfade und nicht auflösbare interne Kennungen werden entfernt oder neutralisiert
- Komponenten mit Betriebsdaten einer realen Organisation werden ausgeschlossen — die Quelle
  behält sie, diese Projektion nicht
- das private Quell-Repository wird nirgends benannt

Zwei Eigenschaften machen das Ergebnis prüfbar statt bloß behauptet:

- **Reproduzierbar.** Zweimal gegen denselben Quellstand ausgeführt, erzeugt der zweite Lauf
  keinen Unterschied. `--check` meldet Drift, statt zu schreiben.
- **Verifizierbar.** Jedes Manifest trägt einen `content_hash` über seine exportierte Fassung, und
  `manifests/export-receipt.v1.json` hält fest, aus welchem Quellstand jede Datei stammt. Ein
  Hash, der zum unexportierten Original gehört, ließe eine ehrliche Datei manipuliert aussehen —
  deshalb setzt der Export die Pins neu.

```bash
python tools/export_from_source.py --source <pfad-zur-quelle> --check
```

Vor dem ersten Schreibzugriff vergleicht der Exporter die Bundle-Kennungen. Fehlt eine
bisherige Kennung, nennt er die betroffenen Bundles und bricht ab. Prüfe dann den
Quellkatalog und die Exportfreigabe. Soll ein Bundle entfallen, lass die Änderung am
Katalog vorher gesondert prüfen. `--check` liest nur. Der Rückgabewert 0 bedeutet
Übereinstimmung, 1 meldet Unterschiede und 2 einen gesperrten Export oder ungültige
Eingaben. Auch bei vollständiger Liste müssen die Versionen geprüft werden.

### Öffentliche Projektion offline prüfen

In einem Checkout genügt Python 3.10+; Installation, Netzwerkzugriff und private
Quelle sind nicht erforderlich:

```bash
python -I -S tools/validate_projection.py
```

Dieses rein lesende Gate parst alle 20 öffentlichen JSON-Dokumente und prüft die 19
deklarierten kanonischen SHA-256-Hashes: UTF-8-JSON, sortierte Schlüssel, kompakte
Trennzeichen und nur das eigene `content_hash` des Dokuments entfernt. Verschachtelte
Hashes bleiben Referenz-Pins. Es prüft die 15 Katalogeinträge gegen Manifestpfade, IDs
und Hashes, öffentliche Contract- und Choice-Bundle-Pins sowie die 18 eindeutigen
öffentlichen Receipt-Ziele. Zielpfade müssen im Checkout bleiben, auch nach Auflösung
symbolischer Links.

Außerdem prüft es alle 15 SVG-Banner und eingebetteten Vorschauen gegen den
eingefrorenen Generator, mit den zwei katalogbelegten Säulen-/Chip-Ausnahmen aus
[`assets/design/README.md`](assets/design/README.md). Fehlende Säulenbelege führen zum
Fehler; das Gate weist keine neue Säule zu und ändert kein Asset. Fehler nennen die
relative Datei und verletzte Invariante und liefern einen Exitcode ungleich null.
Die unveränderte freigegebene Projektion liefert null. CI führt denselben Befehl bei
Pull Requests und Pushes auf `main`/`master` vor der Installation von Testabhängigkeiten
aus; ihre Actions sind auf vollständige Commit-SHAs gepinnt.

Die `source_sha256`-Felder im Receipt hashen private Originalbytes, keine Exportbytes.
Das Gate prüft ihr Format und die öffentlichen Ziele, ohne `source_path` oder den
privaten Exportvertrag aufzulösen. Es belegt öffentliche interne Konsistenz und
reproduzierbare Banner; Quellauthentizität, vollständige Bereinigung und private
Kompositionssemantik bleiben den Quellprüfungen vorbehalten. Der feste Bestand von
20/15/18 erfasst diese freigegebene Projektion und erlaubt keine Veröffentlichung
weiterer Rezepte.

## Banner & Seiten

**Status: Die Serie steht.** Alle 15 Bundles haben einen Banner, eine deutsche Seite und eine
in sich geschlossene lokale Vorschau. Das Design wurde am Piloten
(`ellmos-daily-life-bundle`) abgenommen und ist seitdem eingefroren: Paletten, Template und
Generator bewegen sich nicht mehr, die Serie ergänzt nur noch Szenen und schleift über den
Katalog.

**→ [`docs/bundles/README.md`](docs/bundles/README.md) ist die Übersicht**, nach Säulen
gruppiert, mit allen Bannern darin.

### Die Serie auf einen Blick

**Tiefenwasser — `memory`**

<p>
  <a href="docs/bundles/ellmos-working-memory-bundle.md"><img src="assets/banners/ellmos-working-memory-bundle.svg" width="404" alt="Working Memory Bundle — Tiefenwasser"></a>
  <a href="docs/bundles/ellmos-memory-human-context-bundle.md"><img src="assets/banners/ellmos-memory-human-context-bundle.svg" width="404" alt="Memory Human Context Bundle — Tiefenwasser"></a>
</p>

**Klarwasser — `control`**

<p>
  <a href="docs/bundles/ellmos-agents-bundle.md"><img src="assets/banners/ellmos-agents-bundle.svg" width="404" alt="Agents Bundle — Klarwasser"></a>
  <a href="docs/bundles/ellmos-coordination-choice-bundle.md"><img src="assets/banners/ellmos-coordination-choice-bundle.svg" width="404" alt="Coordination Choice Bundle — Klarwasser"></a>
  <a href="docs/bundles/ocean-local-bach-host.md"><img src="assets/banners/ocean-local-bach-host.svg" width="404" alt="mile201 Local Host (mile200) — Klarwasser"></a>
</p>

**Hafen — `uas`**

<p>
  <a href="docs/bundles/ellmos-daily-life-bundle.md"><img src="assets/banners/ellmos-daily-life-bundle.svg" width="404" alt="Daily Life Bundle — Hafen"></a>
  <a href="docs/bundles/ellmos-voice-media-assist-bundle.md"><img src="assets/banners/ellmos-voice-media-assist-bundle.svg" width="404" alt="Voice and Media Assist Bundle — Hafen"></a>
  <a href="docs/bundles/ellmos-health-assist-bundle.md"><img src="assets/banners/ellmos-health-assist-bundle.svg" width="404" alt="Health Assist Bundle — Hafen"></a>
  <a href="docs/bundles/ellmos-briefing-bundle.md"><img src="assets/banners/ellmos-briefing-bundle.svg" width="404" alt="Briefing Bundle — Hafen"></a>
  <a href="docs/bundles/ellmos-finance-assist-bundle.md"><img src="assets/banners/ellmos-finance-assist-bundle.svg" width="404" alt="Finance Assist Bundle — Hafen"></a>
</p>

**Frachtwasser — `domain`**

<p>
  <a href="docs/bundles/ellmos-doc-handler-bundle.md"><img src="assets/banners/ellmos-doc-handler-bundle.svg" width="404" alt="Document Handler Bundle — Frachtwasser"></a>
  <a href="docs/bundles/ellmos-knowledge-bundle.md"><img src="assets/banners/ellmos-knowledge-bundle.svg" width="404" alt="Knowledge Bundle — Frachtwasser, Säule abgeleitet"></a>
  <a href="docs/bundles/ellmos-media-production-bundle.md"><img src="assets/banners/ellmos-media-production-bundle.svg" width="404" alt="Media Production Bundle — Frachtwasser, Säule abgeleitet"></a>
</p>

**Über zwei Säulen**

<p>
  <a href="docs/bundles/ellmos-knowledge-search-choice-bundle.md"><img src="assets/banners/ellmos-knowledge-search-choice-bundle.svg" width="404" alt="Knowledge Search Choice Bundle — Auswahlregister über memory und domain"></a>
</p>

Die Bildsprache kommt aus dem Wasser-Lexikon des Ökosystems: Jede der vier Säulen ist ein
Gewässer mit eigenem Licht und eigenem Symbol.

| Säule | Gewässer | Das Bild |
|---|---|---|
| `memory` | Tiefenwasser | das Boot und die Spur, die sich achtern öffnet — das Gedächtnis trägt und ist der zurückgelegte Weg |
| `control` | Klarwasser | das Steuerrad, eine Speiche markiert: Steuern heißt, **einen** Kurs kenntlich machen |
| `uas` | Hafen | verschiedene Netze fangen verschiedenen Fisch; die Fischarten sind die Endprodukte, so wie man sie bekommt |
| `domain` | Frachtwasser | Kran, Leichter, Container — bewegt wird immer nur ein Stück auf einmal |

`assets/design/README.md` hält die Regeln der Serie fest, auch die für den Fall, dass ein
Manifest keine Säule nennt; `assets/design/tokens.json` ist der eine Ort, an dem eine Farbe
entschieden wird.

```bash
python tools/generate_banner.py <bundle-id>          # Titel und Säule aus dem Manifest
python tools/generate_banner.py <bundle-id> --check  # Drift melden statt schreiben
```

Banner werden hier gezeichnet statt aus der Quelle projiziert — und sind auf dieselbe Weise
reproduzierbar wie die Manifeste: keine Zeitstempel, keine zufällige Platzierung, zweimal
ausgeführt erzeugt der zweite Lauf keinen Unterschied. Jeder Banner ist in sich geschlossenes
SVG: keine externen Schriften, keine Rastergrafiken, keine Netzverweise.

## Lizenz

MIT, am 2026-08-08 vom Eigentümer gewählt und als [`LICENSE`](LICENSE) committet. Sie erfasst
alles in diesem Repository — Manifeste, Contracts, Dokumentation und Tools gleichermaßen; separat
zu lizenzierenden Fremdcode gibt es nicht, da die Skripte unter `tools/` ausschließlich die
Python-Standardbibliothek nutzen. Damit ist der Lizenzteil der Publikationsprüfung erledigt; deren
Rechts- und Privacy-Teil bleibt offen, je Welle.
