import math
from functools import cache

import pytest
from build123d import Align, Box, Pos, Rot

from printlab import nudge
from printlab.checks import FIT_TOLERANCE, check_fit, check_part, check_prints_without_supports
from printlab.parts import load_part

model = load_part("sheet-drying-rack")
comb = model.build()
box = comb.bounding_box()
CORNER = (Align.MAX, Align.CENTER, Align.MIN)  # local origin at the sheet's back, bottom edge

LEAN = 12.0  # spec #36: slots lean 12° from vertical
FLOOR = 5.0  # spec #36: slot floor 5 mm above the table
SLOT_DEPTH = 25.0  # spec #36: slots 25 mm deep
SHEET_T = 0.3  # spec #36: sheet slab 0.3 mm thick
SHEET_H = 216.0  # spec #36: Letter sheet standing on its long edge, 216 mm tall
SHEET_L = 279.4  # Letter's long edge, across the comb
DROP = 0.05  # mm a probe sheet hangs above the floor or off a wall
BOTTOM_EDGE = 1.0  # mm of the print face above its bottom edge that may touch the floor
FACE = 0.01  # mm, a probe slab standing for the print face


def _slots_at(z: float) -> list[tuple[float, float]]:
    """(rear wall x, front wall x) of each opening a line along the comb at height z crosses."""
    line = Pos(box.center().X, 0, z) * Box(box.size.X + 20, 0.05, 0.05)
    teeth = sorted((comb & line).solids(), key=lambda s: s.bounding_box().min.X)
    return [
        (a.bounding_box().max.X, b.bounding_box().min.X) for a, b in zip(teeth, teeth[1:])
    ]


LOW, HIGH = FLOOR + 3, FLOOR + 15  # two heights inside every slot, under the mouth


def _wall_x(slot: int, side: int, z: float) -> float:
    """x of the slot's rear (side 0) or front (side 1) wall at height z, from two measured heights."""
    low, high = _slots_at(LOW)[slot][side], _slots_at(HIGH)[slot][side]
    return low + (high - low) * (z - LOW) / (HIGH - LOW)


def _slab(lean: float, thickness: float, height: float = SHEET_H):
    """A sheet-wide slab leaned `lean`° toward +x, its back's bottom edge at the origin."""
    return Rot(0, lean, 0) * Box(thickness, SHEET_L, height, align=CORNER)


def _sheet_at_slot_angle(slot: int):
    """A sheet leaned at the slot angle, centred across the slot, its lowest edge DROP above the floor."""
    off_front = (4.0 - SHEET_T) / 2  # spec #36: 4 mm slot; the sheet centred in it
    z = FLOOR + DROP
    x = _wall_x(slot, 1, z) - off_front / math.cos(math.radians(LEAN))
    return Pos(x, 0, z) * _slab(LEAN, SHEET_T)


def _foot_of_rest(slot: int, lean: float) -> tuple[float, float]:
    """Where the sheet's back stands, leaned `lean`°: its bottom edge DROP above the floor and
    pushed back until its print face is DROP off the rear wall, as gravity slides it."""
    t = math.radians(lean)
    z = FLOOR + DROP
    print_face_foot = z + SHEET_T * math.sin(t)  # the print face's bottom edge rides higher
    return _wall_x(slot, 0, print_face_foot) + DROP + SHEET_T * math.cos(t), z


def _leaned_sheet(slot: int, lean: float, thickness: float = SHEET_T, rise: float = 0.0):
    """The sheet's back standing at `_foot_of_rest`, leaned `lean`°; a slab `thickness` thick
    behind its back, starting `rise` mm up the sheet."""
    x, z = _foot_of_rest(slot, lean)
    t = math.radians(lean)
    lift = Pos(rise * math.sin(t), 0, rise * math.cos(t))
    return lift * Pos(x, 0, z) * _slab(lean, thickness, SHEET_H - rise)


@cache
def _resting_lean(slot: int) -> float:
    """The lean at which a sheet, its bottom pushed back against the rear wall, falls onto the
    slot's front wall: the least lean at which it touches the comb, to 0.001°."""
    clear, touching = LEAN, 45.0
    assert comb.distance_to(_leaned_sheet(slot, clear)) > FIT_TOLERANCE
    assert comb.distance_to(_leaned_sheet(slot, touching)) <= FIT_TOLERANCE
    while touching - clear > 1e-3:
        lean = (clear + touching) / 2
        if comb.distance_to(_leaned_sheet(slot, lean)) > FIT_TOLERANCE:
            clear = lean
        else:
            touching = lean
    return touching


def _resting_sheet(slot: int):
    return _leaned_sheet(slot, _resting_lean(slot))


def _print_face(slot: int):
    """The resting sheet's print face, above its bottom edge, as a FACE-thick slab."""
    lean = _resting_lean(slot)
    t = math.radians(lean)
    back_to_face = Pos(-(SHEET_T - FACE) * math.cos(t), 0, (SHEET_T - FACE) * math.sin(t))
    return back_to_face * _leaned_sheet(slot, lean, FACE, rise=BOTTOM_EDGE)


def test_passes_part_checks():
    report = check_part(comb)
    assert report.ok, report.problems


def test_has_ten_slots_at_15_mm_pitch():
    centres = [(a + b) / 2 for a, b in _slots_at(LOW)]
    assert len(centres) == 10  # spec #36: 10 slots
    for a, b in zip(centres, centres[1:]):
        assert b - a == pytest.approx(15.0, abs=0.01)  # spec #36: 15 mm pitch


def test_slots_lean_toward_the_front_end():
    for low, high in zip(_slots_at(LOW), _slots_at(HIGH)):
        shift = (high[0] + high[1]) / 2 - (low[0] + low[1]) / 2
        assert math.degrees(math.atan2(shift, HIGH - LOW)) == pytest.approx(LEAN, abs=0.05)


@pytest.mark.parametrize("slot", range(10))
def test_sheet_drops_to_the_floor_without_touching_the_comb(slot):
    # spec #36: a sheet leaned at the slot's angle drops to the floor: DROP above it, it
    # touches nothing; lowered past it, it hits.
    report = check_fit(comb, _sheet_at_slot_angle(slot), clearance=DROP)
    assert report.ok, report.problems


@pytest.mark.parametrize("slot", range(10))
def test_resting_sheet_leans_on_the_slot_mouth(slot):
    # A 0.3 mm sheet in a 4 mm slot falls past the slot's 12° until its back meets the front
    # wall's mouth edge, near the comb's top.
    assert _resting_lean(slot) > LEAN + 1
    _, on_comb, _ = comb.distance_to_with_closest_points(_resting_sheet(slot))
    assert on_comb.Z > FLOOR + SLOT_DEPTH - 2


def test_neighbouring_resting_sheets_stay_at_least_10_mm_apart():
    # spec #36: neighbours at least 10 mm apart over their full height
    for slot in range(9):
        assert _resting_sheet(slot).distance_to(_resting_sheet(slot + 1)) >= 10.0


@pytest.mark.parametrize("slot", range(10))
def test_resting_sheets_print_face_touches_the_comb_only_at_its_bottom_edge(slot):
    # spec #36 story 3: every sheet rests only on its back; its print face touches nothing
    assert comb.distance_to(_print_face(slot)) > FIT_TOLERANCE


def test_each_slot_mouth_is_wider_than_the_slot():
    mouths = _slots_at(box.max.Z - 0.2)
    slots = _slots_at(HIGH)
    assert len(mouths) == len(slots)
    for (ma, mb), (sa, sb) in zip(mouths, slots):
        assert mb - ma > sb - sa + 0.5  # spec #36: 1 mm chamfer each side


def test_foot_is_at_least_40_mm_wide():
    sole = comb & Pos(box.center().X, 0, 0.1) * Box(box.size.X + 20, 200, 0.2)
    assert sole.bounding_box().size.Y >= 40.0  # spec #36


def _foot_top() -> float:
    """Height of the foot's top face, beside the comb's end."""
    post = comb & Pos(box.min.X + 1, box.max.Y - 1, box.center().Z) * Box(0.1, 0.1, box.size.Z)
    return post.bounding_box().max.Z


def test_arrow_on_the_foot_points_the_way_the_slots_lean():
    top = _foot_top()
    above = Pos(box.center().X, 0, top + 1) * Box(box.size.X, box.size.Y, 2)
    wall = Pos(box.center().X, 0, top + 1) * Box(box.size.X, 15, 2)  # the comb wall itself
    arrow = (comb & above) - wall
    assert arrow.volume > 0, "no arrow embossed on the foot"
    a = arrow.bounding_box()
    xs = [a.min.X + (i + 0.5) * a.size.X / 40 for i in range(40)]
    widths = []
    for x in xs:
        cut = arrow & Pos(x, 0, a.center().Z) * Box(0.1, box.size.Y, 5)
        widths.append(cut.bounding_box().size.Y if cut.solids() else 0)
    widest = xs[widths.index(max(widths))]
    points_forward = widest > a.center().X  # the wide head sits at the end it points to
    low, high = _slots_at(LOW)[0], _slots_at(HIGH)[0]
    leans_forward = high[0] > low[0]
    assert points_forward == leans_forward


def test_prints_without_supports():
    report = check_prints_without_supports(comb)
    assert report.ok, report.problems


@pytest.mark.slow
@pytest.mark.parametrize("factor", nudge.FACTORS)
@pytest.mark.parametrize("field", nudge.numeric_fields(model.Params))
def test_survives_plus_minus_ten_percent(field, factor):
    report = check_part(model.build(nudge.nudged(model.Params(), field, factor)))
    assert report.ok, report.problems
