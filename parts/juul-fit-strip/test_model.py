import pytest
from build123d import Vector

from printlab.checks import check_part
from printlab.parts import load_part

model = load_part("juul-fit-strip")
shell = load_part("juul-shell")
P = model.Params()
S = shell.Params()
STRIP = model.build()
CENTRES = model.piece_centres(P)


def solid_at(x, y, z):
    return STRIP.is_inside(Vector(x, y, z))


def test_passes_part_checks():
    report = check_part(STRIP)
    assert report.ok, report.problems


def test_three_sizes_around_the_shell_size_smallest_first():
    assert len(P.offsets) == 3
    assert list(P.offsets) == sorted(P.offsets)
    assert 0.0 in P.offsets
    assert CENTRES == sorted(CENTRES)


def test_pieces_are_short_tops_of_the_shell():
    assert STRIP.bounding_box().size.Z <= P.height + 1e-6
    assert P.height < S.height / 2


@pytest.mark.parametrize("i", range(3))
def test_each_piece_has_its_own_inside_size(i):
    off, y = P.offsets[i], CENTRES[i]
    ix, iy = P.base_width + off, P.base_depth + off
    z = 4.0
    assert not solid_at(0, y, 0.1)  # open bottom
    assert not solid_at(ix / 2 - 0.05, y + iy / 2 - 1, z)
    assert solid_at(ix / 2 + 0.05, y + iy / 2 - 1, z)
    assert not solid_at(ix / 2 - 1, y + iy / 2 - 0.05, z)
    assert solid_at(ix / 2 - 1, y + iy / 2 + 0.05, z)


@pytest.mark.parametrize("i", range(3))
def test_each_piece_has_half_mm_bumps(i):
    off, y = P.offsets[i], CENTRES[i]
    ix = P.base_width + off
    z = P.height - S.bump_from_top
    assert solid_at(ix / 2 - 0.45, y, z)
    assert not solid_at(ix / 2 - 0.55, y, z)


def test_marker_tab_sits_past_the_smallest_piece():
    y = CENTRES[0] - (P.base_depth + P.offsets[0]) / 2 - S.wall - P.marker / 2
    assert solid_at(0, y, 0.5)
    assert not solid_at(0, -y, 0.5)
