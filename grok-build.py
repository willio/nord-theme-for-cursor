#!/usr/bin/env python3
"""Install or remove the Nord theme in Grok Build's macOS profile."""
import argparse
import json
from pathlib import Path
import subprocess
from tempfile import NamedTemporaryFile

CHANGES = {
    "theme": "user:Nord for Grok Build",
    "darkTheme": "user:Nord for Grok Build",
    "syncThemeWithIde": False,
    "followSystemColorScheme": False,
}


def read(path):
    return json.loads(path.read_text())


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as tmp:
        json.dump(data, tmp, indent=2)
        tmp.write("\n")
    Path(tmp.name).replace(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["install", "uninstall"])
    args = parser.parse_args()
    if subprocess.run(["pgrep", "-xq", "Cursor"]).returncode != 1:
        parser.exit(1, "Fully quit Grok Build (Cmd+Q) and try again.\n")

    root = Path.home() / "Library/Application Support/Cursor/molten"
    prefs_path = root / "prefs.json"
    theme_path = root / "themes/Nord for Grok Build.json"
    receipt = root / "nord-for-grok-build-backup.json"
    prefs = read(prefs_path)
    if args.action == "install":
        if theme_path.exists() and not receipt.exists():
            parser.exit(1, "A theme already uses the Nord for Grok Build filename.\n")
        palette = read(Path(__file__).with_name("glass-theme.json"))
        theme = {"name": "Nord", "type": "dark",
                 "cursorCore": palette["themes"]["nord"]["definition"]}
        if not receipt.exists():
            write(receipt, {key: prefs[key] for key in CHANGES if key in prefs})
        write(theme_path, theme)
        prefs.update(CHANGES)
        write(prefs_path, prefs)
        print("Installed. Reopen Grok Build and check Settings → Appearance.")
        return

    if not receipt.exists():
        parser.exit(1, "No installation backup found.\n")
    previous = read(receipt)
    for key, installed in CHANGES.items():
        if prefs.get(key) != installed:
            continue
        if key in previous:
            prefs[key] = previous[key]
        else:
            prefs.pop(key, None)
    write(prefs_path, prefs)
    theme_path.unlink(missing_ok=True)
    receipt.unlink()
    print("Uninstalled. Your previous theme preferences were restored.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        raise SystemExit(str(exc)) from exc
