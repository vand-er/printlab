# Laminator jig Jaw: how to print it

The Jaw is usually printed on another part's plate: one with the Fit slice (`../laminator-jig-fit-slice/print.md`), two with the jig (`../laminator-corner-jig/print.md`). To print Jaws on their own:

## Print

- **File:** `out/laminator-jig-jaw.stl`. In Bambu Studio, right-click → Clone to **2** copies for the jig, or keep **1** for the Fit slice.
- **Preset:** system process `0.20mm Standard @BBL X1C`. No supports.
- **Filament:** OVERTURE High Speed PETG.
- **Plate:** Textured PEI.
- **Orientation:** as exported: on its side, hook profile flat on the bed, screw hole and nut pocket running sideways with their pointed roofs up. Don't rotate it.
- **Print dialog:** flow calibration on; timelapse off.
- **Expected:** about 2.4 g PETG each (solid); about 10 min each (estimated; Bambu Studio's figure is the real one).
- **Hardware:** per Jaw, one M5 hex nut and one M5 socket head cap screw, **M5 x 20**, from the kit. 20 mm runs through the whole nut at a 6 mm edge.

```slice
process: 0.20mm Standard @BBL X1C
filament: Overture PETG transparent @Bambu Lab X1 Carbon 0.4 nozzle
plate: Textured PEI Plate
stl: out/laminator-jig-jaw.stl
```

## Fit it

1. Push the nut up into the hex pocket from below. It should go in by hand and not turn.
2. Hold the Jaw under the feed table's front edge: lip under the table, front leg against the edge's front face.
3. Drop the screw down through the jig's (or Fit slice's) screw hole into the nut, and tighten with a hex key until the edge is held.
