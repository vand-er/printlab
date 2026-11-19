"""Clean preview renders: a small z-buffer rasteriser with flat Lambert shading and
dark feature edges. matplotlib's 3D plot depth-sorts whole triangles, which smears
long thin faces; a z-buffer resolves every pixel."""

import numpy as np
import trimesh

BASE = np.array([0.55, 0.70, 0.86])
EDGE = np.array([0.12, 0.16, 0.22])
EDGE_ANGLE = np.radians(20)  # faces meeting sharper than this get an edge line


def camera(elev: float, azim: float):
    """Unit vectors (right, up, toward-camera) for a view from elev/azim degrees."""
    e, a = np.radians(elev), np.radians(azim)
    d = np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
    up = np.array([0.0, 1.0, 0.0]) if abs(d[2]) > 0.99 else np.array([0.0, 0.0, 1.0])
    r = np.cross(up, d)
    r /= np.linalg.norm(r)
    return r, np.cross(d, r), d


def render(
    mesh: trimesh.Trimesh,
    elev: float,
    azim: float,
    scale: float,
    zmin: float | None = None,
    margin: int = 24,
) -> np.ndarray:
    """RGB image (float, 0..1) at scale px per mm. zmin crops the framing to the mesh above that Z."""
    r, u, d = camera(elev, azim)
    v = mesh.vertices
    sx, sy, depth = v @ r, v @ u, v @ d

    frame = v[:, 2] >= zmin if zmin is not None else np.ones(len(v), bool)
    x0, x1, y0, y1 = sx[frame].min(), sx[frame].max(), sy[frame].min(), sy[frame].max()
    w = int((x1 - x0) * scale) + 2 * margin
    h = int((y1 - y0) * scale) + 2 * margin
    px = (sx - x0) * scale + margin
    py = h - ((sy - y0) * scale + margin)

    light = d + 0.6 * u - 0.4 * r
    light /= np.linalg.norm(light)
    shade = 0.32 + 0.68 * np.abs(mesh.face_normals @ light)

    img = np.ones((h, w, 3))
    zbuf = np.full((h, w), -np.inf)
    for f, s in zip(mesh.faces, shade):
        X, Y, Z = px[f], py[f], depth[f]
        area = (X[1] - X[0]) * (Y[2] - Y[0]) - (X[2] - X[0]) * (Y[1] - Y[0])
        if abs(area) < 1e-12:
            continue
        lx, hx = max(int(np.floor(X.min())), 0), min(int(np.ceil(X.max())), w - 1)
        ly, hy = max(int(np.floor(Y.min())), 0), min(int(np.ceil(Y.max())), h - 1)
        if lx > hx or ly > hy:
            continue
        gx, gy = np.meshgrid(np.arange(lx, hx + 1) + 0.5, np.arange(ly, hy + 1) + 0.5)
        w0 = ((X[1] - gx) * (Y[2] - gy) - (X[2] - gx) * (Y[1] - gy)) / area
        w1 = ((X[2] - gx) * (Y[0] - gy) - (X[0] - gx) * (Y[2] - gy)) / area
        w2 = 1 - w0 - w1
        inside = (w0 >= -1e-9) & (w1 >= -1e-9) & (w2 >= -1e-9)
        z = w0 * Z[0] + w1 * Z[1] + w2 * Z[2]
        block = zbuf[ly : hy + 1, lx : hx + 1]
        hit = inside & (z > block)
        block[hit] = z[hit]
        img[ly : hy + 1, lx : hx + 1][hit] = BASE * s

    # feature edges, drawn where they are not hidden behind a nearer surface
    sharp = mesh.face_adjacency_angles > EDGE_ANGLE
    eps = 0.05 * (v.max(0) - v.min(0)).max() / 50
    for a, b in mesh.face_adjacency_edges[sharp]:
        n = int(max(abs(px[b] - px[a]), abs(py[b] - py[a])) * 2) + 2
        t = np.linspace(0, 1, n)
        ex = (px[a] + t * (px[b] - px[a])).astype(int)
        ey = (py[a] + t * (py[b] - py[a])).astype(int)
        ez = depth[a] + t * (depth[b] - depth[a])
        ok = (ex >= 0) & (ex < w) & (ey >= 0) & (ey < h)
        ex, ey, ez = ex[ok], ey[ok], ez[ok]
        seen = ez >= zbuf[ey, ex] - eps
        img[ey[seen], ex[seen]] = EDGE
    return img
