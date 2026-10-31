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
    root.p("crosshairHorVertSize", "p2", (3.0, 2.0))
    root.p("rangefinderProgressBarColor1", "c", C.RANGEFINDER_COLOR1)
    root.p("rangefinderProgressBarColor2", "c", C.RANGEFINDER_COLOR2)
    root.p("rangefinderTextScale", "r", C.RANGEFINDER_TEXT_SCALE)
    root.p("rangefinderUseThousandth", "b", False)
    root.p("rangefinderVerticalOffset", "r", C.RANGEFINDER_OFFSET[1])
    root.p("rangefinderHorizontalOffset", "r", C.RANGEFINDER_OFFSET[0])
    root.p("detectAllyTextScale", "r", 0.7)
    root.p("detectAllyOffset", "p2", C.DETECT_ALLY_OFFSET)
    root.p("fontSizeMult", "r", C.FONT_SIZE_MULT)
    root.p("lineSizeMult", "r", C.LINE_SIZE_MULT)
    root.p("drawCentralLineVert", "b", False)
    root.p("drawCentralLineHorz", "b", False)
    root.p("drawSightMask", "b", True)
    root.p("useSmoothEdge", "b", True)
    if C.COLOR_DAY is not None:
        root.p("crosshairColor", "c", C.COLOR_DAY)
    root.p("crosshairLightColor", "c", C.COLOR_ILLUMINATED)
    root.p("crosshairDistHorSizeMain", "p2", C.CROSSHAIR_DIST_HOR_SIZE_MAIN)
    root.p("crosshairDistHorSizeAdditional", "p2", C.CROSSHAIR_DIST_HOR_SIZE_ADDITIONAL)
    root.p("distanceCorrectionPos", "p2", C.DISTANCE_CORRECTION_POS)
    root.p("drawDistanceCorrection", "b", True)
    root.p("applyCorrectionToGun", "b", True)
    root.p("thousandth", "t", C.THOUSANDTH)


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
    if "stadia_ranges_m" in prof:
        G.stadia_wedge(lines, texts, prof)
    for blk in (lines, texts, circles, quads):
        root.add(blk)


def build_field() -> str:
    prof = C.FIELD
    root = Block("root")
    match_block(root)
    header(root)
    root.comment("Real ballistic range scale: drop computed dynamically by Dagor engine for loaded shell")
    dist = root.add(Block("crosshair_distances"))
    for rng, lbl, z in C.RANGE_DISTANCES:
        dist.p("distance", "p3", (rng, lbl, z))
    root.add(Block("crosshair_hor_ranges"))
    drawing_blocks(root, prof)
    return serialize_root([
        f"Adaptive Combat Optics - ACO Field v{VERSION}",
        "Profile: Universal for all tanks (WWII to modern MBTs).",
        "Dynamic ballistic range scale (selected shell), stadia wedge, mil lead marks.",
        f"Units: mil, thousandth = {C.THOUSANDTH}. Status: {STATUS}",
    ], root)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=Path(__file__).resolve().parent.parent / "sights")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    field_path = args.out / "ACO_Field.blk"
    field_path.write_text(build_field(), encoding="utf-8", newline="\n")
    print(f"wrote {field_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
