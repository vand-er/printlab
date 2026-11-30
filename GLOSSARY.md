# printlab

Agent-designed functional parts printed on a Bambu X1C. The first part is a clamp that holds a cart onto a battery whose threaded connection is broken.

## Language

### The assembly being repaired

**Cart**:
The disposable cartridge that screws onto the battery through a 510 threaded connection.
_Avoid_: Cartridge, tank, pod

**Battery**:
The rechargeable power unit the cart sits on.
_Avoid_: Pen, mod, base

**Seat**:
The joint where the cart's contact meets the battery's contact pin. In this repair its threads are stripped, so it only conducts while something presses the cart down.
_Avoid_: Connection, threads, joint

**Preload**:
The constant axial force pressing the cart into the seat. The clamp exists to supply it.
_Avoid_: Tension, pressure, grip

### The clamp

**Clamp**:
The printed part that holds the cart seated on the battery and supplies the preload. It detaches by hand and works with any cart.
_Avoid_: Holder, adapter, coupler

**Cradle**:
The clamp's fixed back half. It spans the seat and guides the cart into line with the battery, so the pair sits straight as if threaded.
_Avoid_: Spine, rail, guide

**Collar**:
A hinged ring on the cradle that clicks shut around the battery (the battery collar) or the cart (the cart collar). The battery collar closes first.
_Avoid_: Clip, ring, clamshell

**Door**:
The hinged half of a collar, which swings open and is held shut by the latch.
_Avoid_: Lid, flap

**Latch**:
The hook that snaps a collar shut and holds it closed until its tab is pressed.
_Avoid_: Clasp, catch, lock

**Keeper**:
The ramped block on a collar's fixed half that the latch's hook rides over and snaps behind.
_Avoid_: Catch, strike

**Pin**:
The separate rod pushed through a joint's knuckles after printing, which the joint turns on.
_Avoid_: Axle, rod

**Pin cap**:
The printed disc pressed onto a linkage Pin's outer end, which keeps the Pin from sliding out.
_Avoid_: Retainer, washer

**Lever**:
The part that, flipped past centre with a snap, pulls the cart collar down a fixed distance and so sets the preload. It is flipped last and released first.
_Avoid_: Cam, buckle, toggle

**Link**:
The bar from the lever to the cart collar, which pulls the collar down as the lever goes over centre.
_Avoid_: Rod, arm

**Stroke**:
How far the lever pulls the cart collar down, measured with the lever locked flat.
_Avoid_: Travel, throw

### Test prints

**Test plate**:
The first print: collar samples at three bores each, so the bores are chosen by feel before anything else is printed.
_Avoid_: Test print, gauge

**Fit slice**:
A thin printed section of a part, cut where it meets a machine or the table, printed to check fit before the whole part.
_Avoid_: Test slice, test piece

**Lever strip**:
The second print: three small clamps built at the chosen bores, one per stroke, so the stroke is chosen on the real cart and battery.
_Avoid_: Stroke test

**Pin strip**:
The print that chooses the Pin's holes: rows of vertical and horizontal holes in a PETG strip, judged by hand with offcuts of the filament that become the Pins.
_Avoid_: Pin gauge

**Gap strip**:
Battery collar samples with print-in-place hinges at four gaps, to choose the smallest gap that turns and snaps.
_Avoid_: Gap test

### Sticker bench

**Sheet**:
A printed Letter-size sheet of sticker vinyl, from the printer until it is laminated.
_Avoid_: Sticker page

**Print face**:
The printed side of a sheet. The other side is its **back**.
_Avoid_: Image side

**Rack**:
The pair of combs that holds sheets upright, apart, while they dry.
_Avoid_: Drying stand, sheet holder

**Comb**:
One of the rack's two identical blocks, with a row of slots.
_Avoid_: Comb block, rack half

**Slot**:
The channel in a comb that one sheet stands in.
_Avoid_: Groove

**Lean**:
The angle every slot tilts from vertical, so each sheet rests on its back, parallel to its neighbours.
_Avoid_: Slant

**Jig**:
The L-shaped stop on the laminator's feed table that every sheet is pushed against, so it feeds square to the rollers.
_Avoid_: Corner guide, corner fence

**Jaw**:
A small hook that a screw draws up under the feed table's front edge, holding the jig in place.
_Avoid_: Edge clip

### Checking and printing

**Blocker**:
A check result that fails the build, such as a wall under the minimum or an overhang the part did not declare.
_Avoid_: Fault

**Warning**:
A check result reported but not failing the build.
_Avoid_: Notice

**Inspection sheet**:
The set of rendered views of a part, from every side, that the user and agent look at before printing.
_Avoid_: Preview, render

**Fit record**:
The one list of clearances every part uses, each value on the diameter and marked as a default or as proven by a named print.
_Avoid_: Clearance table, tolerances

**Proven value**:
A fit-record value confirmed by a named test print; any other value is a default.
_Avoid_: Calibrated

**Sliced file**:
A part sliced by printlab with Bambu's own printer settings and the user's filament preset, ready for the user to send to the printer.
_Avoid_: G-code, project file, 3MF

**Slice check**:
A slice made only to learn a part's grams, time, where supports land and its first-layer islands; the sliced output is discarded.
_Avoid_: Test slice, dry run

**First-layer island**:
One separate region the slicer extrudes in one of a part's first layers, brim included, with its area and the body it belongs to.
_Avoid_: Blob

**Reference print**:
A part that has already printed well, whose first layers a new part's are compared with.
_Avoid_: Baseline, benchmark
