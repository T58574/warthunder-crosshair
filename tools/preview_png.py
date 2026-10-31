#!/usr/bin/env python3
"""Static geometry preview of drawLines/drawTexts/drawCircles/drawQuads (mil coords).

NOT a substitute for in-game testing: the game's line width, font, mil->pixel
mapping and the auto range scale are not reproduced. Use it only to catch
overlaps and spacing mistakes before a test drive.

Usage: python3 tools/preview_png.py sights/ACO_Minimal.blk out.png [--px-per-mil 5 18]
"""
import argparse
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_blk import Report, parse  # noqa: E402

SCREEN_W, SCREEN_H = 1920, 1080
BG = (150, 160, 140)
INK = (0, 0, 0)
NOTE = (90, 0, 0)
LINE_PX = 2
FONT_NOTE = "static mil preview @ {ppm} px/mil - not game rendering"


def nums(raw):
    return [float(v) for v in raw.split(",")]


def render(tree, ppm: float) -> Image.Image:
    img = Image.new("RGB", (SCREEN_W, SCREEN_H), BG)
    d = ImageDraw.Draw(img)
    cx, cy = SCREEN_W / 2, SCREEN_H / 2
    to_px = lambda x, y: (cx + x * ppm, cy + y * ppm)  # noqa: E731
    for blk in tree["children"]:
        for el in blk["children"]:
            p = {n: raw for n, _t, raw, _l in el["params"]}
            if el["name"] == "line":
                x1, y1, x2, y2 = nums(p["line"])
                d.line([to_px(x1, y1), to_px(x2, y2)], fill=INK, width=LINE_PX)
            elif el["name"] == "circle":
                x, y = nums(p["pos"])
                r = max(float(p["diameter"]) * ppm / 2, float(p["size"]) / 2)
                (px, py), w = to_px(x, y), max(1, int(float(p["size"])))
                d.ellipse([px - r, py - r, px + r, py + r], outline=INK, width=w)
            elif el["name"] == "quad":
                pts = [to_px(*nums(p[k])) for k in ("tl", "tr", "br", "bl")]
                d.polygon(pts, fill=INK)
            elif el["name"] == "text":
                x, y = nums(p["pos"])
                d.text(to_px(x, y), p["text"].strip('"'), fill=INK, anchor="mm")
    d.text((10, 10), FONT_NOTE.format(ppm=ppm), fill=NOTE)
    return img


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("blk", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--px-per-mil", type=float, nargs="+", default=[5.0, 18.0])
    args = ap.parse_args()
    rep = Report(args.blk)
    tree = parse(args.blk.read_text(encoding="utf-8"), rep)
    if rep.errors:
        print("\n".join(rep.errors))
        return 1
    frames = [render(tree, ppm) for ppm in args.px_per_mil]
    sheet = Image.new("RGB", (SCREEN_W, SCREEN_H * len(frames)))
    for i, f in enumerate(frames):
        sheet.paste(f, (0, i * SCREEN_H))
    sheet.save(args.out)
    print(f"wrote {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
