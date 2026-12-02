from dataclasses import replace

import pytest
from build123d import Align, Box, Cylinder, GeomType, Part, Pos, RegularPolygon, Rot, extrude

from printlab.checks import FIT_TOLERANCE, check_fit, check_part, check_prints_without_supports
from printlab.parts import load_part

model = load_part("laminator-jig-jaw")
jig = load_part("laminator-corner-jig")
JAW_PARAMS = model.Params()
JIG_PARAMS = jig.Params()
JAW = model.build()
ARM = jig.front_arm(JIG_PARAMS)
BOTTOM = (Align.CENTER, Align.CENTER, Align.MIN)

# spec #36: the jaws close any feed table edge from 1 to 6 mm
EDGE_MIN, EDGE_MAX = 1.0, 6.0
EDGES = (EDGE_MIN, 1.5, 3.0, 4.5, EDGE_MAX)
NUT_FLATS = 8.0  # mm; spec #36: M5 hex nut; ISO 4032 M5: 8.0 mm across flats
NUT_HEIGHT = 4.7  # mm; ISO 4032 M5 nut height
HOLE_CLEARANCE = 0.2  # mm on the diameter; CLAUDE.md, until hole-gauge is measured
SCREW_D = 5.0  # mm; spec #36: M5 socket head screws
SCREW_LENGTH = 20.0  # mm; print.md hardware: M5 x 20, from the kit's 6-35 mm (spec #36)
PROBE_GAP = 0.05  # mm a part is backed off the edge to test that it touches it


def _first_screw_axis(arm: Part) -> tuple[float, float]:
    """(x, y) of the arm's first screw hole axis, measured from its round hole faces."""
    axes = sorted(
        (round(f.axis_of_rotation.position.X, 3), round(f.axis_of_rotation.position.Y, 3))
        for f in arm.faces().filter_by(GeomType.CYLINDER)
        if f.is_circular_concave
    )
    return axes[0]


SCREW_X, SCREW_Y = _first_screw_axis(ARM)


def _on_jig(edge: float) -> Part:
    return model.on_jig(JAW_PARAMS, JIG_PARAMS, edge, SCREW_X)


def _nut(flats: float, height: float, turned: float = 0.0) -> Part:
    """An M5 hex nut on the screw axis, flats facing ±x unless turned, its bottom at z = 0."""
    hexagon = RegularPolygon(flats / 2, 6, major_radius=False, rotation=30 + turned)
    return Pos(SCREW_X, SCREW_Y, 0) * extrude(hexagon, amount=height)


def _feed_table(edge: float) -> Part:
    """The feed table's front strip: top face at z = 0, front edge at y = 0."""
    return Pos(SCREW_X, 0, 0) * Box(100, 50, edge, align=(Align.CENTER, Align.MIN, Align.MAX))


def test_passes_part_checks():
    report = check_part(JAW)
    assert report.ok, report.problems


def test_prints_on_its_side_without_supports():
    # spec #36: the jaw prints on its side, its hook profile in the layer plane: it stands as
    # tall as it is wide along the arm when fitted, and its screw hole runs level
    assert JAW.bounding_box().size.Z == pytest.approx(_on_jig(EDGE_MIN).bounding_box().size.X)
    (bore,) = [f for f in JAW.faces().filter_by(GeomType.CYLINDER) if f.is_circular_concave]
    assert abs(bore.axis_of_rotation.direction.Z) < 1e-6
    report = check_prints_without_supports(JAW)
    assert report.ok, report.problems


def test_hex_pocket_holds_an_m5_nut_with_clearance():
    # spec #36: the nut held in the jaw; the pocket is the nut plus the hole clearance, so a
    # nut sits HOLE_CLEARANCE / 2 off each flat and no looser
    jaw = _on_jig(EDGE_MIN)
    nut = Pos(0, 0, jaw.bounding_box().min.Z) * _nut(NUT_FLATS, NUT_HEIGHT)
    report = check_fit(jaw, nut, clearance=HOLE_CLEARANCE / 2)
    assert report.ok, report.problems


@pytest.mark.parametrize("turned", (10.0, 30.0))
def test_nut_cannot_turn_in_its_pocket(turned):
    jaw = _on_jig(EDGE_MIN)
    nut = Pos(0, 0, jaw.bounding_box().min.Z + 0.1) * _nut(NUT_FLATS, NUT_HEIGHT, turned)
    assert jaw.distance_to(nut) <= FIT_TOLERANCE


@pytest.mark.parametrize("edge", EDGES)
def test_jaw_and_arm_both_reach_the_edge_without_passing_through_it(edge):
    # spec #36: on any edge from 1 to 6 mm, jaw and arm both touch it and neither enters it:
    # each backed off PROBE_GAP fits the edge at that gap, neither apart nor loose
    table = _feed_table(edge)
    for part, away in ((_on_jig(edge), -PROBE_GAP), (ARM, PROBE_GAP)):
        report = check_fit(table, Pos(0, 0, away) * part, clearance=PROBE_GAP)
        assert report.ok, report.problems
    # The screw closes the jaw on the edge, never on the arm.
    assert _on_jig(edge).distance_to(ARM) > 0.1


@pytest.mark.parametrize("edge", EDGES)
def test_front_leg_sits_in_front_of_the_edge(edge):
    # spec #36: the jaw hooks in front of the edge. A band in front of the edge's face, from
    # 0.1 to 0.4 mm above the lip (clear of the lip's top), must meet the leg.
    band = Pos(SCREW_X, -1, -edge + 0.1) * Box(10, 1, 0.3, align=(Align.CENTER, Align.MIN, Align.MIN))
    assert _on_jig(edge).distance_to(band) <= FIT_TOLERANCE


@pytest.mark.parametrize("edge", (EDGE_MIN, EDGE_MAX))
def test_kit_screw_runs_through_both_holes_and_the_whole_nut(edge):
    # spec #36: an M5 socket head screw from the kit, head on the arm
    jaw = _on_jig(edge)
    top = ARM.bounding_box().max.Z
    screw = Pos(SCREW_X, SCREW_Y, top) * Rot(180, 0, 0) * Cylinder(SCREW_D / 2, SCREW_LENGTH, align=BOTTOM)
    assert ARM.distance_to(screw) > 0 and jaw.distance_to(screw) > 0
    nut_bottom = jaw.bounding_box().min.Z
    assert top - SCREW_LENGTH <= nut_bottom


def test_refuses_a_screw_too_short_for_the_thickest_edge():
    # The jig's edge_max sets how long a screw must be to reach through the whole nut.
    with pytest.raises(ValueError, match="screw"):
        model.build(JAW_PARAMS, replace(JIG_PARAMS, edge_max=10.0))
