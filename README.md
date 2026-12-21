# K1 Max Tuned: OrcaSlicer 2.4 profiles

Made for this printer on 2026-09-28: Simple AF with Kalico, Microprobe V2 plus load cells, glass bed, and the calibration done that day.

## Import

In OrcaSlicer: **File → Import → Import Configs…**, then choose the zip for your nozzle from `releases/` (`K1Max-Tuned-0.2mm-nozzle.zip` … `K1Max-Tuned-1.0mm-nozzle.zip`: that nozzle's printer, its processes and all filaments), or `K1Max-Tuned-OrcaSlicer-profiles.zip` for everything. You can also multi-select the `.json` files in `machine/`, `process/` and `filament/`. Restart Orca if the new printers don't appear.

Then select the printer **K1 Max Tuned (0.4 nozzle)** (or the nozzle you have fitted). Only the processes and filaments that match that nozzle are shown.

The printers are **standalone**: they contain the full *Creality K1 Max* base settings (bed shape, thumbnails, limits) and the Moonraker upload to `10.0.1.129:7125`, but don't link to Creality's presets. So only these profiles appear in their dropdowns, not Creality's own ones (the 0.2 printer used to offer Creality's 0.4-nozzle presets). Each printer's nozzle variant (`printer_variant`) is set to its own nozzle; the 0.2 and 1.0 printers used to inherit 0.4 and 0.8 from their Creality parents.

## Bed

The bed is the full 300 × 300 mm, with no keep-out or excluded areas. If your probe or toolhead can't reach the back (for example a probe mounted behind the nozzle that hits the Z rod housings), add your own `bed_exclude_area` in the printer profile or limit the area in the firmware.

## What's inside

| Nozzle | Layer heights (mm) | First layer |
|---|---|---|
| 0.2 | 0.04 · 0.06 · 0.08 · 0.10 · 0.12 · 0.14 | 0.12 |
| 0.4 | 0.06 · 0.08 · 0.12 · 0.16 · 0.20 · 0.24 · 0.28 · 0.32 | 0.20 |
| 0.6 | 0.12 · 0.18 · 0.24 · 0.30 · 0.36 · 0.42 | 0.30 |
| 0.8 | 0.16 · 0.24 · 0.32 · 0.40 · 0.48 · 0.56 | 0.40 |
| 1.0 | 0.20 · 0.30 · 0.40 · 0.50 · 0.60 · 0.70 | 0.50 |

- **Layer heights** run from about 20% of the nozzle size (finest) to 70–80% (coarsest).
- **Filaments:** 12 presets, and each works with all five nozzles:

| Filament | Nozzle / bed °C | Max flow (mm³/s) | PA (0.4) | Notes |
|---|---|---|---|---|
| PLA | 220 / 60 | 20 | 0.04 | |
| PLA Rapid | 225 / 60 | 23 | 0.04 | high-speed PLA, based on Creality's High Speed PLA preset |
| PLA Silk | 220 / 60 | 8 | 0.04 | low flow keeps the shine |
| PLA+ | 225 / 60 | 18 | 0.04 | tougher blend, a bit hotter |
| PLA Matte | 220 / 60 | 18 | 0.04 | |
| PETG | 250 / 70 | 12 | 0.046 | |
| PETG Rapid | 250 / 70 | 14 | 0.046 | the Elegoo Rapid PETG settings that printed the Benchy |
| PETG Silk | 245 / 70 | 8 | 0.046 | low flow keeps the shine |
| PETG+ | 245 / 70 | 12 | 0.046 | |
| PETG Matte | 245 / 70 | 11 | 0.046 | |
| ABS / ASA | 260 / 100 | 16 | 0.04 | chamber fan waits for 60 °C |

  Temperatures vary by brand, so check the range printed on the spool. PETG Rapid is the only row that's been proven on this printer: its PA of 0.046 comes from an Orca PA test on the 0.4 nozzle (0.040–0.052 all looked good). The other PETG variants use the same PA as a starting point, and everything else in the table is a starting point too.

## Speed tiers

**60 profiles** (plus the three Speed Benchy and four Lithophane ones below). Every layer height has **Balanced**, and the other two tiers exist only where they change the print (`tier_makes_sense()` in `make_profiles.py`).

| Tier | Where | What |
|---|---|---|
| **Balanced** | every layer height | the everyday profile (original names, e.g. `0.20mm Standard @K1 Max Tuned 0.4`) |
| **Precision** | 0.4, 0.6, 0.8, 1.0 nozzles, fine to standard layers (up to half the nozzle size) | real quality: every feature is capped at **10 mm³/s** melt rate (fully melted plastic, good layer bonding) and accelerations are halved. On big nozzles that is much slower than Balanced: 0.8 at 0.40 mm walls ~30 mm/s, 1.0 at 0.50 mm ~19 mm/s. |
| **Fast** | 0.2 nozzle (all), 0.4 nozzle 0.06–0.16 mm, 0.6 nozzle 0.12 mm | infill, inner walls and travel at full speed (×2, 10500–12000 mm/s², travel 20000), outer wall kept gentle (×1.2, shaper-limit acceleration) |

Why Fast only there: the stock K1 Max hotend melts ~23 mm³/s of fast PLA, and Orca caps every speed at the filament's max flow, so on standard/coarse layers Balanced is already at that limit. On a 120×120×30 mm block Fast saved 29–41% where it's included (0.2 nozzle at 0.10 mm: 10.0 h → 5.9 h; 0.4 at 0.12 mm: 2.7 h → 1.9 h) and under 11% where it isn't. The 0.2 nozzle has no Precision because it never gets near 10 mm³/s. With a high-flow hotend, raise the filaments' `vol` in `MATERIALS` and re-run the generator: Fast then appears on more layer heights by itself.

## Speed Benchy

For fun and bragging rights. Use them with the **`PLA Speed Benchy @K1 Max Tuned`** filament (shown for the 0.4, 0.8 and 1.0 printers). Times are Orca's estimates:

| Profile | Orca estimate |
|---|---|
| `Speed Benchy 0.32mm @K1 Max Tuned 0.4` | **12:28** |
| `Speed Benchy 0.48mm @K1 Max Tuned 0.8` | **9:14** |
| `Speed Benchy 0.60mm @K1 Max Tuned 1.0` | **8:45** |

- **Process:** 2 walls, 10% lightning infill, 3 top / 2 bottom layers, 600 mm/s (800 on the 0.4) and 20000 mm/s² everywhere, with a gentle first layer (80 mm/s, 5000 mm/s²) so it sticks.
- **Filament:** fast PLA at 255 °C (250 °C first layer) and 32 mm³/s, which is the stock K1 hotend's rated maximum. All fans run at 100% from layer 2, and the minimum layer time is 1 s. Use a **high-speed PLA**; normal PLA won't melt that fast. If it under-extrudes, run Orca's max volumetric speed test and lower `vol` for this filament.
- **Why the 0.4 can't reach 10 minutes:** its limit is path length, not melting. More flow and heat help little (25 → 35 mm³/s: 16:44 → 16:26 at 0.28 mm), and 600 vs 800 mm/s makes no difference because the curvy hull never reaches top speed. What helps is 0.32 mm layers with extra-wide 0.55 mm lines (fewer passes). 10 minutes on a 0.4 needs a high-flow hotend.
- **Not counted:** the times are print time only. START_PRINT's soak, mesh and nozzle touch come on top, but they're short for a small print in the middle of a hot bed.

## Lithophane

Four processes for lithophanes (images whose thickness is the picture), sorted below the layer heights:

| Profile | Orientation | Test panel 100 × 80 mm, PLA |
|---|---|---|
| `Lithophane 0.12mm @K1 Max Tuned 0.4` | upright | 1 h 49 min; a 150 × 144 mm panel: 4 h 36 min, 50 g |
| `Lithophane Flat 0.08mm @K1 Max Tuned 0.4` | flat, image face on the bed | 1 h 27 min |
| `Lithophane 0.08mm @K1 Max Tuned 0.2` | upright | 7 h 17 min |
| `Lithophane Flat 0.06mm @K1 Max Tuned 0.2` | flat | 5 h 21 min |

- **Upright is the usual way.** The nozzle draws the relief in XY and the layer height sets the vertical resolution. 6 Arachne walls, so a 0.8–3 mm plate is printed entirely as walls that follow the image (no infill lines show in the light). Outer-only 6 mm brim against tipping. Gentle: walls 60/80 mm/s, accelerations 2000–3000. The K1's bed doesn't move in XY, so a tall plate only feels the nozzle.
- **Flat:** the relief is stepped in layers, so the layers are finer. 2 walls, 100% solid core (faster, a flat plate doesn't sway), no brim.
- **All of them:** 100% infill, monotonic solid/top lines, seam at the back, no ironing. The 0.2-nozzle versions run at 60% of the speeds.
- **Filament:** white PLA (`PLA @K1 Max Tuned`).
- **A lamp base or frame on the same plate** would also be printed 100% solid. Print it separately with a normal profile, or give it its own infill in Orca's per-object settings.

## Why the settings are what they are

- **Start G-code** is one `START_PRINT` line. The printer does the rest itself: glass soak, hot Z re-home, adaptive mesh, nozzle wipe, load-cell nozzle touch and purge. The stock `T0`, which Klipper doesn't know, and the extra Z moves are removed. START_PRINT gets these parameters (`START_PARAMS` in `make_profiles.py`), for macros that use them:
  - `EXTRUDER_TEMP`, `BED_TEMP`, `CHAMBER_TEMP`: first-layer temperatures and the chamber target.
  - `PROFILE`: the date of these presets (`PRESET_DATE`), so the printer can log which presets sliced the file.
  - `FILAMENT_NAME`, `FILAMENT_TYPE`: the filament preset and its type, e.g. for per-filament PA/flow on the printer.
  - `FIRST_LAYER_HEIGHT`: for a first-layer check.
  - `PRINT_MIN`, `PRINT_MAX`: the corners of the whole first layer, e.g. to put the purge line outside the print.
  - `NOZZLE`, `PLATE`: the nozzle size and the plate type, so the printer can refuse a wrong nozzle or plate before heating.

  A Klipper/Kalico macro ignores parameters it doesn't read, so a `START_PRINT` that only takes the temperatures works unchanged. `PROFILE`, `FILAMENT_NAME`, `FILAMENT_TYPE` and `PLATE` are in double quotes, because names like `Textured PEI Plate` contain spaces (Klipper removes the quotes); so filament and plate names must not contain `"`.
- **Layer progress:** every layer sends `SET_PRINT_STATS_INFO`, so Fluidd and the screen show layer X/Y and "pause at layer" works.
- **Object labels are on.** The adaptive bed mesh reads them.
- **Acceleration:** outer wall 4000, top surfaces 2500–3000, inner walls and infill 6000, travel 12000. The input shaper result (X 3hump_ei 79.2 Hz, Y mzv 44 Hz) gives crisp corners up to roughly 4600 (X) / 5700 (Y) mm/s², so what you see stays below that; rounding inside the part doesn't show, and travel extrudes nothing.
- **Speeds avoid the frame's vibration peaks:** a Shake&Tune vibration profile (CoreXY motors A/B, 2–400 mm/s) showed peaks at 270 and 319 mm/s and a quiet machine below ~250 mm/s, so infill, solid infill and gap fill on the 0.4 run at 240 mm/s (were 270/250/250).
- **Jerk is 0**, so Orca no longer overrides the printer's corner velocity of 5 (the value the shaper was tuned with). The stock Creality profile forced 20.
- **Arc fitting is off.** Klipper's `[gcode_arcs]` resolution is 1 mm, which would turn small circles into visible facets.
- **Filament start G-code:**
  - `MPC_SET` gives Kalico's MPC hotend control the material's density and heat capacity.
  - `M141` sets the temperature at which the chamber fan kicks in: PLA 35 °C, PETG 40 °C, ABS/ASA 60 °C (so the chamber stays warm).
  - `SET_PRESSURE_ADVANCE`, the file's only PA command, with a value per nozzle when one is known (see *Learned PA and flow from the printer* below). Orca's own *Pressure advance* switch is off on purpose, so Orca adds no second PA command; the *Pressure advance* field shows the default value.
- **PLA filaments don't slow down the outer wall** for the minimum layer time ("Don't slow down outer walls"): on small parts the slow-down made the outer wall change speed from layer to layer (52–159 mm/s on a 30 mm cube), which shows as horizontal bands. Only the inner features slow down now.
- **PETG** uses what printed your good Benchy: 250 °C nozzle, 70 °C bed, flow 0.99. PA is 0.046, from your PA test.
- **0.2 nozzle:** Arachne walls, and gap fill only on top and bottom surfaces. Orca 2.4.2's gap fill between walls fails on some models at 0.06 and 0.08 mm layers with this nozzle.

## Learned PA and flow from the printer (optional)

If your printer keeps the PA and flow it has measured per filament and nozzle (a filament store with a `FILAMENT_STORE_EXPORT` command), the generator can merge them into the presets. It reads them from a file, never from the network. Without the file nothing changes: the committed presets are generated without one, from the tables in `make_profiles.py`.

1. In the printer's console: `FILAMENT_STORE_EXPORT`. It writes `filament_store_export.json` into the config folder.
2. Download it to `learned/filament_store_export.json` in this repo, either in Fluidd/Mainsail (the config files → *Download*) or with
   `curl -fsS --create-dirs -o learned/filament_store_export.json http://<printer>:7125/server/files/config/filament_store_export.json`.
3. `python3 make_profiles.py` (or `python3 make_profiles.py --learned PATH` for a file elsewhere), then re-import the zip in Orca. It prints how many values were merged, and a warning for each one it skipped.

The file looks like `{"version": 1, "exported": "2026-12-20", "filaments": {"PETG_Rapid_@K1_Max_Tuned|0.6": {"pa": 0.052, "flow": 0.97}}}`: the key is the filament preset name with spaces as `_`, then `|` and the nozzle. A key without `|<nozzle>` means the 0.4 nozzle.

What the generator does with it:

- **PA per nozzle** goes into the filament start G-code: one `SET_PRESSURE_ADVANCE` line, e.g. `SET_PRESSURE_ADVANCE ADVANCE={if nozzle_diameter[0]==0.6}0.052{else}0.046{endif}`. The `else` value is the learned 0.4 PA, or the table value when there is none; the filament's *Pressure advance* field shows the same value.
- **Flow is shown, not applied.** The learned flow goes only into the filament's notes (e.g. `0.4 nozzle: PA 0.05, flow 0.96 (printer applies M221 S104.2)`); the flow ratio stays the table value. If your printer applies its learned flow itself at print start, set the filament's flow ratio to 1 in Orca, or the flow is corrected twice.
- Values outside PA 0–0.2 or flow 0.8–1.2, unknown nozzles and broken entries are skipped with a warning. A file that isn't an export at all stops the generator before it writes anything.
- Filaments in the export that have no preset here are listed and skipped; the generator never creates presets from the export.
- If you make your own filament from these presets and replace its filament start G-code, keep the `SET_PRESSURE_ADVANCE` line.
- If you commit presets generated from an export, commit the export too: the tests regenerate with it.

## Still needs calibrating (Orca → Calibration menu)

- **Pressure advance for each nozzle size.** The PA values are for the 0.4 nozzle, and every nozzle uses them until you have better ones. Calibrate the other nozzles and merge them with the export above, or edit the `SET_PRESSURE_ADVANCE` line of the filament start G-code.
- **Max volumetric speed.** The starting values are PLA 20, PETG 12 (Rapid 14), ABS/ASA 16 mm³/s. PETG Rapid at 18 mm³/s left gaps on the second layer of big flat parts (the first layer is slow, so it looks perfect), so PETG was lowered to safe values. These, not the speed settings, are what limit the 0.8 and 1.0 nozzles, so the Orca max-flow test is worth doing if you use those nozzles a lot.
- **Flow ratio** for each filament brand.

## Testing

Every Balanced process, the tiers on every nozzle, and the Fast tier on a large block were sliced on a 3DBenchy with the Orca 2.4.2 command-line slicer, using the full inherited settings, as were all 12 filaments. All sliced with the correct layer heights, line widths, first layers, temperatures and object labels. The GUI import itself hasn't been tried.

## Changing things

`make_profiles.py` regenerates everything: run `python3 make_profiles.py` in the repo folder (Python 3 standard library only). It rewrites `machine/`, `process/`, `filament/`, `K1Max-Tuned-OrcaSlicer-profiles.zip` and the per-nozzle zips in `releases/` in place, and deletes preset JSON it no longer generates (other files are left alone). `python3 make_profiles.py OUT_DIR` writes the same into another folder instead. All the per-nozzle values are in the `NOZZLES` table at the top, and the per-material values are in `MATERIALS`.

The output is deterministic: the same inputs always give the same JSON and byte-identical zips (fixed dates and file modes, fixed order), so a diff shows only what really changed.

`base/creality_k1max.json` is a frozen snapshot of Creality's three *K1 Max* system printers (0.4, 0.6 and 0.8 nozzle, the whole inherits chain of Orca 2.3.2), minus the keys our printers set themselves (`MACHINE_OVERRIDE_KEYS`). The printers are built from it, and the generator never reads your local Orca install, so an Orca update can't change them silently. Update the snapshot only by hand, on purpose, and regenerate.

Commit the regenerated JSON and zips together with any change to `make_profiles.py`. The tests regenerate everything in memory and fail if the committed JSON, the main zip or a `releases/` zip differ from it:

```
python3 -I -m unittest discover -s tests -t .
```
