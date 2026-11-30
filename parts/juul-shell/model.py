"""JUUL shell: a replacement outer shell for a JUUL battery.

The internals slide in from the open bottom; the pod plugs into the open top,
where a bump on each narrow side clicks it in place. The body has thicker walls;
the pod section at the top tapers smoothly to thin walls, close to a stock JUUL.
A V notch in both wide faces leaves room to pinch the pod. A band below the pod
squeezes the rubber seal, holding the internals and sealing the air path; the
bottom narrows to sit in the charging cradle. Print upright, open bottom on the plate.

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
    chamfer,
    extrude,
    fillet,
    loft,
    mirror,
    split,
)

# Selection slack in mm, for picking vertices and edges by coordinate; not dimensions.
VERTEX_MATCH = 1e-6
FACE_MATCH = 1e-3
RIM_BELOW = 0.01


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
    seal_band_from_top: float = 15.0  # mm; patent: pod goes in 14.7, seal top at 15.2
    seal_band_length: float = 5.0  # mm; seal about 3.5 tall, the rest clears the internals
    seal_squeeze: float = 0.05  # mm per side into the 14.0 x 6.0 seal
    dock_outer_width: float = 15.0  # mm; dock patent RE47994, scaled: cradle floor 15.1 x 6.9
    dock_outer_depth: float = 6.8  # mm
    dock_inner_width: float = 13.8  # mm; internals 13.71 x 5.60
    dock_inner_depth: float = 5.7  # mm
    dock_length: float = 4.0  # mm; cradle 2.5 to 3.7 deep
    dock_slope: float = 3.0  # mm, rise from the dock size out to the body
    bottom_chamfer: float = 0.3  # mm, inside lead-in at the plate; first layer spreads
    band_lead_in: float = 0.15  # mm, 45 degree entry under the seal band
    rim_chamfer: float = 0.2  # mm, inner edge along the V notch, half the pod wall
    notch_radius: float = 1.0  # mm, rounds the notch's bottom corners; this PETG is notch-sensitive

def frustum(z: float, x0: float, y0: float, rise: float, x1: float, y1: float) -> Part:
    """A ruled rectangular frustum from x0 x y0 at z to x1 x y1 at z + rise."""
    return loft(
        [Plane.XY.offset(z) * Rectangle(x0, y0), Plane.XY.offset(z + rise) * Rectangle(x1, y1)], ruled=True
    )


def build(p: Params = Params()) -> Part:
    ix = p.inner_width + 2 * p.clearance
    iy = p.inner_depth + 2 * p.clearance
    body_top = p.height - p.pod_length - p.taper_length
    pod_bottom = p.height - p.pod_length

    def ring(z: float, wall: float):
        return Plane.XY.offset(z) * Rectangle(ix + 2 * wall, iy + 2 * wall)

    def dock_ring(z: float):
        return Plane.XY.offset(z) * Rectangle(p.dock_outer_width, p.dock_outer_depth)

    # A zero length, chamfer or radius leaves that feature out (the fit strip is frozen as printed)
    if p.dock_length:
        bottom_rings = [dock_ring(0), dock_ring(p.dock_length), ring(p.dock_length + p.dock_slope, p.wall)]
    else:
        bottom_rings = [ring(0, p.wall)]
    rings = [*bottom_rings, ring(body_top, p.wall), ring(pod_bottom, p.pod_wall), ring(p.height, p.pod_wall)]
    outer = loft(rings, ruled=True)
    cavity = extrude(Rectangle(ix, iy), amount=p.height)
    shell = outer - cavity

    # Dock bottom: the inside narrows to the internals so the thin cradle section keeps a wall
    if p.dock_length:
        dock = Rectangle(ix, iy) - Rectangle(p.dock_inner_width, p.dock_inner_depth)
        shell += extrude(dock, amount=p.dock_length)
        c = p.bottom_chamfer
        dix, diy = p.dock_inner_width, p.dock_inner_depth
        shell -= frustum(0, dix + 2 * c, diy + 2 * c, c, dix, diy)

    # Seal band: a ring inside the cavity that holds the rubber seal atop the internals
    if p.seal_band_length:
        band_z = p.height - p.seal_band_from_top - p.seal_band_length
        sx = p.inner_width - 2 * p.seal_squeeze
        sy = p.inner_depth - 2 * p.seal_squeeze
        band = Plane.XY.offset(band_z) * (Rectangle(ix, iy) - Rectangle(sx, sy))
        shell += extrude(band, amount=p.seal_band_length)
        shell -= frustum(band_z, ix, iy, p.band_lead_in, sx, sy)

    # V notch through both wide faces, slopes carried 1 mm above the top
    half_flat, top, over = p.notch_flat / 2, p.height, 1.0
    notch = Polygon(
        (-(half_flat + p.notch_depth + over), top + over),
        (-half_flat, top - p.notch_depth),
        (half_flat, top - p.notch_depth),
        (half_flat + p.notch_depth + over, top + over),
        align=None,
    )
    bottom = top - p.notch_depth
    if p.notch_radius:
        notch = fillet(notch.vertices().filter_by(lambda v: abs(v.Y - bottom) < VERTEX_MATCH), p.notch_radius)
    shell -= extrude(Plane.XZ * notch, amount=iy + 2 * p.wall, both=True)

    # Chamfer the inner edge along the notch: the pod's air inlet starts here
    def on_rim(e):
        on_inner_face = abs(abs(e.center().Y) - iy / 2) < FACE_MATCH
        return on_inner_face and e.center().Z > p.height - p.notch_depth - RIM_BELOW
    if p.rim_chamfer:
        shell = chamfer([e for e in shell.edges() if on_rim(e)], p.rim_chamfer)

    # Bump: a spherical cap standing proud of the inside face to reach bump_tip_gap
    face = ix / 2
    height = face - p.bump_tip_gap / 2
    half = p.bump_diameter / 2
    radius = (half**2 + height**2) / (2 * height)
    ball = Pos(p.bump_tip_gap / 2 + radius, 0, p.height - p.bump_from_top) * Sphere(radius)
    # Cut half a pod wall deep so no face is coplanar with the inside. Build the +X
    # bump and mirror it: the sphere's seam sits on its +X side, which breaks a -X cap.
    bump = split(ball, Plane.YZ.offset(face + p.pod_wall / 2), keep=Keep.BOTTOM)
    # No fillet at the bump base: it meets the wall at a blunt 127 degrees, and a fillet
    # big enough to print would widen the bump and change the proven click.
    return shell + bump + mirror(bump, Plane.YZ)
