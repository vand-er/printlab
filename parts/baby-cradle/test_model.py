from build123d import Align, Box, Pos

from printlab.checks import check_part
from printlab.parts import load_part

model = load_part("baby-cradle")


def test_passes_part_checks():
    report = check_part(model.build())
    assert report.ok, report.problems


PILLOW = (155.0, 100.0, 35.0)  # mm, measured pillow


def _overlap_with_pillow(grow: float, drop: float = 0.0) -> float:
    """Volume shared by the cradle and a pillow-sized box resting in the pocket."""
    length, width, height = PILLOW
    pillow = Pos(0, 0, model.Params().floor - drop) * Box(
        length + 2 * grow, width + 2 * grow, height, align=(Align.CENTER, Align.CENTER, Align.MIN)
    )
    shared = model.build() & pillow
    return sum(s.volume for s in shared.solids())


def test_pillow_drops_in_with_at_least_0_3_mm_per_side():
    # FDM walls print slightly inward; a zero gap would not fit.
    assert _overlap_with_pillow(grow=0.3) < 1e-6


def test_pillow_is_snug_within_one_mm_per_side():
    assert _overlap_with_pillow(grow=1.0) > 0


def test_pillow_rests_on_the_floor():
    assert _overlap_with_pillow(grow=0.0, drop=0.1) > 0


def test_prints_without_supports():
    # Every face steeper than a 45 degree overhang must sit on the bed.
    part = model.build()
    bed = part.bounding_box().min.Z
    for face in part.faces():
        if face.normal_at().Z < -0.7071:
            assert face.bounding_box().max.Z - bed < 1e-6, f"overhang at z={face.center().Z:.2f}"


PLA_DENSITY = 1.24  # g/cm3, typical PLA datasheet value


def test_uses_under_60_g_of_pla():
    grams = model.build().volume / 1000 * PLA_DENSITY
    assert grams < 60, f"{grams:.1f} g"


# Natasha squish baby (docs/research/natasha-squish-baby.md): about 13 cm long, assumed 5 cm tall lying.
PILLOW_TOP = model.Params().floor + PILLOW[2]
WALL_TOP_ABOVE_PILLOW = 25.0  # mm, at least; toy scale keeps the baby's body inside the bars
SIDE_WALL_Y = PILLOW[1] / 2 + 0.5 + 0.43  # mid-thickness of the long wall
BAND = (120, 0.4, 4)  # mm, a thin slab through the long wall


def _solid_in(box_at, size) -> float:
    probe = Pos(*box_at) * Box(*size)
    return sum(s.volume for s in (model.build() & probe).solids())


def _wall_fill(z: float) -> float:
    """Fraction of the long wall that is solid in a band centred at height z."""
    return _solid_in((0, SIDE_WALL_Y, z), BAND) / (BAND[0] * BAND[1] * BAND[2])


def test_wall_top_rises_well_above_the_pillow():
    assert _wall_fill(PILLOW_TOP + WALL_TOP_ABOVE_PILLOW + 2) > 0.95


def test_corner_posts_stand_above_the_wall_top():
    x, y = PILLOW[0] / 2 + 3, PILLOW[1] / 2 + 3
    z = PILLOW_TOP + WALL_TOP_ABOVE_PILLOW + 12
    for sx in (-1, 1):
        for sy in (-1, 1):
            assert _solid_in((sx * x, sy * y, z), (2, 2, 2)) > 0


def test_wall_is_solid_beside_the_pillow():
    # Bars are only worth printing where the pillow does not hide them.
    assert _wall_fill(PILLOW_TOP / 2) > 0.95


def test_bars_above_the_pillow_are_mostly_gaps():
    # Scaled from a real crib to a 13 cm baby: about 8 mm bars, 14 mm gaps.
    assert 0 < _wall_fill(PILLOW_TOP + 8) < 0.5
