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

COLOR_DAY = None                       # None lets WT use the user's custom sight color setting
COLOR_ILLUMINATED = (255, 64, 32, 255)  # crosshairLightColor: amber/red reticle illumination

LINE_SIZE_MULT = 1.0
FONT_SIZE_MULT = 0.85
DISTANCE_CORRECTION_POS = (-0.24, -0.12)  # SCREEN: upper-left peripheral area, clear of target

# Engine ballistic range scale tick sizes (SCREEN fractions)
CROSSHAIR_DIST_HOR_SIZE_MAIN = (0.008, 0.008)
CROSSHAIR_DIST_HOR_SIZE_ADDITIONAL = (0.004, 0.004)

# Real ballistic range scale (in meters).
# Drop for each distance is computed dynamically by the Dagor engine for the CURRENT selected shell.
# (distance_m, label_value, 0)
# label_value == 0 renders an unlabelled intermediate notch.
RANGE_DISTANCES = (
    (200, 0, 0),
    (400, 4, 0),
    (600, 0, 0),
    (800, 8, 0),
    (1000, 0, 0),
    (1200, 12, 0),
    (1400, 0, 0),
    (1600, 16, 0),
    (1800, 0, 0),
    (2000, 20, 0),
    (2200, 0, 0),
    (2400, 24, 0),
    (2600, 0, 0),
    (2800, 28, 0),
    (3000, 30, 0),
)

# ---- Standard Engine Rangefinder & Mask Parameters (Rastmust standard) ---
RANGEFINDER_COLOR1 = (0, 255, 0, 64)
RANGEFINDER_COLOR2 = (255, 255, 255, 64)
RANGEFINDER_TEXT_SCALE = 0.7
RANGEFINDER_OFFSET = (5.0, 0.1)        # (horiz, vert)
DETECT_ALLY_OFFSET = (4.0, 0.05)

# ---- Centre --------------------------------------------------------------
DOT_DIAMETER = 0.15   # mil; stock leclerc_v1_range uses 0.15 with size 2.0
DOT_LINE_SIZE = 2.5   # circle stroke; small diameter + stroke renders as a dot

ARM_INNER = 2.0       # clear zone radius around the dot
ARM_OUTER = 6.5       # left / right arm end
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

# ---- Vertical drop scale (mil ticks for snap-shooting / holdovers) --------
DROP_TICK_W_MINOR = 0.8   # half-width for minor ticks (total 1.6 mil)
DROP_TICK_W_MAJOR = 1.3   # half-width for major landmark ticks (total 2.6 mil)
DROP_LABEL_X = 2.1        # unified vertical column for ladder numbers
DROP_TEXT_SIZE = 0.48

# ---- Profile: ACO Field (Universal) ---------------------------------------
FIELD = {
    "name": "ACO_Field",
    "scale_labels": (10, 20, 30),
    # Central ballistic drop ladder (calibrated in hundreds of meters for tank combat):
    # drop_mil values are true aerodynamic projectile drop angles for KwK 43 / standard 900-1000m/s tank guns.
    # Label number directly matches the stadiametric rangefinder:
    # 4 = 400m, 6 = 600m, 8 = 800m, 10 = 1000m, 12 = 1200m, 14 = 1400m, 16 = 1600m, 20 = 2000m.
    "ladder": (
        (4, 2.05, DROP_TICK_W_MINOR),   # 400m
        (6, 3.12, DROP_TICK_W_MINOR),   # 600m (fixes NLD undershoot: drop is 3.12 mil, not 2.0)
        (8, 4.21, DROP_TICK_W_MINOR),   # 800m
        (10, 5.33, DROP_TICK_W_MAJOR),  # 1000m (major landmark)
        (12, 6.49, DROP_TICK_W_MINOR),  # 1200m
        (14, 7.67, DROP_TICK_W_MINOR),  # 1400m
        (16, 8.88, DROP_TICK_W_MAJOR),  # 1600m (major landmark)
        (20, 11.41, DROP_TICK_W_MAJOR), # 2000m (major landmark)
    ),
    # Stadiametric rangefinder curve (PSO-1 / tank optical rangefinder funnel):
    # Base height = 2.7m (average tank silhouette height from tracks to turret roof)
    "stadia_target_height_m": 2.7,
    "stadia_base_y": 12.0,
    "stadia_x_start": -34.0,
    "stadia_x_end": -13.0,
    "stadia_ranges_m": (400, 600, 800, 1000, 1200, 1400, 1600, 2000),
    "stadia_label_dy": 1.5,
    "stadia_tick_len": 0.5,
    "stadia_font_size": 0.48,
}
