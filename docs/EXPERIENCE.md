# Experience Log (ACO)

- **Cue (Symptom):** Official War Thunder wiki example (`it_san_giorgio_x4`) contains `line:p4 = 20, 0, 20, 3,5` with a comma inside a decimal number.
- **Lesson (Takeaway):** Never copy wiki examples blindly or format floats with locale-dependent separators; in `.blk`, commas split `p2`/`p3`/`p4` components, turning `3,5` into a 5-tuple and breaking `p4` parsing. Enforce dot decimals in serializers and reject wrong component counts in `validate_blk.py`.
- **Evidence:** `tests/test_validator.py::ValidatorCatches::test_decimal_comma_from_wiki_p40_example` (verified on line 539 of `sight_ru.txt`).

- **Cue (Symptom):** Need to know whether custom `.blk` elements move when range correction is dialed in, while the official wiki does not document the default value of `move:b`.
- **Lesson (Takeaway):** Always write `move:b = no` (or `yes`) explicitly on every `line`, `text`, and `circle` block; never rely on the parser's implicit default. Do not add `move:b` to `quad` blocks because `quad` only documents radial movement keys on the wiki.
- **Evidence:** Statistical audit of 85 stock sights in `aces.vromfs.bin_u/config/tanksights.blkx` (`analyze_keys.py`): 1,028 of 1,560 `line` blocks, 359 of 359 `text` blocks, and 90 of 102 `circle` blocks set `move` explicitly; 0 of 30 `quad` blocks use `move`.

- **Cue (Symptom):** Hiding the default central crosshair or built-in range/horizontal scales in a universal sight without binding to a specific gun.
- **Lesson (Takeaway):** Combine `drawCentralLineVert:b = no`, `drawCentralLineHorz:b = no`, `crosshairColor:c = 0, 0, 0, 0`, and empty `crosshair_distances {}` / `crosshair_hor_ranges {}` blocks. For custom reticles, use `drawLines` and `drawCircles` for holdover marks and stadia instead of engine `crosshair_distances`.
- **Evidence:** Confirmed across stock sights `challenger2`, `leclerc_v1`, and 1,506 working community sights in `Rastmust - WarThunder Historical Sights`.

- **Cue (Symptom):** Custom sight selected in War Thunder in-game settings menu silently falls back to displaying the vanilla default crosshair and 4..60 vertical range ladder.
- **Lesson (Takeaway):**
  1. Universal sights in `UserSights/all_tanks/` REQUIRE `matchExpClass` with all 5 ground vehicle classes (`exp_tank`, `exp_heavy_tank`, `exp_tank_destroyer`, `exp_SPAA`, `exp_light_tank`). Without `matchExpClass`, the game does not index files from `all_tanks/`; omitting `exp_light_tank` excludes wheeled light tanks like Centauro II.
  2. Always provide mandatory Dagor engine headers: `rangefinderProgressBarColor1/2`, `rangefinderTextScale`, `rangefinderUseThousandth`, `rangefinderVertical/HorizontalOffset`, `detectAllyTextScale`, `detectAllyOffset`, `drawSightMask`, `useSmoothEdge`, `applyCorrectionToGun`. Omission causes FCS init failure in vehicles with rangefinders.
  3. Set `crosshairColor:c = 0, 0, 0, 0` to make any default engine crosshair lines 100% transparent.
  4. Keep `crosshair_distances {}` empty when `drawCentralLineVert:b = no`.
- **Evidence:** In-game test failure on Centauro II (P) where sight was missing from reticle dropdown; verified against Gaijin CDK and WT forum `all_tanks` specification.

- **Cue (Symptom):** Vertical holdover scale causes overshoots/undershoots across different vehicles when shooting by holdover ("навскидку"), e.g., shooting at 1100m using a 4.0-mil mark overshoots by 100m on Tiger II.
- **Lesson (Takeaway):**
  1. Static mil lines in `drawLines` are angular measurements, NOT meters. Ballistic drop angles vary dramatically across shell types (1000m is ~3.2 mil on Tiger II 88mm, ~0.6 mil on modern APFSDS, ~11.5 mil on HESH). Using static mil lines as a distance ladder breaks holdover aiming across different vehicles.
  2. Use War Thunder's native top-level `crosshair_distances` block (`distance:p3 = distance_m, label, 0`). The Dagor engine dynamically computes the exact drop angle for the active tank and selected ammunition in real time, making landmark ticks (4, 8, 12, 16, 20...) 100% accurate on ANY vehicle without hardcoding ballistics.
  3. Never set `crosshairColor:c = 0, 0, 0, 0` when using `crosshair_distances`, as zero alpha renders the native ballistic drop marks invisible. Omit `crosshairColor` so the marks inherit the player's chosen reticle color from game options. Hide default infinite crosshairs with `drawCentralLineVert:b = no` and `drawCentralLineHorz:b = no`.
- **Evidence:** Player test drive reporting 100m overshoot at 1100m with static 4-mil mark; comparative analysis of community sights (`uk_l7a1_sight_semi_realistic_lines.blk`, `us_90_sight.blk`) with functional dynamic ballistic ladders.
