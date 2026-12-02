import math

import pytest
from build123d import Align, Axis, Box, GeomType, Part, Pos, Vector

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


MIN_WALL = 1.2  # mm; CLAUDE.md: minimum wall for load-bearing parts
SLICE_LENGTH = 20.0  # mm; spec #36: the fit slice is a 20 mm length of the front arm
PROBE = 0.05  # mm, the side of a line probe's square section


def _solid_runs(part: Part, start: Vector, end: Vector) -> list[float]:
    """Lengths of the solid stretches a thin line probe from start to end crosses."""
    run = end - start
    line = Pos((start + end) / 2) * Box(
        max(abs(run.X), PROBE), max(abs(run.Y), PROBE), max(abs(run.Z), PROBE)
    )
    axis = max(range(3), key=lambda i: abs(tuple(run)[i]))
    return [tuple(s.bounding_box().size)[axis] for s in (part & line).solids()]


def _layout():
    """Measured from the jig: its bounding box, the front working face's y and the side
    working face's x."""
    bb = JIG.bounding_box()
    front, side = _working_faces(JIG)
    return bb, front.center().Y, side.center().X


def test_arms_are_pocketed_where_no_load_runs():
    # CLAUDE.md design rules and spec #36: remove material only where no load runs. Between the
    # two screws' fit-slice lengths, the front arm at mid-height is less than half solid.
    bb, front_y, _ = _layout()
    first, last = _hole_xs(JIG)
    window = Pos((first + last) / 2, (bb.min.Y + front_y) / 2, bb.size.Z / 2) * Box(
        last - first - SLICE_LENGTH, front_y - bb.min.Y, 0.2
    )
    assert (JIG & window).volume < 0.5 * window.volume


def test_working_faces_stand_on_full_length_solid_walls():
    # spec #36: the sheet sits against the arms' inside faces, along their whole length
    bb, front_y, side_x = _layout()
    corner = (Align.MIN, Align.MIN, Align.MIN)
    front_wall = Pos(side_x, front_y - MIN_WALL, 0) * Box(
        bb.max.X - side_x, MIN_WALL, bb.size.Z, align=corner
    )
    side_wall = Pos(side_x - MIN_WALL, front_y, 0) * Box(
        MIN_WALL, bb.max.Y - front_y, bb.size.Z, align=corner
    )
    for wall in (front_wall, side_wall):
        assert (JIG & wall).volume == pytest.approx(wall.volume, rel=1e-6)


def test_screw_holes_sit_in_solid_fit_slice_lengths():
    # spec #36: the fit slice is 20 mm of the front arm through a screw hole, so the jig is
    # solid there, as the slice is
    bb, front_y, _ = _layout()
    (hole_d,) = hole_diameters(JIG)
    hole = math.pi * (hole_d / 2) ** 2 * bb.size.Z
    for x in _hole_xs(JIG):
        block = Pos(x, (bb.min.Y + front_y) / 2, bb.size.Z / 2) * Box(
            SLICE_LENGTH, front_y - bb.min.Y, bb.size.Z
        )
        assert (JIG & block).volume == pytest.approx(block.volume - hole, rel=1e-6)


def test_walls_ribs_and_floors_are_at_least_1_2_mm():
    # CLAUDE.md: minimum wall 1.2 mm. Line probes across, along and down through both arms.
    bb, front_y, side_x = _layout()
    mid, top = bb.size.Z / 2, bb.max.Z + 1
    front_mid, side_mid = (bb.min.Y + front_y) / 2, side_x / 2  # the arms' centre lines
    probes = []
    for x in range(int(side_x) + 2, int(bb.max.X), 3):  # across and down the front arm
        probes.append((Vector(x, bb.min.Y - 1, mid), Vector(x, front_y + 1, mid)))
        probes.append((Vector(x, front_mid, -1), Vector(x, front_mid, top)))
    for y in range(int(front_y) + 2, int(bb.max.Y), 3):  # across and down the side arm
        probes.append((Vector(bb.min.X - 1, y, mid), Vector(side_x + 1, y, mid)))
        probes.append((Vector(side_mid, y, -1), Vector(side_mid, y, top)))
    probes.append((Vector(bb.min.X - 1, front_mid, mid), Vector(bb.max.X + 1, front_mid, mid)))
    probes.append((Vector(side_mid, bb.min.Y - 1, mid), Vector(side_mid, bb.max.Y + 1, mid)))
    for start, end in probes:
        runs = _solid_runs(JIG, start, end)
        assert runs and min(runs) >= MIN_WALL - 1e-6, (start, end, runs)


def test_prints_lying_flat_without_supports():
    # spec #36: the jig prints lying flat, the face that rests on the feed table down
    assert JIG.bounding_box().min.Z == 0
    report = check_prints_without_supports(JIG)
    assert report.ok, report.problems
