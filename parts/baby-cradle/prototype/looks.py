"""PROTOTYPE, throwaway: three structurally different cradle looks, rendered side by side.

Question: what should the baby cradle look like? Run: uv run python parts/baby-cradle/prototype/looks.py
Opens nothing itself; writes out/index.html (switch with ?variant=A|B|C or the arrow keys).
Every variant keeps the pillow pocket (156 x 101, 0.87 mm walls, 1.04 mm floor) and prints without supports.
"""

import json
import math
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import trimesh
from build123d import Align, Box, Cone, Cylinder, Part, Plane, Polygon, Pos, export_stl, extrude

from printlab.checks import check_part
from printlab.render import render

OUT = Path(__file__).parent / "out"
PILLOW = (155.0, 100.0, 35.0)
CLEAR, WALL, FLOOR, DEPTH = 0.5, 0.87, 1.04, 25.0
IN_X, IN_Y = PILLOW[0] + 2 * CLEAR, PILLOW[1] + 2 * CLEAR
LO, WO = IN_X + 2 * WALL, IN_Y + 2 * WALL
BOTTOM = (Align.CENTER, Align.CENTER, Align.MIN)


def prism(plane: Plane, pts, thickness: float) -> Part:
    return extrude(plane * Polygon(*pts, align=None), amount=thickness / 2, both=True)


def yz(x: float) -> Plane:
    return Plane(origin=(x, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0))


def tub(height: float) -> Part:
    shell = Box(LO, WO, height, align=BOTTOM)
    return shell - Pos(0, 0, FLOOR) * Box(IN_X, IN_Y, height, align=BOTTOM)


def variant_a() -> Part:
    """Classic: arched headboard and footboard, sides dipping to the middle."""
    z_mid, z_end = 22.0, 34.0
    xs = np.linspace(-LO / 2 - 1, LO / 2 + 1, 41)
    curve = [(x, z_mid + (z_end - z_mid) * (x / (LO / 2)) ** 2) for x in xs]
    silhouette = prism(Plane.XZ, [(xs[0], 0), *curve, (xs[-1], 0)], WO + 10)
    body = tub(z_end) & silhouette

    board_t = 1.3
    for sign, shoulder, peak in ((-1, 40.0, 58.0), (1, 30.0, 42.0)):
        arch = [
            (WO / 2 * math.cos(t), shoulder + (peak - shoulder) * math.sin(t))
            for t in np.linspace(0, math.pi, 31)
        ]
        outline = [(-WO / 2, 0), (WO / 2, 0), *arch]
        x = sign * (LO / 2 - WALL + board_t / 2)  # inner face flush with the pocket
        body += prism(yz(x), outline, board_t)
    return body


def variant_b() -> Part:
    """Crib: taller walls with pointed-top slats, corner posts with cone finials."""
    height, slat_w, pitch, z0, z1 = 30.0, 5.0, 10.0, 8.0, 21.0
    apex = z1 + slat_w / 2 * math.tan(math.radians(60))
    slat = [(-slat_w / 2, z0), (slat_w / 2, z0), (slat_w / 2, z1), (0, apex), (-slat_w / 2, z1)]
    body = tub(height)

    for along, _plane_at, span in (("x", "y", LO), ("y", "x", WO)):
        n = int((span - 16) // pitch)
        for i in range(n):
            c = (i - (n - 1) / 2) * pitch
            pts = [(c + u, v) for u, v in slat]
            if along == "x":
                body -= prism(Plane.XZ, pts, WO + 2)
            else:
                body -= prism(yz(0), pts, LO + 2)

    r, post_h, tip = 4.0, 38.0, 6.0
    c = r / math.sqrt(2) + 0.2  # keeps the post clear of the pocket corner
    for sx in (-1, 1):
        for sy in (-1, 1):
            at = Pos(sx * (IN_X / 2 + c), sy * (IN_Y / 2 + c), 0)
            body += at * Cylinder(r, post_h, align=BOTTOM)
            body += at * Pos(0, 0, post_h) * Cone(r, 0, tip, align=BOTTOM)
    return body


def variant_c() -> Part:
    """Rocker: low tub between two crescent end plates whose tips curl up (it does not rock)."""
    body = tub(FLOOR + DEPTH)
    flat, tip_y, plate_t = 40.0, 68.0, 2.0
    steps = 12
    angles = np.radians(np.linspace(47, 60, steps))
    dy, dz = np.cos(angles), np.sin(angles)
    scale = (tip_y - flat) / dy.sum()
    under = [(flat, 0.0)]
    for a, b in zip(dy * scale, dz * scale):
        under.append((under[-1][0] + a, under[-1][1] + b))
    tip_z = under[-1][1] + 4
    top = [(y, 30.0 + (tip_z - 30.0) * (y / tip_y) ** 2) for y in np.linspace(tip_y, -tip_y, 31)]
    left = [(-y, z) for y, z in reversed(under)]
    outline = [(-flat, 0), *under[0:], *top, *left]
    outline = [(-flat, 0.0), *under, *top, *left[:-1]]
    for sign in (-1, 1):
        x = sign * (LO / 2 + plate_t / 2 - 0.3)
        body += prism(yz(x), outline, plate_t)
    return body


VARIANTS = {
    "A": ("Classic", variant_a, [
        "Arched headboard (58 mm) and footboard (42 mm); sides dip to 22 mm in the middle.",
        "Reads as a wooden cradle from every side; boards are 1.3 mm, three lines, so they stay stiff.",
        "Tallest point is the headboard, so the most layers of the three.",
    ]),
    "B": ("Crib", variant_b, [
        "30 mm walls with pointed-top slats on all four sides; four corner posts with cone finials.",
        "Slats save filament but each one adds starts and stops; thin sides flex more.",
        "Pointed slat tops are what make it print without supports.",
    ]),
    "C": ("Rocker", variant_c, [
        "Plain low tub between two crescent end plates with upturned rocker tips.",
        "Looks like it rocks, but the flat strip under each plate keeps it still and printable.",
        "Plates stick out 17 mm each side of the tub, so the widest footprint.",
    ]),
}


def pillow_overlap(part: Part, grow: float, drop: float = 0.0) -> float:
    box = Pos(0, 0, FLOOR - drop) * Box(
        PILLOW[0] + 2 * grow, PILLOW[1] + 2 * grow, PILLOW[2], align=BOTTOM
    )
    return sum(s.volume for s in (part & box).solids())


def overhangs(part: Part) -> int:
    bed = part.bounding_box().min.Z
    return sum(
        1
        for f in part.faces()
        if f.normal_at().Z < -0.7071 and f.bounding_box().max.Z - bed > 1e-6
    )


def main() -> None:
    OUT.mkdir(exist_ok=True)
    data = {}
    for key, (name, make, notes) in VARIANTS.items():
        part = make()
        stl = OUT / f"{key}.stl"
        export_stl(part, str(stl), tolerance=0.01, angular_tolerance=0.1)
        mesh = trimesh.load(stl)
        scale = 820 / max(mesh.extents)
        for view, elev, azim in (("iso", 26, -58), ("side", 0, -90), ("end", 0, 0)):
            plt.imsave(OUT / f"{key}-{view}.png", np.clip(render(mesh, elev, azim, scale), 0, 1))
        size = part.bounding_box().size
        state = {
            "name": name,
            "notes": notes,
            "grams": round(part.volume / 1000 * 1.24, 1),
            "size": f"{size.X:.1f} x {size.Y:.1f} x {size.Z:.1f} mm",
            "part checks": check_part(part).ok,
            "pillow fits (0.3 mm/side)": pillow_overlap(part, 0.3) < 1e-6,
            "snug (1 mm bigger jams)": pillow_overlap(part, 1.0) > 0,
            "overhang faces": overhangs(part),
        }
        data[key] = state
        print(key, json.dumps({k: v for k, v in state.items() if k != "notes"}))

    html = (Path(__file__).parent / "switcher.html").read_text(encoding="utf-8")
    (OUT / "index.html").write_text(html.replace("__DATA__", json.dumps(data)), encoding="utf-8")


if __name__ == "__main__":
    main()
