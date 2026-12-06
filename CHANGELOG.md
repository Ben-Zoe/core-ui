# Änderungen

## 0.1.0 – 2026-12-06

Erste Version, herausgelöst aus dem Design von Inklang.

### Neu
- **Variablen statt fester Werte:** Alle Bausteine lesen nur `--ui-*`-Variablen. Ein Theme ist eine einzelne CSS-Datei mit diesen Werten.
- **Themes:** *Papier* (Standard, flach wie E-Ink), *Modern* (Glaskarten, Pillen, Akzentfarben, Leuchten im Hintergrund) und *Salbei* als Beispiel und Vorlage für eigene Themes.
- **Hell, Dunkel, automatisch:** über `data-scheme`, Farben je Theme in einer Zeile mit `light-dark()`.
- **Bausteine:** Seitenrahmen, Karten, Knöpfe, Icon-Knöpfe, Segmentschalter, Chips, Eingabefelder, Einstellungszeilen, Schalter, Regler, Navigation (Handy unten, Desktop oben), Hinweise, Abzeichen, Tags, Kennzahl-Kacheln, große Kennzahl, Listen, Fortschritt, Balken, Tabellen, Diagramm-Stil, Legenden.
- **JavaScript `CoreUI`:** Theme setzen und merken (ohne Aufblitzen), Navigation aus einer Liste, Toast, Tooltip, Sperrbildschirm mit Schrittliste, glatte Diagrammkurve, Icons, DOM-Helfer, Füllstand für Regler.
- **Styleguide** unter `styleguide/index.html` mit Umschalter für Theme und Hell/Dunkel.
- **Kaskaden-Ebene:** `dist/core-ui.css` liegt in `@layer core-ui`, damit Styles der App immer Vorrang haben.
- **Build ohne Abhängigkeiten:** `python3 tools/build.py` baut `dist/` und prüft, dass jede benutzte Variable definiert ist.
