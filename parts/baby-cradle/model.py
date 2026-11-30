"""Baby cradle (crib look): a slatted tub that holds a 155 x 100 x 35 mm pillow snugly.

PLA, indoor toy: no heat or constant load, so the PETG/ASA rule does not apply.
Prints flat, opening up, without supports: slat tops are pointed so no face overhangs.
"""

import math
from dataclasses import dataclass

from build123d import Align, Box, Cone, Cylinder, Part, Plane, Polygon, Pos, extrude


@dataclass(frozen=True)
class Params:
    pillow_length: float = 155.0  # mm
    pillow_width: float = 100.0  # mm
    clearance: float = 0.5  # mm per side, pillow to wall
    wall: float = 0.87  # mm, two loops (0.42 outer + 0.45 inner); not load-bearing
    floor: float = 1.04  # mm, 0.2 first layer + three 0.28 layers
    wall_height: float = 66.0  # mm, bed to rim; 30 mm above the pillow, toy scale for a 13 cm baby
    slat_width: float = 14.0  # mm, gap between bars (real crib gap scaled to the baby)
    slat_pitch: float = 22.0  # mm, gap to gap; leaves 8 mm bars
    slat_bottom: float = 38.0  # mm above the bed, just over the pillow top; solid below
    slat_shoulder: float = 48.0  # mm, where the pointed top starts
    slat_point_angle: float = 60.0  # degrees from horizontal; above 45 needs no support
    slat_end_margin: float = 8.0  # mm, solid wall kept at each corner
    floor_ledge: float = 10.0  # mm of floor kept around the pocket edge; the rest is open
    floor_slat_count: int = 3  # mattress slats across the opening
    floor_slat_width: float = 8.0  # mm
    post_radius: float = 3.5  # mm
    post_height: float = 74.0  # mm, bed to the start of the finial
    finial_height: float = 6.0  # mm, cone on top of each post
    finial_tip_radius: float = 0.6  # mm, flat tip; a sharp apex meshes non-watertight
    post_gap: float = 0.2  # mm, post surface to the pocket corner


def _prism(plane: Plane, pts, thickness: float) -> Part:
    return extrude(plane * Polygon(*pts, align=None), amount=thickness / 2, both=True)


def build(p: Params = Params()) -> Part:
    inner_x = p.pillow_length + 2 * p.clearance
    inner_y = p.pillow_width + 2 * p.clearance
    outer_x, outer_y = inner_x + 2 * p.wall, inner_y + 2 * p.wall
    bottom = (Align.CENTER, Align.CENTER, Align.MIN)

    body = Box(outer_x, outer_y, p.wall_height, align=bottom)
    body -= Pos(0, 0, p.floor) * Box(inner_x, inner_y, p.wall_height, align=bottom)

    window_x, window_y = inner_x - 2 * p.floor_ledge, inner_y - 2 * p.floor_ledge
    body -= Box(window_x, window_y, p.floor, align=bottom)
    gap = window_x / (p.floor_slat_count + 1)
    for i in range(p.floor_slat_count):
        x = -window_x / 2 + (i + 1) * gap
        body += Pos(x, 0, 0) * Box(p.floor_slat_width, window_y, p.floor, align=bottom)

    half = p.slat_width / 2
    apex = p.slat_shoulder + half * math.tan(math.radians(p.slat_point_angle))
    opening = [(-half, p.slat_bottom), (half, p.slat_bottom), (half, p.slat_shoulder),
               (0, apex), (-half, p.slat_shoulder)]
    across_x = Plane(origin=(0, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
    for plane, span, cut_depth in ((Plane.XZ, outer_x, outer_y), (across_x, outer_y, outer_x)):
        bar = p.slat_pitch - p.slat_width
        count = int((span - 2 * p.slat_end_margin + bar) // p.slat_pitch)
        for i in range(count):
            centre = (i - (count - 1) / 2) * p.slat_pitch
            body -= _prism(plane, [(centre + u, v) for u, v in opening], cut_depth + p.wall)

    offset = p.post_radius / math.sqrt(2) + p.post_gap  # keeps the post out of the pocket
    for sx in (-1, 1):
        for sy in (-1, 1):
            at = Pos(sx * (inner_x / 2 + offset), sy * (inner_y / 2 + offset), 0)
            body += at * Cylinder(p.post_radius, p.post_height, align=bottom)
            finial = Cone(p.post_radius, p.finial_tip_radius, p.finial_height, align=bottom)
            body += at * Pos(0, 0, p.post_height) * finial
    return body
