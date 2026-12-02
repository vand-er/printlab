"""Deterministic geometry checks every part must pass before it is exported."""

import math
from dataclasses import dataclass, field

from build123d import GeomType, Part, Pos
from OCP.BRep import BRep_Tool
from OCP.BRepAdaptor import BRepAdaptor_Surface
from OCP.BRepGProp import BRepGProp_Face
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.gp import gp_Pnt, gp_Vec
from OCP.TopLoc import TopLoc_Location

# Bambu Lab X1C build volume in mm (X, Y, Z). Bambu Studio caps Z at about 250.
X1C_BUILD_VOLUME = (256.0, 256.0, 250.0)

# Numerical slack in mm, so a gap modelled exactly at its clearance passes. OpenCascade's
# distance next to a chamfer comes out up to about 3e-5 mm short.
FIT_TOLERANCE = 1e-4

# How far past its clearance a fit may be loose, in mm, before it rattles.
RATTLE_DELTA = 0.05

# A face overhangs past 45° when its downward normal's Z is below -cos 45°; a face at
# exactly 45° prints, so allow for float noise.
MAX_OVERHANG_COS = math.cos(math.radians(45)) + 1e-6

# How far above the bed, in mm, a face still counts as sitting on it: float noise only.
BED_TOLERANCE = 1e-6

# The mesh the overhang check reads curved faces at: at most 0.05 mm off the surface and
# 0.1 rad (about 6°) between nodes, fine enough to find where a slope passes 45°.
OVERHANG_MESH_DEFLECTION = 0.05
OVERHANG_MESH_ANGLE = 0.1

# Two bodies that move against each other, by name: fitted at the part's gap, or at their own
# clearance as a third element, where None checks only that they don't overlap.
FitPair = tuple[str, str] | tuple[str, str, float | None]


@dataclass
class Report:
    problems: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.problems


def check_part(part: Part) -> Report:
    """Check the part as modelled: one valid solid that fits the X1C."""
    report = Report()

    solids = part.solids()
    if len(solids) != 1:
        report.problems.append(f"expected exactly 1 solid, found {len(solids)}")
    if not part.is_valid:
        report.problems.append("geometry is not a valid solid (BRep check failed)")

    size = part.bounding_box().size
    for axis, extent, limit in zip("XYZ", (size.X, size.Y, size.Z), X1C_BUILD_VOLUME):
        if extent > limit:
            report.problems.append(
                f"{axis} extent {extent:.1f} mm exceeds X1C build volume ({limit:.0f} mm)"
            )

    return report


def check_fit(a: Part, b: Part, clearance: float) -> Report:
    """Check how two parts meet, as modelled: no overlap, a gap of at least
    `clearance`, and no rattle (b shifted toward a by clearance + RATTLE_DELTA
    must collide)."""
    report = Report()

    overlap_volume = sum(s.volume for s in (a & b).solids())
    if overlap_volume > 0:
        report.problems.append(f"parts overlap by {overlap_volume:.3f} mm³")
        return report

    gap, point_a, point_b = a.distance_to_with_closest_points(b)
    if gap < clearance - FIT_TOLERANCE:
        report.problems.append(f"gap {gap:.3f} mm is under the {clearance:.3f} mm clearance")
        return report

    # Rattle test: shift b by clearance + delta toward a; a snug fit must collide.
    toward_a = (point_a - point_b).normalized()
    shifted = Pos(toward_a * (clearance + RATTLE_DELTA)) * b
    # Distance, not the boolean: OCC's intersection can miss a real overlap without raising,
    # on near-coincident faces.
    if a.distance_to(shifted) > FIT_TOLERANCE:
        report.problems.append(
            f"rattle: gap {gap:.3f} mm is looser than the {clearance:.3f} mm clearance"
            f" + {RATTLE_DELTA} mm"
        )

    return report


def check_prints_without_supports(part: Part) -> Report:
    """Check the part in its print orientation: every downward face steeper than a 45°
    overhang sits on the bed. Names each offending face by the height above the bed where its
    overhang starts.

    A curved face (a horizontal hole's roof, a rod on its side) turns through many slopes, so
    each face is read at every node of its mesh, not at one point."""
    report = Report()
    bed = part.bounding_box().min.Z
    BRepMesh_IncrementalMesh(part.wrapped, OVERHANG_MESH_DEFLECTION, False, OVERHANG_MESH_ANGLE)
    for face in part.faces():
        heights = [
            z - bed
            for z, normal_z in _surface_samples(face)
            if normal_z < -MAX_OVERHANG_COS and z - bed > BED_TOLERANCE
        ]
        if heights:
            report.problems.append(f"overhang at z={min(heights):.2f}")
    return report


def _surface_samples(face) -> list[tuple[float, float]]:
    """(height, normal's Z) at each node of the face's mesh, the normal pointing out of the
    material."""
    location = TopLoc_Location()
    mesh = BRep_Tool.Triangulation_s(face.wrapped, location)
    if mesh is None or not mesh.HasUVNodes():
        return [(face.center().Z, face.normal_at().Z)]
    surface = BRepGProp_Face(face.wrapped)
    samples = []
    for i in range(1, mesh.NbNodes() + 1):
        uv = mesh.UVNode(i)
        point, normal = gp_Pnt(), gp_Vec()
        surface.Normal(uv.X(), uv.Y(), point, normal)
        if normal.Magnitude() > 0:  # a degenerate point (a cone's tip) has no normal
            samples.append((point.Z(), normal.Z() / normal.Magnitude()))
    return samples


def hole_diameters(part: Part, decimals: int = 3) -> list[float]:
    """Distinct diameters of the round holes in a part, smallest first."""
    # BRepAdaptor reads the radius of trimmed cylinders too, where Face.radius gives None.
    holes = {
        round(2 * BRepAdaptor_Surface(face.wrapped).Cylinder().Radius(), decimals)
        for face in part.faces().filter_by(GeomType.CYLINDER)
        if face.is_circular_concave
    }
    return sorted(holes)
