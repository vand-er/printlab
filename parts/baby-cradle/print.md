# How to print the baby cradle

1. **Import the preset once:** Bambu Studio → File → Import → Import Configs → `presets/PLA fast tub.json`.
2. **Printer:** Bambu Lab X1 Carbon, 0.4 mm nozzle.
3. **Process:** PLA fast tub (Bambu's 0.28mm Extra Draft, plus 4 bottom layers to fill the 1.04 mm floor, seam at the back).
4. **Filament:** your PLA's own profile (Bambu PLA Basic, or Generic PLA). Leave its max volumetric speed alone.
5. **Plate:** Textured PEI or Cool Plate, no glue. Wash with dish soap if PLA has lifted before.
6. **Orientation:** as imported: open side up, flat on the bed. No supports.
7. **Print dialog:** bed leveling on; flow dynamics calibration off if this PLA has had its flow dynamics run before; timelapse off.
8. **Speed mode:** Ludicrous, by the user's choice. If walls come out thin or gappy, Standard is the fix.

Expect about 55 g and 45 to 60 minutes (estimated from the model; Bambu Studio shows the real time once sliced).

Draft speeds already run PLA at its flow limit (21 mm³/s), so faster speed settings would not shorten this print; the geometry sets the time.

```slice
process: PLA fast tub
filament: Bambu PLA Basic @BBL X1C
plate: Textured PEI Plate
stl: out/baby-cradle.stl
```
