import pytest
from build123d import Box, GeomType, Part, Pos

from printlab.checks import check_part, check_prints_without_supports
from printlab.parts import load_part

model = load_part("laminator-jig-fit-slice")
jig = load_part("laminator-corner-jig")
SLICE = model.build()
JIG = jig.build()
# A cut 0.01 mm thick across the arm, through the screw axis.
CUT = 0.01


def _section(part: Part, x: float) -> Part:
    """The part's cross-section through x, across the arm, as a 0.01 mm slab."""
    return part & (Pos(x, 0, 0) * Box(CUT, 1000, 1000))


def _hole_xs(part: Part) -> list[float]:
    """x of each round hole's axis, measured from its faces, smallest first."""
    return sorted(
        f.axis_of_rotation.position.X
        for f in part.faces().filter_by(GeomType.CYLINDER)
        if f.is_circular_concave
    )


def test_passes_part_checks():
    report = check_part(SLICE)
    assert report.ok, report.problems


def test_no_longer_than_20_mm_along_the_arm():
    # spec #36: a 20 mm length of the front arm
    assert SLICE.bounding_box().size.X <= 20 + 1e-6


def test_cross_section_through_the_screw_hole_matches_the_jigs_front_arm():
    # spec #36: the fit slice's cross-section through the screw hole matches the jig's, here
    # the printed jig's section through its first screw hole
    (ours_x,) = _hole_xs(SLICE)
    ours, theirs = _section(SLICE, ours_x), _section(JIG, _hole_xs(JIG)[0])
    assert abs(ours.volume - theirs.volume) < 1e-6
    a, b = ours.bounding_box(), theirs.bounding_box()
    assert (a.min.Y, a.max.Y, a.min.Z, a.max.Z) == pytest.approx((b.min.Y, b.max.Y, b.min.Z, b.max.Z))
    # and the screw hole runs through it
    assert len(ours.solids()) == 2


def test_prints_lying_flat_without_supports():
    # spec #36: the jig prints lying flat, the face that rests on the feed table down; the
    # slice lies as the jig does, as tall as the printed jig
    assert SLICE.bounding_box().min.Z == 0
    assert SLICE.bounding_box().size.Z == pytest.approx(JIG.bounding_box().size.Z)
    report = check_prints_without_supports(SLICE)
    assert report.ok, report.problems
