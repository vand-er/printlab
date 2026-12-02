from build123d import GeomType

from printlab.checks import check_part, hole_diameters
from printlab.parts import load_part

model = load_part("laminator-corner-jig")
ARM = model.front_arm()


def test_front_arm_passes_part_checks():
    report = check_part(ARM)
    assert report.ok, report.problems


def test_front_arm_has_two_m5_screw_holes_with_clearance():
    # spec #36: two holes; ISO 273 medium free fit for M5 is 5.5 mm, plus 0.2 mm (CLAUDE.md)
    assert hole_diameters(ARM) == [5.7]
    holes = {
        round(f.axis_of_rotation.position.X, 3)
        for f in ARM.faces().filter_by(GeomType.CYLINDER)
        if f.is_circular_concave
    }
    assert len(holes) == 2
