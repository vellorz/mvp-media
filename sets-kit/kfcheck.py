# vendored from mvp-bridge outbox T165 (Codex, Dec 15): keyframe pair checker (set drift, colour, thin-line flicker); use explicit Blender character masks (keyframes.py KFLOCK mask_A/B)
"""Check registered sRGB keyframe pairs. Usage: python3 kfcheck.py KF_DIR"""
import argparse
import json
from pathlib import Path

import numpy as np
try:
    from PIL import Image
except ImportError:
    Image = None


def read(path):
    if Image is not None:
        with Image.open(path) as im:
            return np.array(im.convert("RGB"))
    # Minimal binary PPM for offline tests without Pillow.
    with path.open("rb") as f:
        if f.readline(3) != b"P6\n":
            raise RuntimeError("Install Pillow for non-PPM inputs")
        w, h = map(int, f.readline().split())
        if f.readline() != b"255\n":
            raise ValueError("Expected 8-bit PPM")
        return np.fromfile(f, np.uint8).reshape(h, w, 3)


def lab(rgb):
    x = rgb.astype("f") / 255
    x = np.where(x <= .04045, x / 12.92, ((x + .055) / 1.055)**2.4)
    xyz = x @ np.array([[.4124564,.3575761,.1804375],
                        [.2126729,.7151522,.0721750],
                        [.0193339,.1191920,.9503041]], "f").T
    xyz /= np.array([.95047, 1, 1.08883], "f")
    d = 6 / 29
    x, y, z = np.moveaxis(np.where(xyz > d**3, np.cbrt(xyz),
                                    xyz / (3*d*d) + 4/29), -1, 0)
    return np.stack((116*y-16, 500*(x-y), 200*(y-z)), -1)


def tiles(x):
    return np.add.reduceat(np.add.reduceat(x, np.arange(0, len(x), 8), 0),
                           np.arange(0, x.shape[1], 8), 1)


def neighbors(x, dy, dx):
    h, w = x.shape
    p = np.pad(x, 2, mode="edge")
    return (p[2+i:2+i+h, 2+j:2+j+w] for i,j in ((dy,dx),(-dy,-dx)))


def features(l, valid, count):
    thin = np.zeros_like(valid)
    gradients = []
    for dy, dx in ((0,1),(1,0),(1,1),(1,-1)):
        a,b = neighbors(l, dy, dx)
        u,v = neighbors(valid, dy, dx)
        ok = valid & u & v
        if not dy or not dx:
            gradients.append(np.where(ok, (a-b)/2, 0))
        # A narrow ridge/valley has opposite slopes on either side.
        for radius in (1,2):
            if radius == 2:
                a,b = neighbors(l, 2*dy, 2*dx)
                u,v = neighbors(valid, 2*dy, 2*dx)
                ok &= u & v
            thin |= ok & (((l-a > 10) & (l-b > 10)) |
                          ((a-l > 10) & (b-l > 10)))
    gx,gy = gradients
    mag = np.hypot(gx,gy)
    bins = np.rint(np.arctan2(gy,gx) * (8/np.pi)).astype(int) % 8
    hist = np.stack([tiles(np.where((bins == i) & (mag >= 4), mag, 0))
                     for i in range(8)], -1)
    return hist, 100 * int(thin.sum()) / count


def largest(changed, area, h, w):
    pending = set(zip(*np.nonzero(changed)))
    best = 0
    box = None
    while pending:
        stack = [pending.pop()]
        points = []
        while stack:
            y,x = stack.pop()
            points.append((y,x))
            for p in ((y-1,x),(y+1,x),(y,x-1),(y,x+1)):
                if p in pending:
                    pending.remove(p)
                    stack.append(p)
        size = sum(int(area[p]) for p in points)
        ys,xs = zip(*points)
        rect = list(map(int, (8*min(xs), 8*min(ys), min(w,8*max(xs)+8),
                              min(h,8*max(ys)+8))))
        if size > best or (size == best and (box is None or rect < box)):
            best, box = size, rect
    return box


def check(root, row):
    names = [row["file"], row["next"]]
    a,b = [read(root / n) for n in names]
    if a.shape != b.shape:
        raise ValueError("Frame dimensions differ")
    h,w = a.shape[:2]
    mask = np.zeros((h,w), bool)
    sources = []
    for n in names:
        path = root / "mask" / n
        if path.is_file():
            m = read(path)
            if m.shape != a.shape:
                raise ValueError("Mask dimensions differ")
            mask |= m.mean(-1) >= 128
            sources.append(n)
    if len(sources) < 2:
        # Large co-located RGB change and ink/head colour at either endpoint.
        ink = lambda x: (x.max(-1) <= 35) | (x.min(-1) >= 220)
        mask |= (np.abs(a.astype("i2")-b).max(-1) >= 48) & (ink(a) | ink(b))
    valid = ~mask
    count = int(valid.sum())
    if not count:
        raise ValueError("No visible set pixels")
    area = tiles(valid.astype(int))
    start,end = lab(a),lab(b)
    delta = end-start
    delta[mask] = 0
    mean = delta.sum((0,1), dtype=float) / count
    local = tiles(delta) / np.maximum(area[...,None],1)
    ha,fa = features(start[...,0], valid, count)
    hb,fb = features(end[...,0], valid, count)
    energy = (ha+hb).sum(-1)
    distance = np.abs(ha-hb).sum(-1) / np.maximum(energy,1)
    structural = (distance > .45) & (energy >= 64)
    # Include flat prop interiors while cancelling uniform Lab shifts.
    colour = np.linalg.norm(local-mean, axis=-1) > 6
    changed = (structural | colour) & (area > 0)
    pct = lambda t: 100 * int(area[t].sum()) / count
    flags = []
    if changed.any():
        flags.append("set")
    if abs(mean[0]) > 3 or np.linalg.norm(mean[1:]) > 4:
        flags.append("colour")
    if fa > 2 or fb > 2:
        flags.append("flicker")
    return dict(shot=row.get("shot"), frame=row.get("frame"), file=names[0],
                next=names[1], masks=sources, heuristic=len(sources)<2,
                set_pixels=count, changed_pct=pct(changed),
                structural_pct=pct(structural), local_colour_pct=pct(colour),
                bbox_xyxy=largest(changed,area,h,w), delta_lab=mean.tolist(),
                thin_pct=[fa,fb], flags=flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    root = parser.parse_args().directory
    rows = json.loads((root/"kf.json").read_text(encoding="utf-8-sig"))["keyframes"]
    results = []
    print("shot frame  set%    dL    da    db   thin% A/B  flags")
    for row in rows:
        if not row.get("next"):
            continue
        try:
            r = check(root,row)
        except (OSError, ValueError, RuntimeError, KeyError, TypeError) as exc:
            r = dict(row, flags=["error"], error=str(exc))
            print(row.get("file"), "error", exc)
        else:
            print(r["shot"], r["frame"], "%6.2f %5.1f %5.1f %5.1f %5.2f/%5.2f" %
                  (r["changed_pct"], *r["delta_lab"], *r["thin_pct"]),
                  ",".join(r["flags"]) or "-")
        results.append(r)
    (root/"kfcheck.json").write_text(json.dumps({"pairs":results}, indent=2),
                                    encoding="utf-8")
    return int(any(r["flags"] for r in results))


if __name__ == "__main__":
    raise SystemExit(main())
