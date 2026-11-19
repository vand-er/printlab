"""JUUL shell: a replacement outer shell for a JUUL battery.

The internals slide in from the open bottom; the pod plugs into the open top,
where a bump on each narrow side clicks it in place. The body has thicker walls;
the pod section at the top tapers smoothly to thin walls, close to a stock JUUL.
A V notch in both wide faces leaves room to grip the pod. Print upright, open
bottom on the plate.

Sizes come from calipers; see measurements.md for sources and print history.
"""

from dataclasses import dataclass

from build123d import (
    Keep,
    Part,
    Plane,
    Polygon,
    Pos,
    Rectangle,
    Sphere,
    extrude,
    loft,
    mirror,
    split,
)


@dataclass(frozen=True)
class Params:
    inner_width: float = 14.0  # mm, caliper: rubber seal atop the internals
    inner_depth: float = 6.0  # mm, caliper: rubber seal atop the internals
    height: float = 80.82  # mm, measured
    clearance: float = 0.1  # mm per side; fit strip: 14.2 x 6.2 inside fit best
    wall: float = 1.6  # mm, body; 1.2 bent by hand, 2.0 too bulky
    pod_wall: float = 0.4  # mm, pod section; one perimeter, as on a stock JUUL
    pod_length: float = 5.0  # mm, thin section: top down to the notch's flat bottom
    taper_length: float = 20.0  # mm, long gradual slope from wall to pod_wall
    notch_depth: float = 5.0  # mm; slopes are 45 degrees, so also each slope's width
    notch_flat: float = 5.0  # mm, flat bottom of the V notch
    bump_from_top: float = 10.0  # mm, top edge to bump centre
    bump_diameter: float = 2.0  # mm, where the bump meets the wall
    bump_tip_gap: float = 13.2  # mm between bump tips: 0.5 mm bumps, as in the fit strip


def build(p: Params = Params()) -> Part:
    ix = p.inner_width + 2 * p.clearance
    iy = p.inner_depth + 2 * p.clearance
    body_top = p.height - p.pod_length - p.taper_length
    pod_bottom = p.height - p.pod_length

    def ring(z: float, wall: float):
        return Plane.XY.offset(z) * Rectangle(ix + 2 * wall, iy + 2 * wall)

    outer = loft(
        [ring(0, p.wall), ring(body_top, p.wall), ring(pod_bottom, p.pod_wall), ring(p.height, p.pod_wall)],
        ruled=True,
    )
    cavity = extrude(Rectangle(ix, iy), amount=p.height)
    shell = outer - cavity

    # V notch through both wide faces, slopes carried 1 mm above the top
    half_flat, top, over = p.notch_flat / 2, p.height, 1.0
    notch = Polygon(
        (-(half_flat + p.notch_depth + over), top + over),
        (-half_flat, top - p.notch_depth),
        (half_flat, top - p.notch_depth),
        (half_flat + p.notch_depth + over, top + over),
        align=None,
    )
    shell -= extrude(Plane.XZ * notch, amount=iy + 2 * p.wall, both=True)

    # Bump: a spherical cap standing proud of the inside face to reach bump_tip_gap
    face = ix / 2
    height = face - p.bump_tip_gap / 2
    half = p.bump_diameter / 2
    radius = (half**2 + height**2) / (2 * height)
    ball = Pos(p.bump_tip_gap / 2 + radius, 0, p.height - p.bump_from_top) * Sphere(radius)
    # Cut half a pod wall deep so no face is coplanar with the inside. Build the +X
    # bump and mirror it: the sphere's seam sits on its +X side, which breaks a -X cap.
    bump = split(ball, Plane.YZ.offset(face + p.pod_wall / 2), keep=Keep.BOTTOM)
    return shell + bump + mirror(bump, Plane.YZ)
