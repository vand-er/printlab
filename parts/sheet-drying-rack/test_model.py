import math
from dataclasses import replace

import pytest
from build123d import Align, Box, Pos, Rot

from printlab.checks import check_part, check_prints_without_supports
from printlab.parts import load_part

model = load_part("sheet-drying-rack")
comb = model.build()
box = comb.bounding_box()
CORNER = (Align.MAX, Align.CENTER, Align.MIN)  # local origin at the sheet's back, bottom edge

LEAN = 12.0  # spec #36: slots lean 12° from vertical
FLOOR = 5.0  # spec #36: slot floor 5 mm above the table
SHEET_T = 0.3  # spec #36: sheet slab 0.3 mm thick
SHEET_H = 216.0  # spec #36: Letter sheet standing on its long edge, 216 mm tall
SHEET_L = 279.4  # Letter's long edge, across the comb
DROP = 0.05  # mm a probe sheet hangs above the floor or off a wall


def _shared(a, b) -> float:
    return sum(s.volume for s in (a & b).solids())


def _slots_at(z: float) -> list[tuple[float, float]]:
    """(min x, max x) of each opening a line along the comb at height z crosses."""
    line = Pos(box.center().X, 0, z) * Box(box.size.X + 20, 0.05, 0.05)
    teeth = sorted((comb & line).solids(), key=lambda s: s.bounding_box().min.X)
    return [
        (a.bounding_box().max.X, b.bounding_box().min.X) for a, b in zip(teeth, teeth[1:])
    ]


LOW, HIGH = FLOOR + 3, FLOOR + 15  # two heights inside every slot, under the mouth


def _back_wall_x(slot: int, z: float) -> float:
    """x of the slot's front wall (the one the sheet's back rests on) at height z."""
    low, high = _slots_at(LOW)[slot][1], _slots_at(HIGH)[slot][1]
    return low + (high - low) * (z - LOW) / (HIGH - LOW)


def _sheet(slot: int, off_wall: float, thickness: float = SHEET_T):
    """A sheet leaned at the slot angle, its back off_wall mm (across) from the front wall,
    its lowest edge DROP above the floor."""
    slab = Rot(0, LEAN, 0) * Box(thickness, SHEET_L, SHEET_H, align=CORNER)
    z = FLOOR + DROP
    return Pos(_back_wall_x(slot, z) - off_wall / math.cos(math.radians(LEAN)), 0, z) * slab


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
    gap = (4.0 - SHEET_T) / 2  # spec #36: 4 mm slot; the sheet centred in it
    assert _shared(comb, _sheet(slot, gap)) < 1e-6
    lower = Pos(0, 0, -2 * DROP) * _sheet(slot, gap)
    assert _shared(comb, lower) > 0  # it reaches the floor: lower and it hits


def test_neighbouring_sheets_stay_at_least_10_mm_apart():
    for slot in range(9):
        assert _sheet(slot, DROP).distance_to(_sheet(slot + 1, DROP)) >= 10.0  # spec #36


@pytest.mark.parametrize("slot", range(10))
def test_sheet_resting_on_its_back_clears_the_opposite_wall(slot):
    assert _shared(comb, _sheet(slot, DROP)) < 1e-6
    # The print face side stays at least 1 mm off the comb.
    assert _shared(comb, _sheet(slot, DROP, SHEET_T + 1.0)) < 1e-6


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
@pytest.mark.parametrize("factor", [0.9, 1.1])
@pytest.mark.parametrize("field", [f for f in model.Params.__dataclass_fields__])
def test_survives_plus_minus_ten_percent(field, factor):
    params = model.Params()
    value = getattr(params, field)
    nudged = replace(params, **{field: type(value)(value * factor)})
    assert check_part(model.build(nudged)).ok
