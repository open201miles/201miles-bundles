# Marker

![Marker – Klarwasser](../../assets/banners/marker.svg)

Marker verbindet einen mile201-Host mit der gemeinsamen Bedienoberfläche. Wähle das Profil bei der Installation.
Eine laufende Installation behält ihre eigene Datenbank, ihre Geräte und den angemeldeten Benutzer.

| Profil | Systemdatei im Ordner `marker/` | Umfang bei vollständiger Installation |
|---|---|---|
| Server | `system.v1.json` | 14 Quellmodule und das GUI-Archiv |
| Desktop | `system.desktop.v1.json` | 15 Quellmodule einschließlich Tray und dasselbe GUI-Archiv |
| Rollen | `system.roles.v1.json` | 16 Quellmodule einschließlich Rollensteuerung und dasselbe GUI-Archiv |
| Rollen mit PingPong | `system.roles-pingpong.v1.json` | 16 Quellmodule, eine zusätzliche Rollenvorlage und dasselbe GUI-Archiv |
| Vollständig | `system.full.v1.json` | 17 Quellmodule einschließlich Tray und Rollensteuerung sowie dasselbe GUI-Archiv |

Das Serverprofil ist voreingestellt. Talk und das Notizbuch sind in allen Profilen optional.
Bei Desktop und Vollständig kommt `module:ellmos-tray` als weitere optionale Quelle hinzu.
Eine fehlende optionale Quelle ist im Installationsbeleg erkennbar. Sie lässt sich erst nach
erfolgreicher Installation verwenden. Die Auswahl richtet keinen Autostart ein.

## Installation

1. Verwende den [Installer](https://github.com/open201miles/201miles-adaptive-installer) mit dem dort
   festgelegten Stand dieses Repositorys, dem passenden Skills-Register und dem geprüften GUI-Archiv.
   Die [Quellstände](../../marker/provider-pins.v1.json) nennen die Versionen.
2. Führe `python ocean.py plan` aus. Gib beim Parameter `--system-manifest` die Systemdatei aus der Tabelle an.
   Verwende dieselbe Auswahl beim Platzieren mit `python ocean.py up --apply --place-only`. Prüfe, ob der Beleg
   die gewünschten Module einschließlich der optionalen Quellen enthält.
3. Verwende Python 3.12 und die Paketliste für genau dieses Profil. Vergleiche den SHA-256-Wert mit
   `inputs_sha256` im [Herkunftsbeleg](../../marker/source-provenance.json) des festgelegten Stands.
   Übergib diesen erwarteten Wert an `--lock-sha256`.
4. Erzeuge die Umgebung mit `python ocean.py env --apply` und prüfe sie mit `python ocean.py env --verify`.
   Beide Aufrufe benötigen denselben Arbeitsordner, dieselbe Datei unter `--lock` und denselben Prüfwert.
   Starte den lokalen Dienst mit `python ocean.py start --workspace PFAD`. Die vollständige
   [Installationsanleitung](../../README_de.md) nennt die übrigen Argumente.

| Ziel | Paketliste unter `marker/` | Voraussetzung für das Tray |
|---|---|---|
| Server | `python-lock.txt` | Keine grafische Sitzung nötig |
| Windows x64 | `python-desktop-windows-x64.txt` | Interaktive Sitzung, Python mit Tk und Windows-Anmeldeinformationsverwaltung |
| macOS auf Apple Silicon | `python-desktop-macos-arm64.txt` | Lokale Sitzung mit entsperrtem Schlüsselbund |
| Linux x64 | `python-desktop-linux-x64.txt` | Desktop mit Tray-Unterstützung, D-Bus und Secret Service. Die verfügbaren Menüs hängen vom Desktop ab. |

## Eine zusätzliche Rollenvorlage installieren

Nur **Rollen mit PingPong** installiert die Vorlage `skill:pingpong:pingpong`.
Verwende dafür einen eigenen Klon von [skills](https://github.com/open201miles/skills) am Commit
aus `skills_registry.uri` und übergib dessen `registry/components.json` mit `--skills-registry`.
Ein verknüpfter Git-Arbeitsbaum oder die einzelne Registerdatei genügt hier nicht.
Installiere das GUI-Extra des Installers für PyYAML. Der Installer übernimmt die geprüften
Dateien `SKILL.md` und `SKILL.en.md` ohne Skripte oder Zugriffsrechte. Wähle die Vorlage
anschließend in der Agentenbibliothek.

Prüfe beim Wechsel zuerst die Vorschau mit `python ocean.py update` ohne `--apply`. Im Feld `skill_change`
stehen Quelle und gewünschter Wechsel. Für die Aufnahme und bei einer neuen Revision
bestätigst du mit `--skill-selection pingpong`. Für die Entfernung wählst du ein Profil ohne
PingPong und bestätigst mit `--skill-selection none`. Die unveränderte Auswahl am gleichen
Stand braucht keine neue Bestätigung. Änderungen an den beiden Dateien oder zusätzliche
Dateien blockieren den Austausch. Prüfe dann die Ursache, bevor du den Vorgang wiederholst.

## Rollensteuerung einschalten

Für **Rollen** und **Rollen mit PingPong** verwende `python-roles.txt`. Bei **Vollständig** ersetzt du in der Tabelle
`python-desktop-` durch `python-full-`. Die übrigen Anforderungen des jeweiligen Systems gelten auch hier.
Alle drei Profile ergänzen `agents-heart` für die Zuordnung eines Auftrags und `clutch` für die Auswahl
eines vom Host zugelassenen lokalen Modells. Die Installation vergibt keine Werkzeugrechte.

Prüfe im Installationsbeleg beide Quellen und die Umgebung. Setze vor dem ersten Start
`MILE201_OPERATOR_WORKSPACE` auf den absoluten, aufgelösten Arbeitsordner,
`MILE201_OPERATOR_FEATURES` auf `roles` und `MILE201_ROLE_DISPATCH` auf `installed`.
Bei einer bereits gewählten Funktion wie `backups` lautet die gemeinsame Auswahl `backups,roles`.
Übernimm diese Einstellungen auch beim Update und bei späteren Dienststarts.
Ein laufender Prozess behält seine bisherigen Einstellungen bis zum Neustart.

Prüfe die Auftragsdetails in der Agentenbibliothek nach einem ersten Rollenauftrag.
Bei aktiver Steuerung müssen dort die Zuordnung durch agents-heart und die Auswahl durch clutch
erkennbar sein. Ohne Aktivierung übernimmt der Host beide Schritte. Die optionale Web-App von
clutch gehört zu keinem dieser Profile. Weitere Einstellungen stehen in der
[Anleitung für den Dienst](https://github.com/open201miles/201miles-adaptive-installer/blob/main/docs/host-options_de.md).

## Tray mit dem laufenden Dienst verbinden

Wechsle ins Verzeichnis des Installers. Ersetze `PFAD` durch den absoluten Arbeitsordner.
Der erste Befehl prüft die Sitzung und gibt die Adresse für die Desktop-App aus.
Starte das Tray erst nach erfolgreicher Prüfung und kopple es als eigenes Gerät.

```sh
python -m tools.desktop_tray --workspace PFAD
python -m tools.desktop_tray --workspace PFAD --start
```

Der zweite Befehl bleibt im Vordergrund. Talk verwendet dieses Menü. Mit **Beenden** schließt du das Tray.
Der Dienst läuft weiter. Bei `python ocean.py down --workspace PFAD` beendet der Starter auch sein Tray.
Für die erneute Kopplung und für andere Betriebssysteme gilt die
[Tray-Anleitung](https://github.com/open201miles/201miles-adaptive-installer/blob/main/docs/desktop-tray.md).
Die Anleitung beschreibt die Quellinstallation. Das MSIX-Paket hat einen eigenen Installationsweg.

## Für die Pflege der Paketlisten

Alle zusätzlichen Listen übernehmen die Versionen aus `marker/python-lock.txt`. Verwende
`python-desktop.in`, `python-roles.in` oder `python-full.in` mit Python 3.12 und `uv`.
Vergleiche bei Rollen alle drei Zielplattformen. Eine gemeinsame Liste setzt bytegleiche
Ergebnisse voraus. Das folgende Beispiel für Desktop läuft in einer Shell
im Ordner `marker/`. Es schreibt eine Vergleichsdatei und lässt die veröffentlichte Liste unverändert.

```sh
ziel=$(mktemp -d)
uv pip compile --python-version 3.12 --python-platform aarch64-apple-darwin \
  --only-binary=:all: --generate-hashes --no-header --no-annotate \
  --constraints python-lock.txt -o "$ziel/marker-macos-arm64.txt" python-desktop.in
```

Die anderen Ziele heißen `x86_64-pc-windows-msvc` und `x86_64-unknown-linux-gnu`.
Übernimm nach dem Vergleich ausschließlich geprüfte Änderungen unterhalb der beiden Kopfzeilen.
Die erste Zeile `# ocean-python: 3.12` bindet die Python-Version. Aktualisiere anschließend im
Projektverzeichnis mit `python tools/bind_marker.py --sync-recipe` die Versionsangaben und
Prüfsummen. Prüfe mit `python tools/bind_marker.py --sync-recipe --check` und
`python tools/bind_marker.py --fetch --check` die lokalen Dateien und die veröffentlichten Quellstände.

[Alle Bundles im Überblick](README.md)
