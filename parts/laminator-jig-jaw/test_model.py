import pytest
from build123d import Align, Box, Cylinder, Part, Pos, RegularPolygon, Rot, extrude

from printlab.checks import check_part, check_prints_without_supports
from printlab.parts import load_part

model = load_part("laminator-jig-jaw")
jig = load_part("laminator-corner-jig")
P = model.Params()
J = jig.Params()
JAW = model.build()
ARM = jig.front_arm(J)
X = J.screw_x[0]
BOTTOM = (Align.CENTER, Align.CENTER, Align.MIN)
# spec #36: the jaws close any feed table edge from 1 to 6 mm
EDGES = (1.0, 1.5, 3.0, 4.5, 6.0)


def _shared(a: Part, b: Part) -> float:
    return sum(s.volume for s in (a & b).solids())


def _nut(flats: float, height: float, turned: float = 0.0) -> Part:
    """An M5 hex nut on the screw axis, flats facing ±x unless turned, its bottom at z = 0."""
    hexagon = RegularPolygon(flats / 2, 6, major_radius=False, rotation=30 + turned)
    return Pos(X, -J.screw_ahead, 0) * extrude(hexagon, amount=height)


def _feed_table(edge: float) -> Part:
    """The feed table's front strip: top face at z = 0, front edge at y = 0."""
    return Pos(X, 0, 0) * Box(100, 50, edge, align=(Align.CENTER, Align.MIN, Align.MAX))


def test_passes_part_checks():
    report = check_part(JAW)
    assert report.ok, report.problems


def test_prints_on_its_side_without_supports():
    # spec #36: the jaw prints on its side, its hook profile in the layer plane
    assert JAW.bounding_box().size.Z == pytest.approx(P.width)
    report = check_prints_without_supports(JAW)
    assert report.ok, report.problems


def test_hex_pocket_holds_an_m5_nut_with_clearance():
    # ISO 4032 M5: 8.0 mm across flats, 4.7 mm tall; plus the 0.2 mm clearance (CLAUDE.md)
    jaw = model.on_jig(P, J, J.edge_min, X)
    swollen = 8.0 + 0.2 - 1e-3
    nut = Pos(0, 0, jaw.bounding_box().min.Z) * _nut(swollen, 4.7 + 0.2 - 1e-3)
    assert jaw.distance_to(nut) > 0


def test_nut_cannot_turn_in_its_pocket():
    jaw = model.on_jig(P, J, J.edge_min, X)
    for turned in (10.0, 30.0):
        nut = Pos(0, 0, jaw.bounding_box().min.Z + 0.1) * _nut(8.0, 4.7, turned)
        assert _shared(jaw, nut) > 0, turned


@pytest.mark.parametrize("edge", EDGES)
def test_jaw_and_arm_both_reach_the_edge_without_passing_through_it(edge):
    jaw, table = model.on_jig(P, J, edge, X), _feed_table(edge)
    for part in (jaw, ARM):
        assert _shared(part, table) < 1e-6
        assert part.distance_to(table) < 1e-4
    # The screw closes the jaw on the edge, never on the arm.
    assert jaw.distance_to(ARM) > 0.1


@pytest.mark.parametrize("edge", EDGES)
def test_front_leg_sits_in_front_of_the_edge(edge):
    jaw = model.on_jig(P, J, edge, X)
    just_in_front = Pos(X, -1, -edge) * Box(P.width, 1, edge, align=(Align.CENTER, Align.MIN, Align.MIN))
    assert _shared(jaw, just_in_front) > 0


@pytest.mark.parametrize("edge", (1.0, 6.0))
def test_kit_screw_runs_through_both_holes_and_the_whole_nut(edge):
    # spec #36: an M5 socket head screw from the kit's 6-35 mm lengths, head on the arm
    assert 6 <= J.screw_length <= 35
    jaw = model.on_jig(P, J, edge, X)
    top = ARM.bounding_box().max.Z
    screw = Pos(X, -J.screw_ahead, top) * Rot(180, 0, 0) * Cylinder(5.0 / 2, J.screw_length, align=BOTTOM)
    assert ARM.distance_to(screw) > 0 and jaw.distance_to(screw) > 0
    nut_bottom = jaw.bounding_box().min.Z
    assert top - J.screw_length <= nut_bottom
