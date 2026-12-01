#!/usr/bin/env python3
"""Regenerate the game tables in README.md and PPSSPP/GAME_LIST.md from PPSSPP/*.ini.

Test results live in tools/tested.json: {"ULUS10121": {"status": "ok", "note": "..."}}
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHEATS = ROOT / "PPSSPP"
RATIOS = ("5:3", "3:2", "4:3", "8:7")
BEGIN, END = "<!-- games:begin -->", "<!-- games:end -->"


def load():
    games = []
    for path in sorted(CHEATS.glob("*.ini")):
        text = path.read_text(encoding="utf-8", errors="replace")
        name = re.search(r"(?m)^_G\s+(.+?)\s*$", text)
        labels = re.findall(r"(?m)^_C[01]\s+(.+?)\s*$", text)
        have = [r for r in RATIOS if any(re.search(r"(?<!\d)" + r + r"(?!\d)", x) for x in labels)]
        games.append((name.group(1) if name else path.stem, path.stem, have))
    return sorted(games, key=lambda g: (g[0].lower(), g[1]))


def table(games, tested, prefix):
    out = [f"Total games: **{len(games)}**", "",
           "| Game | Game ID | " + " | ".join(RATIOS) + " | Tested | Notes |",
           "|---|---|" + ":-:|" * len(RATIOS) + ":-:|---|"]
    for name, gid, have in games:
        t = tested.get(gid, {})
        marks = " | ".join("✅" if r in have else "—" for r in RATIOS)
        ok = {"ok": "✅", "partial": "⚠️"}.get(t.get("status"), "")
        out.append(f"| {name.replace('|', '/')} | [`{gid}`]({prefix}{gid}.ini) | {marks} | {ok} | {t.get('note', '')} |")
    return "\n".join(out)


def main():
    games = load()
    tested = json.loads((ROOT / "tools" / "tested.json").read_text(encoding="utf-8"))
    for path, prefix in ((ROOT / "README.md", "PPSSPP/"), (CHEATS / "GAME_LIST.md", "")):
        text = path.read_text(encoding="utf-8")
        head, _, rest = text.partition(BEGIN)
        tail = rest.partition(END)[2]
        path.write_text(head + BEGIN + "\n" + table(games, tested, prefix) + "\n" + END + tail, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
