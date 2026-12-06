# Core-UI

Ein kleines Design-Paket für eigene Web-Apps: Farben, Schrift, Karten, Knöpfe, Navigation, Formulare, Diagramm-Stil und austauschbare Themes. Ursprünglich das Design von [Inklang](https://github.com/Ben-Zoe/spotify-eink), jetzt eigenständig nutzbar.

- **Keine Abhängigkeiten, kein Build nötig:** eine CSS-Datei, optional eine JS-Datei
- **Themes zum Tauschen:** *Papier* (flach wie E-Ink), *Modern* (Glas, Pillen, Akzentfarben), dazu das Beispiel *Salbei* als Vorlage für eigene
- **Hell, Dunkel oder automatisch** wie das Gerät, bei jedem Theme
- **Barrierearm:** Atkinson Hyperlegible, sichtbarer Fokus, `prefers-reduced-motion` wird beachtet

![Styleguide](docs/styleguide-modern-dark.png)

| Papier | Salbei | Handy |
|---|---|---|
| ![Papier hell](docs/styleguide-papier-light.png) | ![Salbei hell](docs/styleguide-salbei-light.png) | ![Modern dunkel am Handy](docs/styleguide-mobile.png) |

## Schnellstart

```html
<!DOCTYPE html>
<html lang="de" data-theme="modern" data-scheme="auto">
<head>
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible+Next:wght@400;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="core-ui/dist/core-ui.css">
  <script src="core-ui/dist/core-ui.js"></script>  <!-- optional, im <head> ohne defer: kein Aufblitzen beim Theme -->
</head>
<body>
  <nav class="tabs" id="nav"></nav>
  <main class="wrap">
    <h1 class="page-title">Hallo</h1>
    <section class="card">
      <h2>Einstellungen</h2>
      <div class="row"><label for="a">Automatisch<small>jede Nacht</small></label><input id="a" type="checkbox" class="switch"></div>
      <div class="actions"><button class="btn">Speichern</button><button class="btn secondary">Abbrechen</button></div>
    </section>
  </main>
</body>
</html>
```

Den **Styleguide** mit allen Bausteinen öffnest du direkt im Browser: `styleguide/index.html`. Oben lassen sich Theme und Hell/Dunkel umschalten.

Einbinden in ein Projekt: Repo als Ordner kopieren, als Git-Submodul einhängen oder nur `dist/` übernehmen.

**Eigene Styles gewinnen immer:** `core-ui.css` liegt komplett in der Kaskaden-Ebene `@layer core-ui`. Jede Regel deiner App (ohne Ebene) überschreibt core-ui, egal wie spezifisch. Nutzt deine App einen Klassennamen von core-ui mit anderer Bedeutung (z. B. `.card`), nimmst du die Vorgaben so zurück: `:where(.card) { all: revert; }`.

## Theme wählen

| Attribut am `<html>` | Werte |
|---|---|
| `data-theme` | `papier` (Standard, auch ohne Attribut), `modern`, oder ein eigenes |
| `data-scheme` | `auto` (wie das Gerät), `light`, `dark` |

Mit JavaScript: `CoreUI.theme.set({theme: "modern", scheme: "dark"})`. Die Wahl wird im Browser gespeichert und beim nächsten Laden sofort angewendet. Setzt der Server die Attribute schon, gilt seine Vorgabe.

## Eigenes Theme

Ein Theme ist **nur eine CSS-Datei mit Variablen**. Alle Bausteine lesen ausschließlich diese Variablen, nichts ist fest eingebaut. Was ein Theme nicht setzt, kommt von *Papier*.

```css
/* mein-theme.css – nach core-ui.css einbinden */
:root[data-theme="mein-theme"] {
  --ui-bg:     light-dark(#FFF8F0, #1A1410);   /* hell, dunkel */
  --ui-fg:     light-dark(#2A1E14, #F3E9DE);
  --ui-accent: #E0653A;
  --ui-radius: 14px;
  --ui-pill:   999px;                           /* runde Knöpfe */
}
```

Am schnellsten geht es mit [`themes/salbei.css`](themes/salbei.css) als Vorlage: kopieren, umbenennen, Werte ändern. Braucht ein Theme etwas, das sich nicht über Variablen ausdrücken lässt (z. B. das Leuchten im Hintergrund von *Modern*), darf es eigene Regeln mit `:root[data-theme="…"]` davor enthalten.

### Die wichtigsten Variablen

| Gruppe | Variablen |
|---|---|
| Farben | `--ui-bg`, `--ui-fg`, `--ui-fg-soft`, `--ui-on-fg` (Text auf gefüllten Knöpfen), `--ui-line`, `--ui-track`, `--ui-grid` |
| Akzente & Status | `--ui-accent`, `--ui-accent-2`, `--ui-accent-3`, `--ui-danger`, `--ui-warn`, `--ui-ok`, `--ui-focus` |
| Diagramme | `--ui-c1`, `--ui-c2` |
| Flächen | `--ui-surface`, `--ui-surface-line`, `--ui-field`, `--ui-hover`, `--ui-shadow-c`, `--ui-glow1..3` |
| Form | `--ui-font`, `--ui-radius`, `--ui-radius-s`, `--ui-pill`, `--ui-bw` (Rahmenstärke), `--ui-blur`, `--ui-shadow`, `--ui-shadow-l` |
| Bausteine | `--ui-card-*`, `--ui-seg-*`, `--ui-sw-*` (Schalter), `--ui-range-*`, `--ui-nav-*`, `--ui-tile-*`, `--ui-progress-*`, `--ui-bar-fill`, `--ui-btn2-bg`, `--ui-input-bg`, `--ui-ctl-line`, `--ui-notice-edge` |
| Seite (optional) | `--ui-gutter`, `--ui-maxw`, `--ui-col` |

Die vollständige Liste mit Erklärungen steht in [`themes/papier.css`](themes/papier.css).

> **Browser:** Hell/Dunkel nutzt die CSS-Funktion `light-dark()`. Sie funktioniert in aktuellen Browsern (Chrome/Edge 123+, Safari 17.5+, Firefox 120+).

## Bausteine

| Klasse | Wofür |
|---|---|
| `.wrap`, `.page-title`, `.lede`, `.hint`, `.grid` | Seitenrahmen, Titel, Einleitung, Raster aus Karten |
| `.card`, `.card-head` | Abschnitt: in *Papier* mit Linie oben, in *Modern* als Glaskarte |
| `.btn` (+ `.secondary`, `.accent`, `.danger`, `.small`), `.actions`, `.icon-btn` (+ `.filled`), `.link-btn` | Knöpfe |
| `.seg` (+ `.small`) mit `<button aria-pressed>` oder `<a aria-current="page">` | Segmentschalter, Unterseiten-Umschalter |
| `.chips` mit `<button aria-pressed>` | Filter |
| `.field`, `.row`, `.switch`, `input[type=range]`, Eingabefelder | Formulare und Einstellungszeilen |
| `.tabs` | Navigation: am Handy unten, am Desktop oben; `.end` schiebt einen Eintrag nach rechts |
| `.notice` (+ `.warn`, `.ok`, `.info`), `.badge` (+ `.dot`), `.tag` (+ `.accent`) | Hinweise und Markierungen |
| `.tiles` / `.tile` mit `.v`, `.l`, `.s` | Kennzahl-Kacheln |
| `.hero` mit `.big`, `.unit` | große Zahl |
| `.list` mit `.art`, `.t` | Listen mit Bild, Titel und Untertitel |
| `.progress`, `.bars`, `.table` | Fortschritt, Balken, Tabellen |
| `.chart`, `.legend` | SVG-Diagramme und Legenden |
| `.muted`, `.tnum`, `.sr`, `.stack`, `.cluster` | Hilfsklassen |

Wie jeder Baustein im HTML aussieht, zeigt der Quelltext von [`styleguide/index.html`](styleguide/index.html).

## JavaScript (`CoreUI`)

| Funktion | Wofür |
|---|---|
| `CoreUI.theme.get()`, `.set({theme, scheme}, {persist})`, `.resolved()`, `.onChange(fn)` | Theme lesen und setzen; `resolved()` liefert `light` oder `dark` nach Auflösung von `auto` |
| `CoreUI.nav(element, [{href, label, icon, badge, end}], {current})` | Navigation aus einer Liste bauen |
| `CoreUI.toast(text, ms)` | kurze Meldung unten |
| `CoreUI.tip.show(anker, box => …, event)`, `.row(box, farbe, wert, text)`, `.hide()` | Tooltip, z. B. für Diagramme |
| `CoreUI.busy.show({title, text, steps, current, hint})`, `.update(…)`, `.done(text)`, `.hide()` | Sperrbildschirm für lange Vorgänge mit Schrittliste |
| `CoreUI.smooth(punkte, yMax)` | glatte, monotone Kurve als SVG-Pfad (keine Überschwinger) |
| `CoreUI.icon(name)`, `CoreUI.icons` | Strich-Icons: home, search, star, clock, chart, layout, screen, person, gear, sun, moon, check, plus, x |
| `CoreUI.el(tag, klasse, text)`, `CoreUI.sv(tag, attribute)` | kleine DOM-Helfer |
| `CoreUI.css("--ui-c1")` | Wert einer Variable; Farben kommen als fertige Farbe zurück (für SVG und Canvas), auch wenn das Theme `light-dark()` nutzt |

Regler (`input[type=range]`) zeigen ihren Füllstand automatisch, sobald `core-ui.js` geladen ist.

## Entwickeln

```
src/            Grundlage und Bausteine (nutzen nur Variablen)
themes/         papier.css (Standard, alle Variablen), modern.css, salbei.css (Beispiel/Vorlage)
js/core-ui.js   Helfer
dist/           gebaute Dateien zum Einbinden
styleguide/     Übersichtsseite
tools/build.py  baut dist/ und prüft, dass jede benutzte Variable in Papier definiert ist
```

Nach Änderungen: `python3 tools/build.py` (nur Python 3, keine Pakete).

## Mitwirkende

- **Ben** ([@Ben-Zoe](https://github.com/Ben-Zoe)): Idee, Gestaltung, Inklang
- **Claude** (Anthropic): Umsetzung und Aufteilung in ein eigenständiges Paket

Änderungen: siehe [CHANGELOG.md](CHANGELOG.md).
