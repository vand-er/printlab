# How to print and fit the crib feet

## Print

1. **Model:** `out/crib-feet.stl`. In Bambu Studio, right-click → Clone → 4 copies, spaced at least 5 mm apart.
2. **Printer:** Bambu Lab X1 Carbon, 0.4 mm nozzle.
3. **Process:** PLA fast tub (`presets/PLA fast tub.json`).
4. **Filament:** your PLA's own profile.
5. **Plate:** Textured PEI or Cool Plate, no glue.
6. **Orientation:** as imported: glue face up, tabs on the bed. No supports.
7. **Print dialog:** bed leveling on; timelapse off.
8. **Speed mode:** Ludicrous, by the user's choice. If the sleeves come out gappy, Standard is the fix.

Expect about 6 g for all four and roughly 15 minutes (estimated; parts this small are limited by layer cooling time, so speed mode changes little).

## Fit

1. Snap nothing off yet. Dry-fit each foot: slide the sleeve up around a corner post, open side toward the crib's centre.
2. Put one small drop of superglue in the middle of the glue face only. Glue near the edge can wick into the sleeve and bond it to the post.
3. Slide it on, press, hold 30 seconds. Do all four with the crib upside down on a flat table so the feet end level.
4. After 10 minutes, twist each sleeve outward to snap its three tabs, then trim any nub at the foot's bottom edge with a knife.

```slice
process: PLA fast tub
filament: Bambu PLA Basic @BBL X1C
plate: Textured PEI Plate
stl: out/crib-feet.stl
```
