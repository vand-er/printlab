# Laminator corner jig and two Jaws: how to print and fit them

Print the Fit slice first (`parts/laminator-jig-fit-slice/print.md`) and fix any `Params` it shows are wrong, then print this.

## Print

- **Files:** `out/laminator-corner-jig.stl` and `../laminator-jig-jaw/out/laminator-jig-jaw.stl`. Import both onto one plate as separate objects; clone the Jaw to **2** copies.
- **Preset:** system process `0.20mm Standard @BBL X1C`. No supports.
- **Filament:** OVERTURE High Speed PETG.
- **Plate:** Textured PEI.
- **Orientation:** as exported. Jig lying flat, the face that rests on the feed table down; it takes 216 x 224 mm of the bed, its pockets open upward. Jaws on their side, hook profile flat on the bed, screw hole and nut pocket running sideways with their pointed roofs up. Don't rotate any of them.
- **Print dialog:** flow calibration on; timelapse off.
- **Expected:** about 38 g PETG (33.2 g jig, pocketed from the top; 2 x 2.4 g Jaws; solid, less at the preset's infill); about 1 h 40 min (estimated; Bambu Studio's figure is the real one).
- **Hardware:** **2** M5 socket head cap screws, **M5 x 20**, and **2** M5 hex nuts, from the kit. 20 mm runs through the whole nut at a 6 mm edge.

```slice
process: 0.20mm Standard @BBL X1C
filament: Overture PETG transparent @Bambu Lab X1 Carbon 0.4 nozzle
plate: Textured PEI Plate
stl: out/laminator-corner-jig.stl
```

The slice block covers the jig only; add the Jaws' STL in Bambu Studio by hand.

## Fit it

1. Push a nut up into each Jaw's hex pocket from below.
2. Lay the jig on the front feed table: side arm along the feed table's **left** edge, away from the crank; front arm along the front edge, with the screw holes past it.
3. Hold a Jaw under the edge at each hole: lip under the table, front leg against the edge's front face. Drop a screw through each hole into its nut.
4. Square the side arm to the rollers, then tighten both screws with a hex key until the edge is held between Jaws and jig.
5. Push a sheet into the corner: it should sit against both arms, and the jig should not shift.
