#!/usr/bin/env python3
"""Baut dist/core-ui.css (alle Tokens, Grundlage, Bausteine, mitgelieferte Themes) und dist/core-ui.js.
Keine Abhängigkeiten: python3 tools/build.py"""
import json, pathlib, re, shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
VERSION = json.loads((ROOT / "package.json").read_text())["version"]
ORDER = ["themes/papier.css", "themes/modern.css", "src/base.css",
         "src/components/layout.css", "src/components/controls.css", "src/components/form.css",
         "src/components/nav.css", "src/components/feedback.css", "src/components/data.css"]

def main():
    out = [f"/*! core-ui {VERSION} · Tokens, Bausteine, Themes Papier + Modern · gebaut aus src/ und themes/ */"]
    for rel in ORDER:
        out.append(f"\n/* ===== {rel} ===== */\n" + (ROOT / rel).read_text().strip() + "\n")
    # Alles in einer Kaskaden-Ebene: Styles der eigenen App gewinnen immer, egal wie spezifisch
    css = out[0] + "\n@layer core-ui {\n" + "\n".join(out[1:]) + "\n} /* @layer core-ui */\n"
    (ROOT / "dist").mkdir(exist_ok=True)
    (ROOT / "dist/core-ui.css").write_text(css)
    js = (ROOT / "js/core-ui.js").read_text()
    js = re.sub(r'version: "[^"]+"', f'version: "{VERSION}"', js)
    (ROOT / "js/core-ui.js").write_text(js)
    shutil.copyfile(ROOT / "js/core-ui.js", ROOT / "dist/core-ui.js")
    # einfache Prüfung: jede benutzte --ui-Variable muss im Standard-Theme definiert sein
    used = set(re.findall(r"var\((--ui-[a-z0-9-]+)", css))
    defined = set(re.findall(r"(--ui-[a-z0-9-]+)\s*:", (ROOT / "themes/papier.css").read_text()))
    optional = {"--ui-gutter", "--ui-maxw", "--ui-col", "--ui-tile-gap", "--ui-shadow-lc"}
    missing = sorted(used - defined - optional)
    print(f"dist/core-ui.css {len(css) // 1024} KB, dist/core-ui.js {len(js) // 1024} KB")
    if missing:
        raise SystemExit("Im Theme Papier fehlen: " + ", ".join(missing))

if __name__ == "__main__":
    main()
