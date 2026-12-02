import math
from pathlib import Path

import pytest
from build123d import Align, Axis, Box, Cylinder, Pos, Rot, chamfer, extrude, import_brep

from printlab.checks import (
    X1C_BUILD_VOLUME,
    check_fit,
    check_part,
    check_prints_without_supports,
    hole_diameters,
)

BOTTOM = (Align.CENTER, Align.CENTER, Align.MIN)


def plate_with_holes(*diameters):
    plate = Box(60, 20, 5)
    for i, d in enumerate(diameters):
        plate -= Pos(-20 + i * 10, 0, 0) * Cylinder(d / 2, 5)
    return plate


def test_hole_diameters_reports_through_holes_only():
    plate = plate_with_holes(3.4, 4.2)
    # The outer round of a cylinder (a peg) is convex and must not count as a hole.
    peg = Pos(25, 0, 5) * Cylinder(2, 5)
    assert hole_diameters(plate + peg) == [3.4, 4.2]


def test_hole_diameters_reads_a_partly_cut_bore():
    # A bore opened into a C (a trimmed surface) is still a hole of the same diameter.
    open_bore = plate_with_holes(4.0) - Pos(-20 - 5, 0, 0) * Box(10, 2, 5)
    assert hole_diameters(open_bore) == [4.0]


def test_clean_part_passes():
    report = check_part(plate_with_holes(3.4))
    assert report.ok, report.problems


def test_two_separate_solids_fail():
    floating = Box(10, 10, 10) + Pos(50, 0, 0) * Box(10, 10, 10)
    report = check_part(floating)
    assert not report.ok
    assert any("solid" in p for p in report.problems)


def test_overlapping_solids_count_as_one_after_fusing():
    # build123d fuses overlapping booleans, so this is one solid, not two.
    report = check_part(Box(10, 10, 10) + Pos(5, 0, 0) * Box(10, 10, 10))
    assert report.ok, report.problems


def test_part_too_big_for_x1c_fails():
    too_long = Box(X1C_BUILD_VOLUME[0] + 10, 20, 5)
    report = check_part(too_long)
    assert not report.ok
    assert any("build volume" in p for p in report.problems)


def test_part_that_fits_only_when_rotated_still_fails():
    # Orientation is the designer's decision, so check the part as modelled.
    tall = Box(10, 10, X1C_BUILD_VOLUME[2] + 1)
    assert not check_part(tall).ok


# check_fit: two 10 mm cubes, b sitting `gap` mm beyond a along X.


def cubes_with_gap(gap):
    return Box(10, 10, 10), Pos(10 + gap, 0, 0) * Box(10, 10, 10)


def test_overlapping_parts_fail_fit():
    a, b = cubes_with_gap(-1.0)
    report = check_fit(a, b, clearance=0.3)
    assert not report.ok
    assert any("overlap" in p for p in report.problems)


def test_gap_under_clearance_fails_fit():
    a, b = cubes_with_gap(0.1)
    report = check_fit(a, b, clearance=0.3)
    assert not report.ok
    assert any("gap" in p for p in report.problems)


def test_too_loose_gap_fails_rattle():
    a, b = cubes_with_gap(1.0)
    report = check_fit(a, b, clearance=0.3)
    assert not report.ok
    assert any("rattle" in p for p in report.problems)


def test_gap_at_clearance_passes_fit():
    a, b = cubes_with_gap(0.3)
    report = check_fit(a, b, clearance=0.3)
    assert report.ok, report.problems


def test_pin_in_bore_at_clearance_passes_fit():
    pin = Cylinder(2.0, 10)
    knuckle = Cylinder(4.0, 10) - Cylinder(2.3, 10)
    report = check_fit(pin, knuckle, clearance=0.3)
    assert report.ok, report.problems


def test_snug_fit_passes_where_the_boolean_misses_the_overlap():
    # The Clamp's crank cap and Link at wall x0.9, open: 0.300 mm apart at a 0.300 mm clearance.
    # Shifted 0.35 mm together they touch, but OCC's intersection returns no solid, silently.
    fixtures = Path(__file__).parent / "fixtures"
    cap, link = (import_brep(str(fixtures / f"rattle-{n}.brep")) for n in ("cap-crank", "link"))
    report = check_fit(cap, link, clearance=0.3)
    assert report.ok, report.problems


# check_prints_without_supports: a downward face steeper than 45 degrees must sit on the bed.


def test_box_prints_without_supports():
    report = check_prints_without_supports(Box(20, 20, 10))
    assert report.ok, report.problems


def test_box_with_30_degree_chamfer_underneath_prints_without_supports():
    # A 30 degree overhang (from vertical) is within the 45 degree limit.
    box = Box(20, 20, 10)
    bottom = box.edges().group_by(Axis.Z)[0]
    chamfered = chamfer(bottom, length=2, length2=2 * math.tan(math.radians(30)))
    rise = max(f.bounding_box().max.Z for f in chamfered.faces() if f.normal_at().Z < 0)
    assert rise - chamfered.bounding_box().min.Z == pytest.approx(2)  # 2 mm up, 1.15 mm in
    report = check_prints_without_supports(chamfered)
    assert report.ok, report.problems


def test_bridge_fails_and_names_its_height():
    # A 10 mm post under a 40 mm bar at 20 mm: the bar's underside overhangs at z=20.
    tee = Box(10, 10, 20, align=BOTTOM) + Pos(0, 0, 20) * Box(40, 10, 5, align=BOTTOM)
    report = check_prints_without_supports(tee)
    assert not report.ok
    assert report.problems == ["overhang at z=20.00", "overhang at z=20.00"]


def test_horizontal_round_hole_fails_and_names_its_roof():
    # A 6 mm hole through a 20 mm block, its axis 10 mm up: its roof overhangs from
    # 10 + 3·cos 45° = 12.12 mm (where its slope passes 45°) up to 13 mm.
    block = Box(20, 20, 20, align=BOTTOM) - Pos(0, 0, 10) * Rot(90, 0, 0) * Cylinder(3, 20)
    report = check_prints_without_supports(block)
    assert len(report.problems) == 1
    assert 12.1 <= _height(report.problems[0]) <= 13.0


def test_cylinder_lying_on_its_side_fails():
    # A 10 mm rod lying along X: its underside from the bed line up to 5 - 5·cos 45° = 1.46 mm
    # faces down steeper than 45°.
    rod = Pos(0, 0, 5) * Rot(0, 90, 0) * Cylinder(5, 30)
    report = check_prints_without_supports(rod)
    assert len(report.problems) == 1
    assert 0 < _height(report.problems[0]) <= 1.47


def _height(problem: str) -> float:
    """The height an overhang problem names: 'overhang at z=12.34' -> 12.34."""
    prefix = "overhang at z="
    assert problem.startswith(prefix), problem
    return float(problem.removeprefix(prefix))


def test_upright_cylinder_and_teardrop_hole_print_without_supports():
    # A standing cylinder overhangs nowhere; a hole roofed at 45° neither.
    from printlab.pinhole import teardrop

    hole = Rot(90, 0, 0) * extrude(teardrop(45.0, 3), 20, both=True)
    block = Box(20, 20, 20, align=BOTTOM) - Pos(0, 0, 10) * hole
    for part in (Cylinder(5, 30, align=BOTTOM), block):
        report = check_prints_without_supports(part)
        assert report.ok, report.problems


def test_loose_pin_in_bore_fails_rattle():
    pin = Cylinder(2.0, 10)
    knuckle = Cylinder(4.0, 10) - Cylinder(2.6, 10)
    report = check_fit(pin, knuckle, clearance=0.3)
    assert any("rattle" in p for p in report.problems)
