# Laminator jig Fit slice and one Jaw: how to print and try them

Print these on 1 December, before the whole jig, to check the Jaw on the real feed table edge.

## Print

- **Files:** `out/laminator-jig-fit-slice.stl` and `../laminator-jig-jaw/out/laminator-jig-jaw.stl`. Import both onto one plate as separate objects, one copy each.
- **Preset:** system process `0.20mm Standard @BBL X1C`. No supports.
- **Filament:** OVERTURE High Speed PETG.
- **Plate:** Textured PEI.
- **Orientation:** as exported. Fit slice lying flat, the face that rests on the feed table down, screw hole upright. Jaw on its side, hook profile flat on the bed, screw hole and nut pocket running sideways with their pointed roofs up. Don't rotate either.
- **Print dialog:** flow calibration on; timelapse off.
- **Expected:** about 6 g PETG for both (3.5 g slice, 2.4 g Jaw, solid); about 25 min (estimated; Bambu Studio's figure is the real one).
- **Hardware:** one M5 socket head cap screw, **M5 x 20**, and one M5 hex nut, from the kit. 20 mm runs through the whole nut at a 6 mm edge; at a 1 mm edge its tip stands about 6 mm below the Jaw.

```slice
process: 0.20mm Standard @BBL X1C
filament: Overture PETG transparent @Bambu Lab X1 Carbon 0.4 nozzle
plate: Textured PEI Plate
stl: out/laminator-jig-fit-slice.stl
```

The slice block covers the Fit slice only; add the Jaw's STL in Bambu Studio by hand.

## Try it on the feed table edge

1. Measure the feed table edge with calipers: its thickness, and the shape of any lip under it.
2. Push the nut up into the Jaw's hex pocket from below. It should go in by hand and not turn.
3. Lay the Fit slice on the feed table with its wide part on the table and the hole past the front edge, beyond the table.
4. Hold the Jaw under the edge: lip under the table, front leg against the edge's front face. Drop the screw through the slice into the nut.
5. Tighten with a hex key until the edge is held between Jaw and slice. Check: the lip sits flat under the table, the leg stops the Jaw turning, and the Jaw's top never meets the slice.
6. Push the slice sideways and backward by hand. It should not shift.

Report the edge thickness, lip shape and anything that didn't fit; they become `edge_min`, `edge_max`, `arm_overhang` or `screw_ahead` in the jig's `Params` (`parts/laminator-corner-jig/model.py`). Reprint the slice after a change, before the whole jig.
