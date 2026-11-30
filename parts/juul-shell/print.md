# How to print the JUUL shell

1. **Preset:** `fastclear`, already in Bambu Studio (0.20 mm Standard base, 5 walls, 5 mm brim, Arachne walls).
2. **Printer:** Bambu Lab X1 Carbon, 0.4 mm nozzle.
3. **Filament:** OVERTURE High Speed PETG, Transparent, on the Generic PETG profile. Check the spool label matches the new formula (230–260 °C, bed 65–70 °C).
4. **Plate:** Textured PEI. On smooth PEI, use glue stick so PETG doesn't tear the sheet.
5. **Orientation:** upright, the narrow dock end on the plate. No supports.
6. **Print dialog:** bed leveling on; timelapse off.
7. **Slicer toolpath check:** the 0.4 mm top walls show as one line, not a gap.

**After printing:**
- Cut the brim flush with the bottom. A leftover lip stops it sitting in the charging cradle.
- Scrape and blow out the inside of the top 15 mm, the pod's air inlet. Don't sand inside.

Expect about 6 g and 30 to 45 minutes (estimated from the model; Bambu Studio shows the real time once sliced).

For clarity, 0.2 mm layers beat 0.1 mm (`docs/research/overture-hs-petg.md`), so `superclear` is not the clearer choice.

```slice
process: fastclear
filament: Overture PETG transparent @Bambu Lab X1 Carbon 0.4 nozzle
plate: Textured PEI Plate
stl: out/juul-shell.stl
```
