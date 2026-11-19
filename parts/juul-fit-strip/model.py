"""JUUL fit strip: the top of the JUUL shell at three inside sizes, joined in a row.

Slide the internals up into each piece's open bottom and click a pod into its
top; the snug one sets juul-shell's inside size. Pieces run smallest to largest
from the marker tab. Bars at the base keep them in order; snap them apart to test.
"""

from dataclasses import dataclass, replace

from build123d import Align, Box, Part, Pos

from printlab.parts import load_part

shell = load_part("juul-shell")


@dataclass(frozen=True)
class Params:
    base_width: float = 14.0  # mm, middle piece's inside; as printed
    base_depth: float = 6.0  # mm, middle piece's inside; as printed
    bump: float = 0.5  # mm, bump height on every piece
    offsets: tuple[float, ...] = (-0.2, 0.0, 0.2)  # mm added to inside width and depth
    height: float = 30.0  # mm: notch, bumps and the whole taper
    gap: float = 4.0  # mm between pieces
    bar: float = 2.0  # mm, square joining bars at the base
    marker: float = 3.0  # mm, tab past the smallest piece


def piece_params(p: Params, offset: float):
    width = p.base_width + offset
    return replace(
        shell.Params(),
        height=p.height,
        inner_width=width,
        inner_depth=p.base_depth + offset,
        clearance=0.0,
        bump_tip_gap=width - 2 * p.bump,
        # frozen as printed: none of the shell's later features
        seal_band_length=0.0,
        dock_length=0.0,
        rim_chamfer=0.0,
        notch_radius=0.0,
    )


def piece_depth(p: Params, offset: float) -> float:
    s = piece_params(p, offset)
    return s.inner_depth + 2 * s.clearance + 2 * s.wall


def piece_centres(p: Params) -> list[float]:
    centres, y = [], 0.0
    for i, off in enumerate(p.offsets):
        if i:
            y += piece_depth(p, p.offsets[i - 1]) / 2 + p.gap + piece_depth(p, off) / 2
        centres.append(y)
    mid = centres[len(centres) // 2]
    return [c - mid for c in centres]


def build(p: Params = Params()) -> Part:
    centres = piece_centres(p)
    base = (Align.CENTER, Align.CENTER, Align.MIN)
    strip = None
    for off, y in zip(p.offsets, centres):
        piece = Pos(0, y, 0) * shell.build(piece_params(p, off))
        strip = piece if strip is None else strip + piece

    overlap = 0.5  # bars and tab sink this far into the walls
    s = shell.Params()
    for i in range(len(p.offsets) - 1):
        y0 = centres[i] + piece_depth(p, p.offsets[i]) / 2 - overlap
        y1 = centres[i + 1] - piece_depth(p, p.offsets[i + 1]) / 2 + overlap
        for x in (-s.inner_width / 3, s.inner_width / 3):
            strip += Pos(x, (y0 + y1) / 2, 0) * Box(p.bar, y1 - y0, p.bar, align=base)

    edge = centres[0] - piece_depth(p, p.offsets[0]) / 2
    strip += Pos(0, edge - p.marker / 2 + overlap / 2, 0) * Box(
        p.bar * 2, p.marker + overlap, p.bar, align=base
    )
    return strip
