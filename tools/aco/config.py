"""Adaptive Combat Optics: every tunable number lives here.

Units: all geometry is in thousandths ("mils") with thousandth:t = "real"
(1/6283 of a circle == 1 mrad). Mil units are angular, so the reticle does not
depend on screen resolution or aspect ratio. +X = right, +Y = down
(wiki: "X,Y - координата справа внизу").

Screen-fraction values (distanceCorrectionPos, distancePos,
crosshairDistHorSizeMain) are marked SCREEN.
"""

# ---- Global header -------------------------------------------------------
THOUSANDTH = "nato"
MATCH_EXP_CLASSES = ("exp_tank", "exp_heavy_tank", "exp_tank_destroyer", "exp_SPAA", "exp_light_tank")

COLOR_DAY = (0, 0, 0, 0)              # crosshairColor: 0 alpha hides residual engine crosshair
COLOR_ILLUMINATED = (255, 64, 32, 255)  # crosshairLightColor: amber/red reticle illumination

LINE_SIZE_MULT = 1.0
FONT_SIZE_MULT = 0.8
DISTANCE_CORRECTION_POS = (0.12, 0.12)  # SCREEN: + right, + down (wiki)

# ---- Standard Engine Rangefinder & Mask Parameters (Rastmust standard) ---
RANGEFINDER_COLOR1 = (0, 255, 0, 64)
RANGEFINDER_COLOR2 = (255, 255, 255, 64)
RANGEFINDER_TEXT_SCALE = 0.7
RANGEFINDER_OFFSET = (5.0, 0.1)        # (horiz, vert)
DETECT_ALLY_OFFSET = (4.0, 0.05)

# ---- Centre --------------------------------------------------------------
DOT_DIAMETER = 0.15   # mil; stock leclerc_v1_range uses 0.15 with size 2.0
DOT_LINE_SIZE = 2.5   # circle stroke; small diameter + stroke renders as a dot

ARM_INNER = 2.5       # clear zone radius around the dot
ARM_OUTER = 6.5       # left / right / bottom arm end
ARM_TOP_OUTER = 5.0   # top arm is shorter to keep the target area clean

# ---- Horizontal scale (ticks point UP so the lower half stays free) ------
SCALE_FIRST = 10
SCALE_LAST = 40
SCALE_STEP = 5
SCALE_MAJOR_EVERY = 10
TICK_MAJOR_H = 1.6
TICK_MINOR_H = 0.8
SCALE_LABEL_Y = -2.9  # label baseline above the ticks
TEXT_SIZE = 0.7

# ---- Outer guide lines and chevrons ---------------------------------------
OUTER_H_START = 46.0  # horizontal guide lines start (after the chevron)
OUTER_V_START = 27.0  # lower vertical guide line start
OUTER_END = 160.0     # beyond any tank FOV at max zoom
CHEVRON_LEN = 2.5
CHEVRON_HALF_W = 0.7

# ---- Lower holdover pips (angular, not ballistic) -------------------------
PIP_DIAMETER = 0.6
PIP_LINE_SIZE = 1.5
PIP_LABEL_X = 1.8

# ---- Profiles --------------------------------------------------------------
MINIMAL = {
    "name": "ACO_Minimal",
    "scale_labels": (20,),
    "pips": (10, 20),
    "pip_labels": (),
}

FIELD = {
    "name": "ACO_Field",
    "scale_labels": (10, 20, 30),
    "pips": (10, 15, 20),
    # no pip labels: "10"/"20" already mean hundreds of metres on stadia/range scale
    "pip_labels": (),
    # Stadiametric wedge: tick height = TARGET_HEIGHT_M / range_km (mil "real").
    # Assumed target height, NOT game data. Verify in test drive (TEST_PLAN T-F4).
    "stadia_target_height_m": 2.5,
    "stadia_ranges_m": (500, 1000, 1500, 2000),
    "stadia_x_start": -33.0,  # x of the 500 m tick
    "stadia_x_step": 5.0,     # towards the centre
    "stadia_base_y": 16.0,
    "stadia_label_dy": 1.8,
    # Auto range scale drawn by the game from the *selected* shell ballistics.
    # Ranges only; drop is computed by the game -> no hardcoded ballistics.
    "range_ticks_m": tuple(range(400, 2401, 200)),
    "range_labels_m": {1000: 10, 2000: 20},
    "range_tick_size": (0.006, 0.004),   # SCREEN, crosshairDistHorSizeMain
    "range_scale_pos": (0.03, 0.0),      # SCREEN, top-level distancePos (tier B)
}
