import math

from build123d import Align, Cylinder, GeomType, Pos, Rot

from printlab.checks import check_part
from printlab.parts import load_part

model = load_part("crib-feet")
crib = load_part("baby-cradle").build()
BOTTOM = (Align.CENTER, Align.CENTER, Align.MIN)


def test_passes_part_checks():
    report = check_part(model.build())
    assert report.ok, report.problems


def _posts():
    """Axis position and radius of each crib corner post, read from the crib's own geometry."""
    tallest = crib.bounding_box().max.Z
    return [
        (f.axis_of_rotation.position, f.radius)
        for f in crib.faces().filter_by(GeomType.CYLINDER)
        if f.bounding_box().max.Z > tallest - 10
    ]


def _foot_under(post_xy):
    """The foot as glued: glue face at the crib's bed level, open side toward the crib centre."""
    angle = math.degrees(math.atan2(post_xy.Y, post_xy.X)) - 45  # model opens toward -x -y
    return Pos(post_xy.X, post_xy.Y, -model.Params().leg_height) * Rot(0, 0, angle) * model.build()


def _shared(a, b) -> float:
    return sum(s.volume for s in (a & b).solids())


def test_finds_four_posts():
    assert len(_posts()) == 4


def test_foot_and_sleeve_do_not_hit_the_crib():
    for at, _ in _posts():
        assert _shared(_foot_under(at), crib) < 1e-6


def test_sleeve_clears_the_post_by_at_least_0_2_mm():
    # The crib's first layer spreads about 0.2 mm; the sleeve must still slide on.
    for at, r in _posts():
        swollen = Pos(at.X, at.Y, 0) * Cylinder(r + 0.2, 10, align=BOTTOM)
        assert _shared(_foot_under(at), swollen) < 1e-6


def test_sleeve_locates_the_post_within_0_5_mm():
    for at, r in _posts():
        loose = Pos(at.X, at.Y, 1) * Cylinder(r + 0.5, 5, align=BOTTOM)
        assert _shared(_foot_under(at), loose) > 0


def test_sleeve_snaps_off_through_under_2_mm2():
    # Everything crossing a thin shell just outside the leg is the joint that breaks.
    params = model.Params()
    r, t = params.post_radius + 0.05, 0.1
    shell = Cylinder(r + t, 100, align=BOTTOM) - Cylinder(r, 100, align=BOTTOM)
    joint_area = _shared(model.build(), shell) / t
    assert 0 < joint_area < 2.0, f"{joint_area:.2f} mm2"


def test_prints_without_supports():
    # Every face steeper than a 45 degree overhang must sit on the bed.
    part = model.build()
    bed = part.bounding_box().min.Z
    for face in part.faces():
        if face.normal_at().Z < -0.7071:
            assert face.bounding_box().max.Z - bed < 1e-6, f"overhang at z={face.center().Z:.2f}"


def test_glue_face_covers_the_post_bottom():
    for at, r in _posts():
        disc = Pos(at.X, at.Y, -0.1) * Cylinder(r - 0.1, 0.1, align=BOTTOM)
        assert _shared(_foot_under(at), disc) > 0.99 * disc.volume
