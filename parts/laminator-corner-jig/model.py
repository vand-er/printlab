"""Laminator corner jig: a flat L on the laminator's front feed table that squares each sheet.

Jig frame: z = 0 is the feed table's top face, y = 0 its front edge with the table on +y,
and x runs along the front arm from its left end. The front arm reaches past the front edge
to carry the screws; each screw runs down in front of the edge into a nut held in a Jaw
(`laminator-jig-jaw`), which draws up under the edge. Prints lying flat, the face that rests
on the feed table down.

The side arm lies along the feed table's left edge (x = 0 at its outer face), away from the
crank, at 90° to the rollers. The arms' inside faces are the working faces the sheet sits
against. Each arm is pocketed from the top where no load runs, between a full-length wall
behind its working face, an outer wall and ribs; the corner and the arm around each screw hole
stay solid.
"""

import math
from dataclasses import dataclass

from build123d import Align, Box, Cylinder, Part, Pos

# How far a pocket cut runs past the top face it opens, in mm, so no skin is left.
CUT_OVERRUN = 0.5


@dataclass(frozen=True)
class Params:
    arm_length: float = 200.0  # mm, each arm; spec #36: about 200 mm, along most of a Letter edge
    arm_width: float = 24.0  # mm, front arm's front face to the face the sheet sits against
    side_arm_width: float = 16.0  # mm, side arm's outer face to its working face; stiff, stays straight
    arm_height: float = 6.0  # mm, arm thickness on the feed table: a tall stop for a sheet, a stiff arm
    working_wall: float = 3.0  # mm, solid behind each working face its full length, so it stays straight
    outer_wall: float = 2.0  # mm, each arm's outer wall around its pockets; over the 1.2 mm minimum
    pocket_floor: float = 1.2  # mm under each pocket: the 1.2 mm minimum wall, six 0.2 mm layers
    rib_width: float = 2.0  # mm, ribs across each arm between pockets; over the 1.2 mm minimum
    rib_pitch: float = 40.0  # mm, at most this far between ribs, so the walls can't bow apart
    screw_block: float = 20.0  # mm of solid arm centred on each screw hole: the fit slice's length (spec #36)
    arm_overhang: float = 12.0  # mm the front arm reaches past the feed table edge, over the screws
    screw_x: tuple[float, ...] = (40.0, 160.0)  # mm along the front arm; spaced to stop the jig turning
    screw_ahead: float = 6.0  # mm, screw axis in front of the feed table's front edge
    edge_min: float = 1.0  # mm, thinnest feed table edge the Jaws close on; spec #36
    edge_max: float = 6.0  # mm, thickest; spec #36. Sets the shortest screw (laminator-jig-jaw)
    screw_d: float = 5.0  # mm, M5 socket head cap screw (ISO 4762); spec #36
    screw_free_fit: float = 0.5  # mm over screw_d: ISO 273 medium free fit, 5.5 mm for M5
    screw_head_d: float = 8.5  # mm, ISO 4762 M5 head diameter
    screw_length: float = 20.0  # mm, from the kit's 6-35 mm range: through the nut at edge_max
    nut_flats: float = 8.0  # mm across flats, ISO 4032 M5 hex nut
    nut_height: float = 4.7  # mm, ISO 4032 M5 (DIN 934 nuts are 4.0, and fit too)
    hole_clearance: float = 0.2  # mm on the diameter; CLAUDE.md until hole-gauge is measured


def screw_hole_d(p: Params) -> float:
    """The screw holes' diameter: free fit plus the repo's hole clearance."""
    return p.screw_d + p.screw_free_fit + p.hole_clearance


def pocket_spans(start: float, end: float, solid: list[tuple[float, float]], p: Params):
    """(from, to) of each pocket along an arm from `start` to `end`, skipping the `solid`
    stretches, with ribs at most `rib_pitch` apart between pockets."""
    spans, at = [], start
    for a, b in sorted(solid) + [(end, end)]:
        gap = min(a, end) - at
        if gap > p.rib_width:  # room for a pocket
            count = math.ceil(gap / p.rib_pitch)
            length = (gap - (count - 1) * p.rib_width) / count
            starts = (at + i * (length + p.rib_width) for i in range(count))
            spans += [(s, s + length) for s in starts]
        at = max(at, b)
    return spans


def _pocket(x: tuple[float, float], y: tuple[float, float], p: Params) -> Part:
    """A pocket open on the top face, over `pocket_floor`."""
    depth = p.arm_height - p.pocket_floor + CUT_OVERRUN
    return Pos(x[0], y[0], p.pocket_floor) * Box(
        x[1] - x[0], y[1] - y[0], depth, align=(Align.MIN, Align.MIN, Align.MIN)
    )


def front_arm(p: Params = Params()) -> Part:
    """The front arm with its screw holes and pockets, in the jig frame. It runs under the side
    arm, so its working face is a full `arm_length` past the side arm's. The corner under the
    side arm and `screw_block` around each screw hole stay solid."""
    length = p.side_arm_width + p.arm_length
    arm = Pos(0, -p.arm_overhang, 0) * Box(
        length,
        p.arm_width,
        p.arm_height,
        align=(Align.MIN, Align.MIN, Align.MIN),
    )
    for x in p.screw_x:
        arm -= Pos(x, -p.screw_ahead, 0) * Cylinder(
            screw_hole_d(p) / 2, p.arm_height, align=(Align.CENTER, Align.CENTER, Align.MIN)
        )
    blocks = [(x - p.screw_block / 2, x + p.screw_block / 2) for x in p.screw_x]
    across = (-p.arm_overhang + p.outer_wall, working_face_y(p) - p.working_wall)
    for span in pocket_spans(p.side_arm_width, length - p.outer_wall, blocks, p):
        arm -= _pocket(span, across, p)
    return arm


def working_face_y(p: Params) -> float:
    """y of the front arm's working face, the one the sheet's leading edge sits against."""
    return p.arm_width - p.arm_overhang


def front_arm_section(p: Params, length: float) -> Part:
    """`length` mm of the front arm centred on its first screw hole, in the jig frame."""
    window = Pos(p.screw_x[0], 0, 0) * Box(length, 2 * p.arm_width, 2 * p.arm_height)
    return front_arm(p) & window


def side_arm(p: Params = Params()) -> Part:
    """The side arm, along the feed table's left edge at 90° to the front arm; its working face
    (+x) runs `arm_length` back from the front arm's. Pocketed past the front arm's working face."""
    arm = Pos(0, -p.arm_overhang, 0) * Box(
        p.side_arm_width,
        p.arm_width + p.arm_length,
        p.arm_height,
        align=(Align.MIN, Align.MIN, Align.MIN),
    )
    across = (p.outer_wall, p.side_arm_width - p.working_wall)
    start = working_face_y(p)
    for span in pocket_spans(start, start + p.arm_length - p.outer_wall, [], p):
        arm -= _pocket(across, span, p)
    return arm


def build(p: Params = Params()) -> Part:
    """The L, lying flat as printed: the face that rests on the feed table down."""
    return front_arm(p) + side_arm(p)
