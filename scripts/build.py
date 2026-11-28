#!/usr/bin/env python3
"""Render templates/GAMES.md with community integrations from assets/community.json.

Usage: python3 scripts/build.py [output_path]   (default: dist/GAMES.md)
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "assets" / "community.json"
TEMPLATE = ROOT / "templates" / "GAMES.md"
PLACEHOLDER = "{{COMMUNITY_INTEGRATIONS}}"
LINK_FIELDS = ("download", "source", "media", "authors")


def fail(msg):
    sys.exit(f"error: {msg}")


def cell(text):
    return text.replace("|", "\\|").replace("\n", " ").strip()


def links(items):
    if not items:
        return "-"
    return ", ".join(f"[{cell(i['name'])}]({i['url']})" for i in items)


def validate(mods):
    if not isinstance(mods, list):
        fail("community.json must be a JSON array")
    for n, mod in enumerate(mods):
        where = f"entry #{n} ({mod.get('game', '?')})"
        if not isinstance(mod.get("game"), str) or not mod["game"].strip():
            fail(f"{where}: 'game' must be a non-empty string")
        for field in LINK_FIELDS:
            items = mod.get(field)
            if not isinstance(items, list):
                fail(f"{where}: '{field}' must be an array")
            for item in items:
                if not (isinstance(item, dict)
                        and isinstance(item.get("name"), str) and item["name"].strip()
                        and isinstance(item.get("url"), str) and item["url"].startswith("https://")):
                    fail(f"{where}: every '{field}' item needs a 'name' and an https 'url'")
        if not mod["authors"]:
            fail(f"{where}: at least one author is required")


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "dist" / "GAMES.md"
    mods = json.loads(DATA.read_text(encoding="utf-8"))
    validate(mods)

    template = TEMPLATE.read_text(encoding="utf-8")
    if template.count(PLACEHOLDER) != 1:
        fail(f"template must contain {PLACEHOLDER} exactly once")

    rows = "\n".join(
        f"| {cell(m['game'])} | {links(m['download'])} | {links(m['source'])} "
        f"| {links(m['media'])} | {links(m['authors'])} |"
        for m in mods
    )
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(template.replace(PLACEHOLDER, rows), encoding="utf-8")
    print(f"wrote {out} ({len(mods)} community integrations)")


if __name__ == "__main__":
    main()
