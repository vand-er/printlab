"""Export a part to STEP, STL and a PNG preview, verifying each file."""

from dataclasses import dataclass
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import trimesh  # noqa: E402
from build123d import Part, export_step, export_stl, import_step  # noqa: E402

from printlab.render import render  # noqa: E402


class ExportError(Exception):
    pass


@dataclass
class ExportResult:
    step: Path
    stl: Path
    preview: Path
    step_volume: float


def export_part(part: Part, name: str, out_dir: Path) -> ExportResult:
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    step, stl, preview = (out_dir / f"{name}.{ext}" for ext in ("step", "stl", "png"))

    export_step(part, str(step))
    # Re-import and check what was written, not the shape held in memory.
    reimported = import_step(str(step))
    if len(reimported.solids()) != 1 or abs(reimported.volume - part.volume) > 1e-4 * part.volume:
        raise ExportError(f"{step} does not round-trip to the same single solid")

    export_stl(part, str(stl), tolerance=0.01, angular_tolerance=0.1)
    mesh = trimesh.load(stl)
    if not mesh.is_watertight:
        raise ExportError(f"{stl} is not watertight")

    _render_preview(mesh, preview, title=name)
    return ExportResult(step=step, stl=stl, preview=preview, step_volume=reimported.volume)


def _render_preview(mesh: trimesh.Trimesh, path: Path, title: str) -> None:
    """Iso, front, side and top views, plus a close-up of the top third."""
    # Whole-part views share one scale so they compare; small views get zoomed.
    full = 820 / max(mesh.extents)
    zoom = 3 * full
    top_third = mesh.bounds[1][2] - mesh.extents[2] / 3
    views = [
        ("iso", 28, -55, full, None),
        ("front", 0, -90, full, None),
        ("side", 0, 0, full, None),
        (f"top (x{zoom / full:.0f})", 90, -90, zoom, None),
        (f"top third (x{zoom / full / 2:.1f})", 32, -60, zoom / 2, top_third),
    ]
    images = [(label, render(mesh, e, a, s, zmin=z)) for label, e, a, s, z in views]

    gap, head = 30, 60
    height = max(img.shape[0] for _, img in images) + head
    width = sum(img.shape[1] for _, img in images) + gap * (len(images) - 1)
    canvas = np.ones((height, width, 3))
    fig = plt.figure(figsize=(width / 100, height / 100), dpi=100)
    x = 0
    for label, img in images:
        h, w = img.shape[:2]
        canvas[head : head + h, x : x + w] = img
        fig.text((x + w / 2) / width, 1 - (head - 12) / height, label, ha="center", fontsize=13)
        x += w + gap
    ex, ey, ez = mesh.extents
    fig.text(0.005, 1 - 18 / height, f"{title}  —  {ex:.1f} × {ey:.1f} × {ez:.1f} mm",
             fontsize=15, weight="bold", va="center")
    ax = fig.add_axes((0, 0, 1, 1), zorder=-1)
    ax.imshow(canvas)
    ax.set_axis_off()
    fig.savefig(path, facecolor="white")
    plt.close(fig)
