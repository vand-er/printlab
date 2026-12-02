import pytest
from build123d import Box, GeomType, Part, Pos

from printlab.checks import check_part, check_prints_without_supports
from printlab.parts import load_part

model = load_part("laminator-jig-fit-slice")
jig = load_part("laminator-corner-jig")
J = jig.Params()
SLICE = model.build()
# A cut 0.01 mm thick across the arm, through the screw axis.
CUT = 0.01


def _section(part: Part, x: float) -> Part:
    """The part's cross-section through x, across the arm, as a 0.01 mm slab."""
    return part & (Pos(x, 0, 0) * Box(CUT, 1000, 1000))


def _hole_x(part: Part) -> float:
    (hole,) = [f for f in part.faces().filter_by(GeomType.CYLINDER) if f.is_circular_concave]
    return hole.axis_of_rotation.position.X


def test_passes_part_checks():
    report = check_part(SLICE)
    assert report.ok, report.problems


def test_no_longer_than_20_mm_along_the_arm():
    # spec #36: a 20 mm length of the front arm
    assert SLICE.bounding_box().size.X <= 20 + 1e-6


def test_cross_section_through_the_screw_hole_matches_the_jigs_front_arm():
    ours = _section(SLICE, _hole_x(SLICE))
    theirs = _section(jig.front_arm(J), J.screw_x[0])
    assert abs(ours.volume - theirs.volume) < 1e-6
    a, b = ours.bounding_box(), theirs.bounding_box()
    assert (a.min.Y, a.max.Y, a.min.Z, a.max.Z) == pytest.approx((b.min.Y, b.max.Y, b.min.Z, b.max.Z))
    # and the screw hole runs through it
    assert len(ours.solids()) == 2


def test_prints_lying_flat_without_supports():
    # spec #36: the jig prints lying flat, the face that rests on the feed table down
    assert SLICE.bounding_box().min.Z == 0
    assert SLICE.bounding_box().size.Z == J.arm_height
    report = check_prints_without_supports(SLICE)
    assert report.ok, report.problems
