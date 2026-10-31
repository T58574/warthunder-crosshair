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

- **Cue (Symptom):** Populated dynamic `crosshair_distances` creates an unbearable 15-tick visual clutter/barcode in the center, squashing together into an opaque black blob on high-velocity modern APFSDS (1700 m/s on Leopard 2A7) and requiring manual tick-counting on WWII heavy tanks (Tiger II).
- **Lesson (Takeaway):**
  1. For universal cross-era optics, keep `crosshair_distances {}` empty. This prevents the engine from generating squashed, unreadable barcodes on hyper-velocity APFSDS and avoids fighting WT's client-side range scale.
  2. Draw a clean, sparse central drop ladder (landmarks `6`, `8`, `10`, `12`, `14`, `16`, `20` in hundreds of meters) via `drawLines`/`drawTexts` calibrated to standard tank ballistics (KwK 43 1000 m/s), where 1000m is 3.6 mil and 1100m is exactly 4.0 mil. On modern MBTs (Leopard 2), targets up to 1500m are engaged on the center dot, and laser rangefinder adjusts the gun elevation cleanly.
  3. Complement it with an optical stadiametric rangefinder funnel (PSO-1 style curve for standard 2.7m tank silhouettes from 400m to 2000m) in the lower-left periphery. The numbers on the funnel (4, 6, 8, 10, 12...) match the central ladder numbers 1-to-1: if the tank fits at 10 on the funnel, aim with mark 10 in the center and fire.
- **Evidence:** User in-game test drive feedback and screenshots on Centauro II, Tiger II, and Leopard 2A7.
