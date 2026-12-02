"""Laminator jig Jaw: a hook drawn up under the feed table's front edge by an M5 screw.

Its front leg stands in front of the feed table's front edge, so it can't turn; its lip runs
back under the table. The screw comes down through the jig's front arm into an M5 nut in the
leg's hex pocket, which opens downward; tightening it closes the jaw and the arm on the edge.
Print two, on their side, so the hook profile lies in the layer plane and the lip bends within
layers.

Jaw frame (as fitted): the jig frame of `laminator-corner-jig`, x along the front arm with the
screw axis at x = 0, and the lip's top face at z = 0, against the feed table's underside.
"""

import math
from dataclasses import dataclass

from build123d import Part, Plane, Polygon, Pos, Rot, extrude

from printlab.parts import load_part
from printlab.pinhole import teardrop

jig = load_part("laminator-corner-jig")

# How far a cut runs past the faces it opens, in mm, so no skin is left.
CUT_OVERRUN = 0.5
HEX_SIDES = 6


@dataclass(frozen=True)
class Params:
    width: float = 16.0  # mm along the front arm: the nut's 9.5 mm corners plus walls
    leg_gap: float = 0.2  # mm, front leg to the feed table's edge face
    top_gap: float = 0.5  # mm, front leg below the arm at the thinnest edge, so the screw closes on the edge
    lip_reach: float = 10.0  # mm the lip runs back under the feed table
    lip_thickness: float = 5.0  # mm, load-bearing lip
    shoulder: float = 3.0  # mm of leg above the nut, which the nut pulls up on
    front_wall: float = 2.0  # mm in front of the nut pocket
    roof_angle: float = 45.0  # degrees; the screw hole's pointed roof, printed on its side


def leg_rise(p: Params, jig_params) -> float:
    """How far the front leg stands above the lip's top face."""
    return jig_params.edge_min - p.top_gap


def nut_pocket_flats(jig_params) -> float:
    return jig_params.nut_flats + jig_params.hole_clearance


def nut_pocket_depth(jig_params) -> float:
    return jig_params.nut_height + jig_params.hole_clearance


def jaw_bottom(p: Params, jig_params) -> float:
    """The Jaw's bottom, where the nut pocket opens, below the lip's top face (negative)."""
    return leg_rise(p, jig_params) - p.shoulder - nut_pocket_depth(jig_params)


def shortest_screw(p: Params, jig_params) -> float:
    """The shortest screw that runs from the arm's top through the whole nut, with the Jaw
    closed on the thickest edge, `edge_max`."""
    return jig_params.arm_height + jig_params.edge_max - jaw_bottom(p, jig_params)


def _fitted(p: Params, jig_params) -> Part:
    """The Jaw in its own frame (see the module docstring)."""
    rise = leg_rise(p, jig_params)
    bottom = jaw_bottom(p, jig_params)
    front = -jig_params.screw_ahead - nut_pocket_flats(jig_params) / 2 - p.front_wall
    back = -p.leg_gap
    profile = Polygon(
        (front, bottom),
        (back, bottom),
        (back, -p.lip_thickness),
        (p.lip_reach, -p.lip_thickness),
        (p.lip_reach, 0),
        (back, 0),
        (back, rise),
        (front, rise),
        align=None,
    )
    jaw = extrude(Plane.YZ * profile, amount=p.width / 2, both=True)

    # Screw hole and nut pocket both point their corners along x: up, once printed on its side.
    axis = Pos(0, -jig_params.screw_ahead, bottom - CUT_OVERRUN)
    hole = teardrop(p.roof_angle, jig.screw_hole_d(jig_params) / 2)
    jaw -= axis * extrude(Rot(0, 0, -90) * hole, amount=rise - bottom + 2 * CUT_OVERRUN)
    jaw -= axis * extrude(nut_pocket(jig_params), amount=nut_pocket_depth(jig_params) + CUT_OVERRUN)
    return jaw


def nut_pocket(jig_params) -> Polygon:
    """The hex pocket's outline, flats facing ±x, with a 45° roof on the +x flat so it prints
    on its side without supports."""
    r = nut_pocket_flats(jig_params) / 2
    h = r * math.tan(math.pi / HEX_SIDES)  # half a flat
    return Polygon(
        (r, -h), (r + h, 0), (r, h), (0, 2 * h), (-r, h), (-r, -h), (0, -2 * h), align=None
    )


def on_jig(p: Params, jig_params, edge: float, x: float) -> Part:
    """The Jaw as fitted on the jig's screw at `x`, closed on a feed table edge `edge` mm thick."""
    return Pos(x, 0, -edge) * _fitted(p, jig_params)


JIG_PARAMS = jig.Params()


def build(p: Params = Params(), jig_params=JIG_PARAMS) -> Part:
    """The Jaw on its side as printed: the screw axis along y, the lip toward +x.

    Refuses a jig whose screw is too short to reach through the whole nut at `edge_max`."""
    needed = shortest_screw(p, jig_params)
    if jig_params.screw_length < needed:
        raise ValueError(
            f"a {jig_params.screw_length:g} mm screw is too short: an edge of"
            f" {jig_params.edge_max:g} mm needs {needed:.1f} mm"
        )
    part = Rot(0, -90, 0) * _fitted(p, jig_params)
    lowest = part.bounding_box().min
    return Pos(-lowest.X, -lowest.Y, -lowest.Z) * part
