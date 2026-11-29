"""Crib foot: a leg glued under a baby-cradle corner post, with a snap-off guide sleeve.

Print four. Glue face up. The C-shaped sleeve rises past the glue face to locate the post,
then snaps off at three tabs on the bed. Its open side faces the crib's centre, past the walls.
PLA, indoor toy.
"""

import math
from dataclasses import dataclass

from build123d import Align, Box, Cone, Cylinder, Part, Plane, Polygon, Pos, Rot, extrude


@dataclass(frozen=True)
class Params:
    post_radius: float = 3.5  # mm, baby-cradle corner post
    leg_height: float = 20.0  # mm, bed to glue face
    post_clearance: float = 0.3  # mm, sleeve to post; covers the crib's ~0.2 mm first-layer spread
    leg_gap: float = 0.8  # mm, sleeve to leg below the glue face, so the two never fuse
    taper_height: float = 0.7  # mm, bore narrows above the glue face; steeper than 45 degrees
    sleeve_wall: float = 0.8  # mm
    sleeve_rise: float = 6.0  # mm the sleeve stands above the glue face
    opening_angle: float = 130.0  # degrees left open toward the crib centre, clear of its walls
    opening_direction: float = 225.0  # degrees; the crib centre, seen from a +x +y post
    tab_count: int = 3  # snap-off tabs, leg to sleeve, on the bed
    tab_width: float = 0.8  # mm, about two extrusion lines
    tab_height: float = 0.76  # mm, first layer + two 0.28 layers
    tab_embed: float = 0.2  # mm each tab reaches into leg and sleeve


def build(p: Params = Params()) -> Part:
    bottom = (Align.CENTER, Align.CENTER, Align.MIN)
    leg = Cylinder(p.post_radius, p.leg_height, align=bottom)

    bore_low = p.post_radius + p.leg_gap
    bore_high = p.post_radius + p.post_clearance
    outer = bore_low + p.sleeve_wall
    height = p.leg_height + p.sleeve_rise
    taper_top = p.leg_height + p.taper_height

    sleeve = Cylinder(outer, height, align=bottom)
    sleeve -= Cylinder(bore_low, p.leg_height, align=bottom)
    sleeve -= Pos(0, 0, p.leg_height) * Cone(bore_low, bore_high, p.taper_height, align=bottom)
    sleeve -= Pos(0, 0, taper_top) * Cylinder(bore_high, height - taper_top, align=bottom)

    reach = 2 * outer
    half = p.opening_angle / 2
    wedge = [(0, 0)] + [
        (reach * math.cos(math.radians(a)), reach * math.sin(math.radians(a)))
        for a in (p.opening_direction - half, p.opening_direction, p.opening_direction + half)
    ]
    sleeve -= extrude(Plane.XY * Polygon(*wedge, align=None), amount=height)

    body = leg + sleeve
    tab_inner = p.post_radius - p.tab_embed
    tab_length = bore_low + p.tab_embed - tab_inner
    spread = (360 - p.opening_angle) / p.tab_count
    first = p.opening_direction + half + spread / 2
    for i in range(p.tab_count):
        tab = Pos(tab_inner + tab_length / 2, 0, 0) * Box(
            tab_length, p.tab_width, p.tab_height, align=bottom
        )
        body += Rot(0, 0, first + i * spread) * tab
    return body
