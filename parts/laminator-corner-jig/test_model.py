import math

from build123d import Axis, GeomType, Part

from printlab.checks import check_part, check_prints_without_supports, hole_diameters
from printlab.parts import load_part

model = load_part("laminator-corner-jig")
JIG = model.build()


def _hole_xs(part: Part) -> list[float]:
    return sorted(
        {
            round(f.axis_of_rotation.position.X, 3)
            for f in part.faces().filter_by(GeomType.CYLINDER)
            if f.is_circular_concave
        }
    )


def _working_faces(part: Part):
    """The sheet's two stops: the longest upright face facing the rollers (+y) and the longest
    upright face facing the sheet across the table (+x)."""
    upright = [f for f in part.faces().filter_by(GeomType.PLANE) if abs(f.normal_at().Z) < 0.5]
    front = max((f for f in upright if f.normal_at().Y > 0.5), key=lambda f: f.length)
    side = max((f for f in upright if f.normal_at().X > 0.5), key=lambda f: f.length)
    return front, side


def _face_run(face, axis: Axis) -> float:
    bb = face.bounding_box()
    return bb.size.X if axis == Axis.X else bb.size.Y


def test_jig_passes_part_checks_and_fits_the_bed():
    report = check_part(JIG)
    assert report.ok, report.problems


def test_working_faces_are_square_within_a_tenth_of_a_degree():
    # spec #36 story 16: the side arm at 90° to the front arm; ticket #41: within 0.1°
    front, side = _working_faces(JIG)
    a, b = front.normal_at(), side.normal_at()
    angle = math.degrees(math.acos(abs(a.dot(b))))
    assert abs(angle - 90) < 0.1


def test_each_arm_is_at_least_200_mm_long():
    # spec #36 story 17 and ticket #41: each arm at least 200 mm, along the face the sheet touches
    front, side = _working_faces(JIG)
    assert _face_run(front, Axis.X) >= 200
    assert _face_run(side, Axis.Y) >= 200


def test_front_arm_has_two_m5_screw_holes_with_clearance():
    # spec #36: two holes; ISO 273 medium free fit for M5 is 5.5 mm, plus 0.2 mm (CLAUDE.md)
    assert hole_diameters(JIG) == [5.7]
    assert len(_hole_xs(JIG)) == 2


def test_screw_holes_sit_where_params_put_them():
    # ticket #41: hole positions are set in Params
    moved = model.build(model.Params(screw_x=(55.0, 150.0)))
    assert _hole_xs(moved) == [55.0, 150.0]


def test_prints_lying_flat_without_supports():
    # spec #36: the jig prints lying flat, the face that rests on the feed table down
    assert JIG.bounding_box().min.Z == 0
    report = check_prints_without_supports(JIG)
    assert report.ok, report.problems
