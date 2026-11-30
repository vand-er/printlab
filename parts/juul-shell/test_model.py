import math
from dataclasses import replace

import pytest
from build123d import Vector

from printlab.checks import check_part
from printlab.parts import load_part

model = load_part("juul-shell")
P = model.Params()
SHELL = model.build()
INNER_X = P.inner_width + 2 * P.clearance
INNER_Y = P.inner_depth + 2 * P.clearance
POD_Z = P.height - P.pod_length / 2  # middle of the pod section, below the notch
BODY_Z = P.height / 3


def solid_at(x, y, z, part=SHELL):
    return part.is_inside(Vector(x, y, z))


def test_passes_part_checks():
    report = check_part(SHELL)
    assert report.ok, report.problems


def test_body_is_inside_plus_two_body_walls():
    size = SHELL.bounding_box().size
    assert size.X == pytest.approx(INNER_X + 2 * P.wall)
    assert size.Y == pytest.approx(INNER_Y + 2 * P.wall)
    # the V notch spans the full top width, as sketched, so the corners may sit a hair low
    assert P.height - 0.2 <= size.Z <= P.height + 1e-6


def test_walls_thinner_than_first_print_but_printable():
    assert P.pod_wall < P.wall < 2.0
    assert P.pod_wall == 0.4  # one perimeter, as on a stock JUUL
    assert P.wall >= 1.2  # project minimum for load-bearing walls


def test_inside_is_the_fit_strip_winner():
    # fit strip: of 13.8 x 5.8, 14.0 x 6.0 and 14.2 x 6.2, the largest fit best
    assert INNER_X == pytest.approx(14.2)
    assert INNER_Y == pytest.approx(6.2)


def test_bumps_reach_into_the_measured_pod():
    # caliper: pod 13.6 wide; print 2's 0.1 mm bumps were too small to click
    assert (INNER_X - P.bump_tip_gap) / 2 >= 0.5
    assert P.bump_tip_gap < 13.6


def test_open_at_both_ends():
    assert not solid_at(0, 0, 0.1)
    assert not solid_at(0, 0, P.height - 0.1)


@pytest.mark.parametrize("z", [BODY_Z, POD_Z])
def test_inside_is_the_fit_size_in_body_and_pod_sections(z):
    # just inside the cavity is empty, just inside the wall is solid
    x = INNER_X / 2 - 0.5  # clear of the notch
    assert not solid_at(x, INNER_Y / 2 - 0.05, z)
    assert solid_at(x, INNER_Y / 2 + 0.05, z)
    assert not solid_at(INNER_X / 2 - 0.05, INNER_Y / 2 - 1, z)
    assert solid_at(INNER_X / 2 + 0.05, INNER_Y / 2 - 1, z)


def test_seal_band_squeezes_the_rubber_seal():
    # patent US10709173B2: seal top 15.2 mm below the rim, about 3.5 mm tall; caliper: seal 14.0 x 6.0
    z = P.height - 17.5
    assert not solid_at(13.9 / 2 - 0.03, 0, z)
    assert solid_at(13.9 / 2 + 0.03, 0, z)
    assert not solid_at(0, 5.9 / 2 - 0.03, z)
    assert solid_at(0, 5.9 / 2 + 0.03, z)


def test_seal_band_stays_below_the_pod():
    # patent: the pod goes in 14.7 mm; above that the 14.2 x 6.2 pod fit is unchanged
    z = P.height - 14.75
    assert not solid_at(INNER_X / 2 - 0.05, 0, z)
    assert not solid_at(0, INNER_Y / 2 - 0.05, z)


def test_bottom_fits_the_charging_cradle():
    # dock design patent RE47994, scaled: cradle floor about 15.1 x 6.9, 2.5 to 3.7 deep
    z = 2.0
    assert not solid_at(15.0 / 2 + 0.03, 0, z)
    assert not solid_at(0, 6.8 / 2 + 0.03, z)
    assert solid_at(15.0 / 2 - 0.03, 0, z)
    assert solid_at(0, 6.8 / 2 - 0.03, z)


def test_bottom_still_clears_the_internals():
    # caliper: internals 13.71 x 5.60
    z = 2.0
    assert not solid_at(13.8 / 2 - 0.03, 0, z)
    assert not solid_at(0, 5.7 / 2 - 0.03, z)
    assert solid_at(13.8 / 2 + 0.03, 0, z)
    assert solid_at(0, 5.7 / 2 + 0.03, z)


def test_inner_rim_is_chamfered():
    # the V notch is the rim; no sharp lip or loose string where the pod's air inlet starts
    notch_bottom = P.height - P.notch_depth
    y = INNER_Y / 2 + 0.05
    assert not solid_at(0, y, notch_bottom - 0.05)
    assert solid_at(0, y, notch_bottom - 0.4)
    assert solid_at(0, INNER_Y / 2 + P.pod_wall - 0.05, notch_bottom - 0.05)  # outside edge kept


def test_bottom_opening_is_chamfered():
    # the first layer spreads; a lead-in stops it pinching the internals
    assert not solid_at(13.8 / 2 + 0.15, 0, 0.05)
    assert solid_at(13.8 / 2 + 0.15, 0, 0.6)


def test_seal_band_has_a_lead_in_from_below():
    # the seal slides up from the bottom; a 45 degree entry instead of a step
    band_bottom = P.height - P.seal_band_from_top - P.seal_band_length
    assert not solid_at(13.9 / 2 + 0.03, 0, band_bottom + 0.02)
    assert solid_at(13.9 / 2 + 0.03, 0, band_bottom + 0.3)


@pytest.mark.parametrize("side", [1, -1])
def test_notch_bottom_corners_are_rounded(side):
    # Overture HS PETG: notched Charpy 4.85 kJ/m^2, so a sharp inside corner starts cracks
    y = INNER_Y / 2 + P.pod_wall / 2
    assert solid_at(side * P.notch_flat / 2, y, P.height - P.notch_depth + 0.02)


def test_thin_section_ends_at_the_notch_bottom():
    assert P.pod_length == P.notch_depth


def test_body_has_thick_walls_pod_section_thin():
    body_face_y = INNER_Y / 2 + P.wall
    pod_face_y = INNER_Y / 2 + P.pod_wall
    assert solid_at(0, body_face_y - 0.05, BODY_Z)
    assert solid_at(-INNER_X / 2 - 0.2, pod_face_y - 0.05, POD_Z)
    assert not solid_at(-INNER_X / 2 - 0.2, pod_face_y + 0.05, POD_Z)


def test_taper_is_long_and_gradual():
    slope_deg = math.degrees(math.atan((P.wall - P.pod_wall) / P.taper_length))
    assert slope_deg < 5


def test_transition_is_a_smooth_taper_not_a_step():
    # halfway up the taper the outside sits halfway between the two walls
    z_mid = P.height - P.pod_length - P.taper_length / 2
    mid_y = INNER_Y / 2 + (P.wall + P.pod_wall) / 2
    assert solid_at(-INNER_X / 2 - 0.2, mid_y - 0.05, z_mid)
    assert not solid_at(-INNER_X / 2 - 0.2, mid_y + 0.05, z_mid)


@pytest.mark.parametrize("side", [1, -1])
def test_v_notch_cut_into_both_wide_faces(side):
    y = side * (INNER_Y / 2 + P.pod_wall / 2)
    top = P.height
    assert not solid_at(0, y, top - P.notch_depth + 0.3)
    assert solid_at(0, y, top - P.notch_depth - 0.3)
    x_mid = P.notch_flat / 2 + P.notch_depth / 2
    assert not solid_at(x_mid, y, top - P.notch_depth / 2 + 0.3)
    assert solid_at(x_mid, y, top - P.notch_depth / 2 - 0.3)


@pytest.mark.parametrize("side", [1, -1])
def test_bump_tips_keep_the_gap_that_held_the_pod(side):
    z = P.height - P.bump_from_top
    tip = side * P.bump_tip_gap / 2
    assert solid_at(tip + side * 0.03, 0, z)
    assert not solid_at(tip - side * 0.03, 0, z)
    assert not solid_at(side * (INNER_X / 2 - 0.02), 0, z - P.bump_diameter * 2)  # bump is local


@pytest.mark.parametrize("factor", [0.9, 1.1])
@pytest.mark.parametrize(
    "field",
    [
        "wall", "pod_wall", "pod_length", "taper_length",
        "bump_from_top", "seal_band_length", "dock_slope", "notch_radius",
    ],
)
def test_survives_plus_minus_ten_percent(field, factor):
    nudged = replace(P, **{field: getattr(P, field) * factor})
    assert check_part(model.build(nudged)).ok
