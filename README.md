# Xenosaga-Übersetzungen

> **Keine Spieldaten.** Dieses Repository und seine Releases enthalten **keine Daten aus
> Xenosaga**: keinen Originaltext, keine Grafiken, keinen Ton, keine Programmdateien, keine
> Bytes von der Disc und keine Disc-Images. Alles, was vom Spiel stammt, liest `a2t` aus
> deiner **eigenen, legal erworbenen Disc**, und es bleibt auf deinem Rechner (`work/` ist
> gitignored). Beiträge, die Spieldaten enthalten, werden nicht angenommen.
>
> **No game data.** This repository and its releases contain **no Xenosaga data**: no
> original text, graphics, sound, program files, disc bytes or disc images. Everything that
> comes from the game is read from **your own, legally obtained disc** and stays on your
> machine. Contributions that contain game data are not accepted.

Fan-Übersetzungen der Xenosaga-Trilogie, erstes Projekt: **Episode I → Deutsch**.
Gebaut und geprüft wird mit [agent2translate](https://github.com/Piktrip/agent2translate) (`a2t`), gespielt mit
den PC-Ports ([xenosaga-trilogy-port](https://github.com/xenosagaport/xenosaga-trilogy-port)).

## Spielen

Das aktuelle Sprachpaket liegt unter [Releases](https://github.com/Piktrip/xenosaga-translations/releases).
ZIP entpacken, den Ordner `ep1-de` nach `~/.local/share/xenosaga-pc/lang/` legen (oder in
einen Ordner `lang/` neben dem AppImage) und im Launcher bei Episode I „Deutsch“ wählen.
Der Launcher baut die deutschen Dateien einmal aus deiner Disc. Dafür braucht es Launcher
und Port mit Sprachpaket-Unterstützung (noch nicht gemerged:
[trilogy-port#9](https://github.com/xenosagaport/xenosaga-trilogy-port/pull/9),
[ep1-port#1](https://github.com/xenosagaport/xenosaga-ep1-port/pull/1)).

Wie das ohne Spieldaten geht: Jede Übersetzungszeile hat nur ID, Übersetzung, Status und einen kurzen Hash des
Originals (damit `a2t` merkt, wenn sich die Quelle ändert). Den Originaltext liest `a2t`
aus deiner eigenen Disc.

## Aufbau

```
a2t.json              Projekt: Spiele, Sprachen, Font-Patches
glossary.json         gemeinsames Glossar für alle Episoden
style/de.md           Styleguide Deutsch (Anrede, Typografie, offene Entscheidungen)
research/             Story, Ton, Figurenstimmen, Terminologie
glyphs/               selbst gezeichnete Zeichen, die der Original-Font nicht hat (ß)
translations/de/ep1/  die Übersetzungen, eine JSON-Datei pro Skriptdatei
a2t.local.json        nur lokal (gitignored): Pfade zu deinen Disc-Images
work/                 aus deiner Disc erzeugt (gitignored, nie teilen): Katalog, Batches, Packs
```

## Einrichten

agent2translate liegt neben diesem Repo:

```bash
git clone https://github.com/Piktrip/agent2translate ../agent2translate
cp a2t.local.example.json a2t.local.json   # Pfade zu deinem Disc-Image eintragen
../agent2translate/bin/a2t extract ep1
../agent2translate/bin/a2t status
```

`a2t` findet das Projekt über die `a2t.json` im aktuellen Ordner.

## Übersetzen

Die Anleitung für Menschen und Agenten steht in `../agent2translate/AGENTS.md`, der
Styleguide in `style/de.md`. Mehrere Leute oder Agenten können gleichzeitig an
**verschiedenen Dateien** arbeiten (`--file`), weil jede Skriptdatei ihre eigene
Übersetzungsdatei hat.

## Sprachpaket bauen

```bash
../agent2translate/bin/a2t pack --game ep1 --lang de     # -> work/packs/ep1-de
```

Das Pack braucht deine Disc, weil die Patches aus den Originaldateien berechnet werden.
Es enthält trotzdem keine Spieldaten: `a2t pack` verweigert Patches, die Originalbytes
mitschleppen. Fertige Packs kommen als ZIP an die Releases dieses Repos, eines pro
Episode und Sprache. Spieler legen den Ordner nach `~/.local/share/xenosaga-pc/lang/`
oder in einen Ordner `lang/` neben dem AppImage, der Launcher bietet die Sprache dann an.

## Eine neue Sprache

Kein Code nötig: Sprache in `a2t.json` eintragen, `style/<code>.md` schreiben,
Glossar-Ziele ergänzen, übersetzen, `a2t pack --lang <code>`.

## Lizenz / License

Die Übersetzungen, das Glossar, der Styleguide, die Recherche-Notizen und die selbst
gezeichneten Zeichen stehen unter **Creative Commons Namensnennung – Weitergabe unter
gleichen Bedingungen 4.0** (`CC-BY-SA-4.0`, siehe `LICENSE`): Du darfst sie nutzen, teilen und
verändern, wenn du die Urheber nennst (siehe `a2t.json`, `authors`) und deine veränderte
Fassung unter derselben Lizenz weitergibst. Das gilt auch für die Sprachpakete.

Die Lizenz deckt nur, was dieses Projekt selbst geschaffen hat. Xenosaga, der Originaltext und
die Marken gehören ihren Rechteinhabern; dies ist eine inoffizielle Fan-Übersetzung ohne
Verbindung zu ihnen.

The translations, glossary, style guide, research notes and the project's own glyphs are
licensed under **CC BY-SA 4.0** (see `LICENSE`), the language packs too. This covers only what
this project made. Xenosaga, its original text and its trademarks belong to their owners; this
is an unofficial fan translation not affiliated with them.
