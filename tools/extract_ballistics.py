#!/usr/bin/env python3
"""Extract main-gun shell bulletType/speed for vehicles from a War Thunder datamine.

Source: https://github.com/gszabi99/War-Thunder-Datamine (blk files unpacked to JSON .blkx).
The script reads files from a local clone; with a --filter=blob:none clone it
fetches only the needed blobs via `git checkout`.

Usage:
    python3 extract_ballistics.py --datamine /tmp/wtdm ussr_t_55a us_m60a1 ...

Output: Markdown table rows: vehicle | weapon file | shell block | bulletName | bulletType | speed
Values are copied verbatim from game data; nothing is computed or rounded.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

TANKMODELS_DIR = "aces.vromfs.bin_u/gamedata/units/tankmodels"
WEAPONS_ROOT = "aces.vromfs.bin_u"
PRIMARY_TRIGGER = "gunner0"
GIT_TIMEOUT_S = 120


def ensure_file(repo: Path, rel: str) -> Path:
    path = repo / rel
    if not path.exists():
        subprocess.run(["git", "-C", str(repo), "checkout", "HEAD", "--", rel],
                       check=True, capture_output=True, timeout=GIT_TIMEOUT_S)
    return path


def as_list(node):
    if node is None:
        return []
    return node if isinstance(node, list) else [node]


def primary_weapon_blk(model: dict) -> str | None:
    for weapon in as_list(model.get("commonWeapons", {}).get("Weapon")):
        if weapon.get("trigger") == PRIMARY_TRIGGER and "blk" in weapon:
            return weapon["blk"]
    return None


def weapon_rel_path(blk: str) -> str:
    # "gameData/Weapons/groundModels_weapons/x.blk" -> datamine lowercase .blkx path
    return f"{WEAPONS_ROOT}/{blk.lower()}x"


def iter_shells(weapon: dict):
    """Yield (block_name, bullet_dict) for every shell; skips sabot sub-blocks."""
    for key, value in weapon.items():
        if key == "bullet":
            for bullet in as_list(value):
                yield "<default>", bullet
        elif isinstance(value, dict) and "bullet" in value:
            for bullet in as_list(value["bullet"]):
                yield key, bullet


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--datamine", required=True, type=Path)
    parser.add_argument("vehicles", nargs="+")
    args = parser.parse_args()

    commit = subprocess.run(["git", "-C", str(args.datamine), "log", "-1", "--format=%h %cs"],
                            capture_output=True, text=True, timeout=GIT_TIMEOUT_S).stdout.strip()
    print(f"<!-- datamine commit: {commit} -->")
    print("| Vehicle | Weapon file | Shell block | bulletName | bulletType | speed (m/s) |")
    print("|---|---|---|---|---|---|")
    for vehicle in args.vehicles:
        try:
            model = json.loads(ensure_file(args.datamine, f"{TANKMODELS_DIR}/{vehicle}.blkx").read_text())
        except (subprocess.CalledProcessError, FileNotFoundError):
            print(f"| {vehicle} | NOT FOUND | | | | |")
            continue
        blk = primary_weapon_blk(model)
        if not blk:
            print(f"| {vehicle} | no {PRIMARY_TRIGGER} weapon | | | | |")
            continue
        weapon = json.loads(ensure_file(args.datamine, weapon_rel_path(blk)).read_text())
        seen = set()
        for block, bullet in iter_shells(weapon):
            row = (bullet.get("bulletName"), bullet.get("bulletType"), bullet.get("speed"))
            if row in seen:
                continue
            seen.add(row)
            print(f"| {vehicle} | {Path(blk).name} | {block} | {row[0]} | `{row[1]}` | {row[2]} |")
    return 0


if __name__ == "__main__":
    sys.exit(main())
