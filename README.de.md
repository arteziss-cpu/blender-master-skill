# Blender Master Skill

[English](README.md) · [Русский](README.ru.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md)

**3D-Modelle in Blender mit Codex oder Claude Code erstellen und überarbeiten.**

Blender Master Skill verbindet referenzbasierte Modellierung, Fachanleitungen und Python-Werkzeuge. Der Ablauf umfasst Geometrie, Materialien, kleine Details, Sichtprüfung und GLB-Export. Blender und optionale Generatoren werden separat installiert.

## Zwei Arbeitsweisen

**Direkt in Blender.** Der Agent erstellt das Modell anhand der Referenzen mit Netzen, Kurven, Sculpting und prozeduralen Details.

**TRELLIS + Blender.** Ein externer Generator liefert eine 3D-Grundform. Der Agent erhält brauchbare Formen und überarbeitet Geometrie, Oberflächen und Details in Blender. TRELLIS ist optional; Laufzeit und Modellgewichte sind nicht enthalten.

## Geprüfte Beispiele und 360°-Ansichten

![Native Blender / TRELLIS + Blender](docs/media/reviewed/all_six_360.gif)

Von links nach rechts: Originalreferenz, direkt in Blender erstelltes Modell, TRELLIS + Blender. Die Animationen zeigen 48 echte Kamerapositionen um den erneut importierten GLB. Der Urheber hat die Sammlung angesehen und zur Veröffentlichung freigegeben.

### Truhe

![Truhe: reference / Native Blender / TRELLIS + Blender](docs/media/reviewed/chest_comparison.png)

[360°-Ansicht öffnen](docs/media/reviewed/chest_comparison_360.gif) · [Modelle herunterladen](docs/downloads.md#chest)

### Fass

![Fass: reference / Native Blender / TRELLIS + Blender](docs/media/reviewed/barrel_comparison.png)

[360°-Ansicht öffnen](docs/media/reviewed/barrel_comparison_360.gif) · [Modelle herunterladen](docs/downloads.md#barrel)

### Kristall

![Kristall: reference / Native Blender / TRELLIS + Blender](docs/media/reviewed/crystal_comparison.png)

[360°-Ansicht öffnen](docs/media/reviewed/crystal_comparison_360.gif) · [Modelle herunterladen](docs/downloads.md#crystal)

### Drache Rubin

![Drache Rubin: reference / Native Blender / TRELLIS + Blender](docs/media/reviewed/rubin_comparison.png)

[360°-Ansicht öffnen](docs/media/reviewed/rubin_comparison_360.gif) · [Modelle herunterladen](docs/downloads.md#rubin)

### Cyber Hero

![Cyber Hero: reference / Native Blender / TRELLIS + Blender](docs/media/reviewed/cyber_hero_comparison.png)

[360°-Ansicht öffnen](docs/media/reviewed/cyber_hero_comparison_360.gif) · [Modelle herunterladen](docs/downloads.md#cyber-hero)

### Cyber Shadow

![Cyber Shadow: reference / Native Blender / TRELLIS + Blender](docs/media/reviewed/cyber_shadow_comparison.png)

[360°-Ansicht öffnen](docs/media/reviewed/cyber_shadow_comparison_360.gif) · [Modelle herunterladen](docs/downloads.md#cyber-shadow)

## Details und Grenzen

Version 1.4.5 erfasst kleine Details vor dem Blockout: Abdeckung, Größe, Dichte, Richtung, Umsetzung und Nachweis nach dem Export. Symmetrische Teile erhalten eine ausdrücklich festgelegte Spiegelebene. Gewollt asymmetrische Schwänze und Posen bleiben erhalten.

Die Beispiele sind statische Prototypen. Rubins Gesicht und Schuppen, einige Texturen, das Moos und Unebenheiten generierter Flächen weichen noch von den Referenzen ab. Technische Prüfungen belegen weder perfekte Ähnlichkeit noch Produktionsreife. Rigging, LODs, Kollisionen und Godot-Laufzeittests sind nicht enthalten.

## Einrichtung

Für Codex den vollständigen Ordner unter `.agents/skills/blender-master` installieren und `$blender-master` aufrufen. Für Claude Code `.claude/skills/blender-master` im Projekt oder `~/.claude/skills/blender-master` verwenden und `/blender-master` aufrufen. Blender-Pfad, Referenzen und Ausgabeordner angeben.

Die Beispiele wurden mit Codex und Blender CLI ausgeführt. Die Claude-Code-Anleitung beschreibt die Einrichtung und ist kein durchgeführter End-to-End-Test dieses Clients. Ausführliche technische Anleitungen sind auf Englisch verfügbar.

[Codex](docs/installation.md) · [Claude Code](docs/claude-code.md) · [Workflow](docs/workflow.md) · [Downloads](docs/downloads.md)

Code und Dokumentation stehen unter MIT. Für Illustrationen, Renderings und Beispielmodelle gelten die gesonderten Rechte des Urhebers; die Veröffentlichung macht sie nicht automatisch zu MIT-Assets.

[License](LICENSE) · [Media rights](THIRD_PARTY_NOTICES.md)
