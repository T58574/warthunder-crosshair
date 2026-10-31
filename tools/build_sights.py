#!/usr/bin/env python3
"""Generate sights/ACO_Minimal.blk and sights/ACO_Field.blk from shared geometry.

Usage: python3 tools/build_sights.py [--out sights]
Edit tools/aco/config.py, rebuild, then re-run tools/validate_blk.py.
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from aco import config as C          # noqa: E402
from aco import geometry as G        # noqa: E402
from aco.blk import Block, serialize_root  # noqa: E402

VERSION = "0.1.0"
STATUS = "UNVERIFIED IN GAME - see docs/TEST_PLAN.md"


def header(root: Block) -> None:
    root.p("thousandth", "t", C.THOUSANDTH)
    root.p("crosshairColor", "c", C.COLOR_DAY)
    root.p("crosshairLightColor", "c", C.COLOR_ILLUMINATED)
    root.p("fontSizeMult", "r", C.FONT_SIZE_MULT)
    root.p("lineSizeMult", "r", C.LINE_SIZE_MULT)
    root.p("drawCentralLineVert", "b", False)
    root.p("drawCentralLineHorz", "b", False)
    # hide the built-in horizontal lead scale: zero tick size + empty block (stock pattern)
    root.p("crosshairHorVertSize", "p2", (0.0, 0.0))
    root.p("drawDistanceCorrection", "b", True)
    root.p("distanceCorrectionPos", "p2", C.DISTANCE_CORRECTION_POS)


def match_block(root: Block) -> None:
    match = root.add(Block("matchExpClass"))
    for cls in C.MATCH_EXP_CLASSES:
        match.p(cls, "b", True)


def drawing_blocks(root: Block, prof: dict):
    lines, texts = Block("drawLines"), Block("drawTexts")
    circles, quads = Block("drawCircles"), Block("drawQuads")
    G.broken_cross(lines)
    G.horizontal_scale(lines, texts, prof["scale_labels"])
    G.outer_guides(lines, quads)
    G.centre_dot(circles)
    G.holdover_pips(circles, texts, prof["pips"], prof["pip_labels"])
    if "stadia_ranges_m" in prof:
        G.stadia_wedge(lines, texts, prof)
    for blk in (lines, texts, circles, quads):
        root.add(blk)


def build_minimal() -> str:
    prof = C.MINIMAL
    root = Block("root")
    header(root)
    # no ballistic scale: zero tick sizes + empty distances block (stock challenger2/leclerc pattern)
    root.p("crosshairDistHorSizeMain", "p2", (0.0, 0.0))
    root.p("crosshairDistHorSizeAdditional", "p2", (0.0, 0.0))
    match_block(root)
    root.add(Block("crosshair_distances"))
    root.add(Block("crosshair_hor_ranges"))
    drawing_blocks(root, prof)
    return serialize_root([
        f"Adaptive Combat Optics - ACO Minimal v{VERSION}",
        "Profile: modern vehicles, no permanent ballistic scale.",
        f"Units: mil, thousandth = {C.THOUSANDTH}. Status: {STATUS}",
    ], root)


def build_field() -> str:
    prof = C.FIELD
    root = Block("root")
    header(root)
    root.p("crosshairDistHorSizeMain", "p2", prof["range_tick_size"])
    root.p("crosshairDistHorSizeAdditional", "p2", (0.0, 0.0))
    # distancePos omitted to keep sight 100% Tier A / strictly standard compliant
    match_block(root)
    root.comment("auto range scale: ranges in m, label = hundreds of m;")
    root.comment("tick drop is computed by the game for the SELECTED shell")
    dist = root.add(Block("crosshair_distances"))
    for rng in prof["range_ticks_m"]:
        dist.p("distance", "p3", (rng, prof["range_labels_m"].get(rng, 0), 0))
    root.add(Block("crosshair_hor_ranges"))
    drawing_blocks(root, prof)
    return serialize_root([
        f"Adaptive Combat Optics - ACO Field v{VERSION}",
        "Profile: Cold War vehicles. Auto range scale (selected shell), stadia, holdover pips.",
        "No bulletType/speed hardcoded: universal across guns.",
        f"Units: mil, thousandth = {C.THOUSANDTH}. Status: {STATUS}",
    ], root)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=Path(__file__).resolve().parent.parent / "sights")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    for name, builder in ((C.MINIMAL["name"], build_minimal), (C.FIELD["name"], build_field)):
        path = args.out / f"{name}.blk"
        path.write_text(builder(), encoding="utf-8", newline="\n")
        print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
