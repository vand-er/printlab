"""Sheet drying rack: one comb, printed twice.

A wall standing on a wide foot, with a row of slots that all lean toward the comb's front
end (+x). Each sheet stands in a slot on its long edge, across both combs; it falls forward
until its back rests on the mouth edge of the slot's front wall, about 20° from vertical, so
its wet print face touches nothing. An arrow embossed on the foot
points the way the slots lean, so both combs are set facing the same way. Prints standing on
its foot, slots up. PETG.
"""

import math
from dataclasses import dataclass

from build123d import Align, Box, Part, Plane, Polygon, Pos, extrude


@dataclass(frozen=True)
class Params:
    slot_count: int = 10  # one print run of sheets
    slot_width: float = 4.0  # mm, across the slot; a floppy sheet drops in
    slot_pitch: float = 15.0  # mm, along the comb; keeps wet sheets well apart
    slot_depth: float = 25.0  # mm, floor to the comb's top, vertical
    lean: float = 12.0  # degrees from vertical, tops toward the front end (the user)
    mouth_chamfer: float = 1.0  # mm, each slot mouth edge, so a sheet finds the slot
    slot_floor: float = 5.0  # mm above the table
    end_wall: float = 5.0  # mm, thinnest end tooth; sets the comb's length, about 155 mm
    wall_thickness: float = 8.0  # mm, across the comb; stiff enough for sheets of paper
    foot_width: float = 40.0  # mm, across the comb, so a full rack can't tip sideways
    foot_thickness: float = 3.0  # mm, 15 layers: stiff enough not to curl off the table
    arrow_length: float = 40.0  # mm, about a quarter of the comb: seen at a glance
    arrow_shaft_width: float = 3.0  # mm, several extrusion widths, so it prints solid
    arrow_head_width: float = 10.0  # mm, well over the shaft, so the head reads as a point
    arrow_head_length: float = 12.0  # mm, about the head's width: a plain arrowhead
    arrow_height: float = 0.6  # mm embossed above the foot, three layers


def build(p: Params = Params()) -> Part:
    tilt = math.radians(p.lean)
    across = p.slot_width / math.cos(tilt)  # the slot's width along the comb
    run = p.slot_depth * math.tan(tilt)  # how far a slot shifts forward, floor to top
    span = (p.slot_count - 1) * p.slot_pitch + across + run
    length = span + 2 * p.end_wall
    top = p.slot_floor + p.slot_depth
    c_along, c_down = p.mouth_chamfer * math.sin(tilt), p.mouth_chamfer * math.cos(tilt)

    outline = [(0, 0), (0, top)]
    for i in range(p.slot_count):
        back = p.end_wall + i * p.slot_pitch  # the slot's rear wall at the floor
        rear_top, front_top = back + run, back + run + across
        outline += [
            (rear_top - p.mouth_chamfer, top),
            (rear_top - c_along, top - c_down),
            (back, p.slot_floor),
            (back + across, p.slot_floor),
            (front_top - c_along, top - c_down),
            (front_top + p.mouth_chamfer, top),
        ]
    outline += [(length, top), (length, 0)]
    wall = extrude(Plane.XZ * Polygon(*outline, align=None), amount=p.wall_thickness / 2, both=True)

    foot = Pos(length / 2, 0, 0) * Box(
        length, p.foot_width, p.foot_thickness, align=(Align.CENTER, Align.CENTER, Align.MIN)
    )

    tail = length / 2 - p.arrow_length / 2
    neck = tail + p.arrow_length - p.arrow_head_length
    shaft, head = p.arrow_shaft_width / 2, p.arrow_head_width / 2
    arrow_outline = [
        (tail, -shaft), (neck, -shaft), (neck, -head), (tail + p.arrow_length, 0),
        (neck, head), (neck, shaft), (tail, shaft),
    ]
    beside = p.wall_thickness / 2 + (p.foot_width - p.wall_thickness) / 4  # middle of the foot
    arrow = extrude(
        Plane.XY.offset(p.foot_thickness) * Pos(0, beside) * Polygon(*arrow_outline, align=None),
        amount=p.arrow_height,
    )
    return wall + foot + arrow
