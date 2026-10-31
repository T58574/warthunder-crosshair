"""Shared ACO geometry. Each builder appends element blocks to a container.

Policy (see docs/PARAMETERS.md):
* every line/text/circle sets thousandth:b = yes and move:b = no explicitly
  (default of `move` is not documented; aim elements must stay fixed);
* quads get no `move` key: the wiki documents none for quads.
"""
from . import config as C
from .blk import Block


def line(parent: Block, x1, y1, x2, y2) -> None:
    (parent.add(Block("line"))
     .p("line", "p4", (x1, y1, x2, y2)).p("move", "b", False).p("thousandth", "b", True))


def text(parent: Block, value: str, x, y, size=C.TEXT_SIZE) -> None:
    (parent.add(Block("text"))
     .p("text", "t", value).p("align", "i", 0).p("pos", "p2", (x, y))
     .p("move", "b", False).p("thousandth", "b", True).p("size", "r", size)
     .p("highlight", "b", True))


def circle(parent: Block, x, y, diameter, stroke) -> None:
    (parent.add(Block("circle"))
     .p("segment", "p2", (0.0, 360.0)).p("pos", "p2", (x, y))
     .p("diameter", "r", diameter).p("size", "r", stroke)
     .p("move", "b", False).p("thousandth", "b", True))


def triangle(parent: Block, apex, base_a, base_b) -> None:
    """Degenerate quad (br == bl) -> filled triangle, as in stock us_modern_sight."""
    (parent.add(Block("quad"))
     .p("tl", "p2", apex).p("tr", "p2", base_a).p("br", "p2", base_b).p("bl", "p2", base_b)
     .p("thousandth", "b", True))


# ---- shared elements ------------------------------------------------------

def centre_dot(circles: Block) -> None:
    circles.comment("centre dot (small diameter + stroke, stock leclerc/harpy pattern)")
    circle(circles, 0.0, 0.0, C.DOT_DIAMETER, C.DOT_LINE_SIZE)


def broken_cross(lines: Block) -> None:
    lines.comment("broken crosshair, clear zone r = %s mil" % C.ARM_INNER)
    line(lines, -C.ARM_OUTER, 0.0, -C.ARM_INNER, 0.0)
    line(lines, C.ARM_INNER, 0.0, C.ARM_OUTER, 0.0)
    line(lines, 0.0, -C.ARM_TOP_OUTER, 0.0, -C.ARM_INNER)


def central_ladder(lines: Block, texts: Block, prof: dict) -> None:
    ladder = prof.get("ladder", ())
    if not ladder:
        line(lines, 0.0, C.ARM_INNER, 0.0, C.ARM_OUTER)
        return
    lines.comment("central ballistic drop ladder (calibrated in hundreds of meters for tank combat)")
    max_y = max(y for _, y, _ in ladder)
    line(lines, 0.0, C.ARM_INNER, 0.0, max_y)
    for lbl, y, w in ladder:
        yf = float(y)
        wf = float(w)
        line(lines, -wf, yf, wf, yf)
        text(texts, str(lbl), C.DROP_LABEL_X, yf, size=C.DROP_TEXT_SIZE)


def horizontal_scale(lines: Block, texts: Block, labels) -> None:
    lines.comment("horizontal mil scale, ticks up, %s..%s step %s" % (C.SCALE_FIRST, C.SCALE_LAST, C.SCALE_STEP))
    for x in range(C.SCALE_FIRST, C.SCALE_LAST + 1, C.SCALE_STEP):
        h = C.TICK_MAJOR_H if x % C.SCALE_MAJOR_EVERY == 0 else C.TICK_MINOR_H
        for sx in (-x, x):
            line(lines, sx, 0.0, sx, -h)
    for x in labels:
        for sx in (-x, x):
            text(texts, str(x), sx, C.SCALE_LABEL_Y)


def outer_guides(lines: Block, quads: Block) -> None:
    lines.comment("outer guide lines")
    line(lines, -C.OUTER_END, 0.0, -C.OUTER_H_START, 0.0)
    line(lines, C.OUTER_H_START, 0.0, C.OUTER_END, 0.0)
    line(lines, 0.0, C.OUTER_V_START, 0.0, C.OUTER_END)
    quads.comment("chevrons pointing to the centre")
    for s in (-1, 1):
        x0 = s * C.OUTER_H_START
        triangle(quads, (x0 - s * C.CHEVRON_LEN, 0.0), (x0, -C.CHEVRON_HALF_W), (x0, C.CHEVRON_HALF_W))
    y0 = C.OUTER_V_START
    triangle(quads, (0.0, y0 - C.CHEVRON_LEN), (C.CHEVRON_HALF_W, y0), (-C.CHEVRON_HALF_W, y0))


def holdover_pips(circles: Block, texts: Block, pips, labels) -> None:
    circles.comment("lower holdover pips (angular references, mil)")
    for y in pips:
        circle(circles, 0.0, float(y), C.PIP_DIAMETER, C.PIP_LINE_SIZE)
    for y in labels:
        text(texts, str(y), C.PIP_LABEL_X, float(y))


# ---- Field-only elements --------------------------------------------------

def stadiametric_funnel(lines: Block, texts: Block, prof: dict) -> None:
    height_m = prof["stadia_target_height_m"]
    base_y = prof["stadia_base_y"]
    x_start = prof["stadia_x_start"]
    x_end = prof["stadia_x_end"]
    ranges = prof["stadia_ranges_m"]
    tick_len = prof.get("stadia_tick_len", 0.5)
    label_dy = prof.get("stadia_label_dy", 1.5)
    font_size = prof.get("stadia_font_size", 0.48)

    n = len(ranges)
    dx = (x_end - x_start) / (n - 1)
    stations = []
    for i, rng in enumerate(ranges):
        x = x_start + i * dx
        h = height_m / (rng / 1000.0)
        y = base_y - h
        stations.append((x, y, rng))

    lines.comment("stadiametric rangefinder funnel: target silhouette = %.1fm" % height_m)
    # base line
    line(lines, x_start - 1.0, base_y, x_end + 1.0, base_y)
    # upper continuous curve
    for (x1, y1, _), (x2, y2, _) in zip(stations[:-1], stations[1:]):
        line(lines, x1, y1, x2, y2)

    # vertical station ticks and labels
    for x, _, rng in stations:
        line(lines, x, base_y, x, base_y + tick_len)
        text(texts, str(rng // 100), x, base_y + label_dy, size=font_size)

    # header label above the funnel
    text(texts, f"{height_m}m", x_start, stations[0][1] - 0.7, size=font_size)
