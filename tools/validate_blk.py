#!/usr/bin/env python3
"""Static validator for War Thunder user sight .blk files.

Independent from the generator: re-parses the text and checks it against a
schema of parameters whose existence is confirmed by
  A = official wiki https://wiki.warthunder.ru/cdk/creation_sight
  B = stock game sights (aces.vromfs.bin_u/config/tanksights.blk, datamine)
Unknown parameters, wrong types, wrong value counts, decimal commas and
missing explicit `move` on aim elements are reported.

This proves syntax/schema conformance ONLY. It does not prove the game renders
the sight as intended - that requires the in-game tests in docs/TEST_PLAN.md.

Usage: python3 tools/validate_blk.py sights/*.blk [--allow-tier-b]
Exit code 0 = no errors.
"""
import argparse
import re
import sys
from pathlib import Path

VALUE_COUNT = {"t": 1, "r": 1, "i": 1, "b": 1, "p2": 2, "p3": 3, "p4": 4, "c": 4}
BOOL_WORDS = {"yes", "no", "on", "off", "true", "false", "1", "0"}

ROOT = {
    "thousandth": ("t", "A"), "crosshairHorVertSize": ("p2", "A"),
    "rangefinderProgressBarColor1": ("c", "A"), "rangefinderProgressBarColor2": ("c", "A"),
    "rangefinderTextScale": ("r", "A"), "rangefinderVerticalOffset": ("r", "A"),
    "rangefinderHorizontalOffset": ("r", "A"), "fontSizeMult": ("r", "A"),
    "lineSizeMult": ("r", "A"), "drawCentralLineVert": ("b", "A"),
    "drawCentralLineHorz": ("b", "A"), "crosshairColor": ("c", "A"),
    "crosshairLightColor": ("c", "A"), "crosshairDistHorSizeMain": ("p2", "A"),
    "crosshairDistHorSizeAdditional": ("p2", "A"), "distanceCorrectionPos": ("p2", "A"),
    "drawDistanceCorrection": ("b", "A"),
    "radialCenter": ("p2", "A"), "radialAngle": ("r", "A"),
    "radialMoveSpeed": ("r", "A"), "moveRadial": ("b", "A"),
    # tier B: present at sight top level in stock sights, not described on the wiki
    "distancePos": ("p2", "B"), "drawAdditionalLines": ("b", "B"),
    "applyCorrectionToGun": ("b", "B"), "crosshairNvColor": ("c", "B"),
    "crosshairThermalColor": ("c", "B"), "rangefinderUseThousandth": ("b", "B"),
    "drawSightMask": ("b", "B"), "useSmoothEdge": ("b", "B"),
    "detectAllyTextScale": ("r", "B"), "detectAllyOffset": ("p2", "B"),
    "textPos": ("p2", "B"), "textAlign": ("i", "B"), "textShift": ("r", "B"),
}
BULLET = {
    "bulletType": ("t", "A"), "speed": ("r", "A"), "drawAdditionalLines": ("b", "A"),
    "drawDistanceCorrection": ("b", "A"), "distanceCorrectionPos": ("p2", "A"),
    "drawUpward": ("b", "A"), "distancePos": ("p2", "A"), "textAlign": ("i", "A"),
    "textPos": ("p2", "A"), "textShift": ("r", "A"),
    "crosshairDistHorSizeMain": ("p2", "A"), "crosshairDistHorSizeAdditional": ("p2", "A"),
    "triggerGroup": ("t", "A"), "radial": ("b", "A"), "circleMode": ("b", "A"),
    "move": ("b", "A"), "radialStretch": ("r", "A"), "radialAngle": ("r", "A"),
    "radialRadius": ("p2", "A"),
}
ELEMENT = {
    "line": {"line": ("p4", "A"), "move": ("b", "A"), "thousandth": ("b", "A"),
             "moveRadial": ("b", "B"), "radialCenter": ("p2", "B"),
             "radialMoveSpeed": ("r", "B"), "radialAngle": ("r", "A"), "size": ("r", "B")},
    "text": {"text": ("t", "A"), "align": ("i", "A"), "pos": ("p2", "A"), "move": ("b", "A"),
             "thousandth": ("b", "A"), "size": ("r", "A"), "highlight": ("b", "A")},
    "circle": {"segment": ("p2", "A"), "pos": ("p2", "A"), "diameter": ("r", "A"),
               "size": ("r", "A"), "move": ("b", "A"), "thousandth": ("b", "A")},
    "quad": {"tl": ("p2", "A"), "tr": ("p2", "A"), "br": ("p2", "A"), "bl": ("p2", "A"),
             "center": ("p2", "A"), "radialCenter": ("p2", "A"), "radialAngle": ("r", "A"),
             "radialMoveSpeed": ("r", "A"), "moveRadial": ("b", "A"), "thousandth": ("b", "A")},
}
CONTAINERS = {"drawLines": "line", "drawTexts": "text", "drawCircles": "circle", "drawQuads": "quad"}
MATCH_CLASSES = {"exp_tank", "exp_heavy_tank", "exp_tank_destroyer", "exp_SPAA", "exp_light_tank"}
REQUIRE_EXPLICIT_MOVE = {"line", "text", "circle"}
THOUSANDTH_VALUES = {"ussr", "nato", "real"}

TOKEN = re.compile(r'\s*(?:(//[^\n]*)|(/\*.*?\*/)|(\{)|(\})|(;)|'
                   r'([A-Za-z_][A-Za-z0-9_]*)\s*:\s*([a-z0-9]+)\s*=\s*("[^"\n]*"|[^;\n}]*)|'
                   r'([A-Za-z_][A-Za-z0-9_]*))', re.S)


class Report:
    def __init__(self, path):
        self.path, self.errors, self.warnings = path, [], []

    def err(self, line, msg):
        self.errors.append(f"{self.path}:{line}: ERROR {msg}")

    def warn(self, line, msg):
        self.warnings.append(f"{self.path}:{line}: WARN {msg}")


def parse(text: str, rep: Report):
    """Return tree: dict(name, params=[(name,type,raw,line)], children=[...], line)."""
    root = {"name": "<root>", "params": [], "children": [], "line": 0}
    stack, pos, pending = [root], 0, None
    while pos < len(text):
        m = TOKEN.match(text, pos)
        if not m or m.end() == pos:
            if text[pos:].strip() == "":
                break
            rep.err(text.count("\n", 0, pos) + 1, f"unparsable near {text[pos:pos+30]!r}")
            return root
        first = next(i for i in range(1, 10) if m.group(i) is not None)
        lineno = text.count("\n", 0, m.start(first)) + 1
        pos = m.end()
        if m.group(1) or m.group(2) or m.group(5):
            continue
        if m.group(9):
            if pending:
                rep.err(lineno, f"dangling identifier {pending[0]!r}")
            pending = (m.group(9), lineno)
        elif m.group(3):
            if not pending:
                rep.err(lineno, "'{' without block name")
                return root
            node = {"name": pending[0], "params": [], "children": [], "line": pending[1]}
            stack[-1]["children"].append(node)
            stack.append(node)
            pending = None
        elif m.group(4):
            if len(stack) == 1:
                rep.err(lineno, "unbalanced '}'")
                return root
            stack.pop()
        elif m.group(6):
            stack[-1]["params"].append((m.group(6), m.group(7), m.group(8).strip(), lineno))
    if len(stack) != 1:
        rep.err(stack[-1]["line"], f"block {stack[-1]['name']!r} not closed")
    return root


def check_value(rep, name, ptype, raw, line):
    if ptype not in VALUE_COUNT:
        rep.err(line, f"{name}: unknown type '{ptype}'")
        return None
    if ptype == "t":
        if not (raw.startswith('"') and raw.endswith('"')):
            rep.err(line, f"{name}: text must be quoted")
        return raw.strip('"')
    if ptype == "b":
        if raw.lower() not in BOOL_WORDS:
            rep.err(line, f"{name}: bad bool {raw!r}")
        return raw.lower() in ("yes", "on", "true", "1")
    parts = [p.strip() for p in raw.split(",")]
    if len(parts) != VALUE_COUNT[ptype]:
        rep.err(line, f"{name}:{ptype} expects {VALUE_COUNT[ptype]} values, got {len(parts)} "
                      f"({raw!r}) - decimal comma?")
        return None
    try:
        nums = [int(p) if ptype in ("i", "c") else float(p) for p in parts]
    except ValueError:
        rep.err(line, f"{name}:{ptype} non-numeric value {raw!r}")
        return None
    if ptype == "c" and any(not 0 <= v <= 255 for v in nums):
        rep.err(line, f"{name}: color component out of 0..255")
    return nums if len(nums) > 1 else nums[0]


def check_params(rep, node, schema, allow_b, ctx):
    seen = {}
    for name, ptype, raw, line in node["params"]:
        if name not in schema:
            rep.err(line, f"{ctx}: parameter '{name}' not in confirmed schema")
            continue
        want, tier = schema[name]
        if ptype != want:
            rep.err(line, f"{ctx}: '{name}' must be :{want}, got :{ptype}")
        if tier == "B":
            (rep.warn if allow_b else rep.err)(line, f"{ctx}: '{name}' is tier B (stock data, not on wiki)")
        if name in seen and name != "distance":
            rep.err(line, f"{ctx}: duplicate '{name}'")
        seen[name] = check_value(rep, name, ptype, raw, line)
    return seen


def check_element(rep, node, kind, allow_b):
    vals = check_params(rep, node, ELEMENT[kind], allow_b, kind)
    if kind in REQUIRE_EXPLICIT_MOVE and "move" not in vals:
        rep.err(node["line"], f"{kind}: 'move' must be explicit (default is undocumented)")
    if "thousandth" not in vals:
        rep.warn(node["line"], f"{kind}: no thousandth -> screen-fraction coordinates")
    if kind == "circle" and isinstance(vals.get("diameter"), float) and vals["diameter"] < 0:
        rep.err(node["line"], "circle: negative diameter")
    if kind == "quad" and not all(k in vals for k in ("tl", "tr", "br", "bl")):
        rep.err(node["line"], "quad: needs tl, tr, br, bl")
    return vals


def check_distances(rep, node, allow_b):
    for name, ptype, raw, line in node["params"]:
        if name != "distance" or ptype not in ("p2", "p3"):
            rep.err(line, f"crosshair_distances: unexpected '{name}:{ptype}'")
        else:
            check_value(rep, name, ptype, raw, line)
    for child in node["children"]:
        if child["name"] != "distance":
            rep.err(child["line"], f"crosshair_distances: unexpected block '{child['name']}'")
            continue
        check_params(rep, child, {"textPos": ("p2", "A"), "distance": ("p3", "A")}, allow_b, "distance")


def validate(path: Path, allow_b: bool) -> Report:
    rep = Report(path)
    raw = path.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        rep.warn(1, "UTF-8 BOM present")
    tree = parse(raw.decode("utf-8"), rep)
    vals = check_params(rep, tree, ROOT, allow_b, "root")
    if vals.get("thousandth") not in THOUSANDTH_VALUES:
        rep.err(0, "root: thousandth must be one of ussr/nato/real")
    counts = {}
    for child in tree["children"]:
        name = child["name"]
        if name in CONTAINERS:
            kind = CONTAINERS[name]
            for el in child["children"]:
                if el["name"] != kind:
                    rep.err(el["line"], f"{name}: unexpected block '{el['name']}'")
                    continue
                check_element(rep, el, kind, allow_b)
                counts[kind] = counts.get(kind, 0) + 1
            if child["params"]:
                rep.err(child["line"], f"{name}: params not allowed directly")
        elif name == "matchExpClass":
            for pname, ptype, praw, line in child["params"]:
                if ptype != "b":
                    rep.err(line, f"matchExpClass: '{pname}' must be :b")
                elif pname not in MATCH_CLASSES:
                    rep.warn(line, f"matchExpClass: '{pname}' is treated as a vehicle ID")
        elif name == "crosshair_distances":
            check_distances(rep, child, allow_b)
        elif name == "crosshair_hor_ranges":
            for pname, ptype, praw, line in child["params"]:
                if pname != "range" or ptype != "p2":
                    rep.err(line, f"crosshair_hor_ranges: unexpected '{pname}:{ptype}'")
        elif name == "ballistics":
            for b in child["children"]:
                if b["name"] != "bullet":
                    rep.err(b["line"], f"ballistics: unexpected '{b['name']}'")
                    continue
                bv = check_params(rep, b, BULLET, allow_b, "bullet")
                if "speed" not in bv or ("bulletType" not in bv and "triggerGroup" not in bv):
                    rep.err(b["line"], "bullet: needs bulletType (or triggerGroup) and speed")
                for d in b["children"]:
                    if d["name"] == "crosshair_distances":
                        check_distances(rep, d, allow_b)
        else:
            rep.err(child["line"], f"unknown top-level block '{name}'")
    rep.counts = counts
    return rep


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+", type=Path)
    ap.add_argument("--allow-tier-b", action="store_true",
                    help="downgrade tier-B parameters from error to warning")
    args = ap.parse_args()
    failed = False
    for f in args.files:
        rep = validate(f, args.allow_tier_b)
        for msg in rep.errors + rep.warnings:
            print(msg)
        status = "FAIL" if rep.errors else "OK"
        print(f"{status} {f}: errors={len(rep.errors)} warnings={len(rep.warnings)} "
              f"elements={getattr(rep, 'counts', {})}")
        failed |= bool(rep.errors)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
