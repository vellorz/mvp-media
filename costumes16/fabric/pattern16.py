"""Costume overlays. Run python pattern16.py demo out_dir."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

KINDS = "plaid quilt dots denim fleck ribs stripes_h stripes_v".split()
M = np.array([[.4124564, .3575761, .1804375],
              [.2126729, .7151522, .0721750],
              [.0193339, .1191920, .9503041]])
WHITE = M.sum(axis=1)
BOX = getattr(Image, "Resampling", Image).BOX


def _rgb(value):
    a = np.asarray(value, dtype=float)
    if a.shape != (3,) or not ((0 <= a) & (a <= 255)).all():
        raise ValueError("Expected three sRGB channels in 0..255")
    return np.rint(a).astype(np.uint8)


def _tone(base, delta):
    c = _rgb(base) / 255.
    linear = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055)**2.4)
    t = M @ linear / WHITE
    d = 6 / 29
    f = np.where(t > d**3, np.cbrt(t), t / (3*d*d) + 4/29)
    # Lab a* and b* are proportional to differences of f components.
    fy = np.clip(f[1] + delta / 116, 17/116, 1)

    def convert(k):
        g = fy + k * (f - f[1])
        xyz = WHITE * np.where(g > d, g**3, 3*d*d*(g - 4/29))
        return np.linalg.solve(M, xyz)

    lo, hi = 0., 1.
    for _ in range(16):
        k = (lo + hi) / 2
        v = convert(k)
        if v.min() >= -1e-8 and v.max() <= 1 + 1e-8:
            lo = k
        else:
            hi = k
    v = convert(lo).clip(0, 1)
    return _rgb(255 * np.where(v <= .0031308, 12.92*v,
                               1.055*v**(1/2.4) - .055))


def _mask(a, base):
    dist = np.abs(a[..., :3].astype(np.int16) - base).sum(axis=2)
    return (a[..., 3] > 128) & (dist <= 25)


def _finish(card, a):
    result = card.copy()
    result.paste(Image.fromarray(a))
    return result


def overlay(card_rgba: Image.Image, kind: str, base_rgb,
            scale_px=None, seed=0) -> Image.Image:
    """scale_px is the torso width. Coordinates stay anchored to the card."""
    if card_rgba.mode != "RGBA" or kind not in KINDS:
        raise ValueError("Expected RGBA and a kind in " + str(KINDS))
    s = float(300 if scale_px is None else scale_px)
    if not np.isfinite(s) or s <= 0:
        raise ValueError("Expected a positive finite torso width")
    base = _rgb(base_rgb)
    a = np.array(card_rgba)
    mask = _mask(a, base)
    rows, cols = np.nonzero(mask)
    if not rows.size:
        return card_rgba.copy()
    y0, y1 = rows.min(), rows.max()+1
    x0, x1 = cols.min(), cols.max()+1
    h, w = int(y1-y0), int(x1-x0)
    unit = 300 / s
    x = (x0 + .25 + np.arange(2*w)[None, :]*.5)*unit
    y = (y0 + .25 + np.arange(2*h)[:, None]*.5)*unit
    z = np.zeros((2*h, 2*w), np.int8)

    def distance(t, p):
        return abs((t + p/2) % p - p/2)

    if kind == "plaid":
        u, v = distance(x, 54), distance(y, 54)
        z[np.minimum(u, v) < 6] = -10
        z[np.maximum(u, v) < 6] = -18
        z[np.minimum(abs(u-11), abs(v-11)) < 1] = 8
    elif kind == "quilt":
        u, v = x+y, x-y
        z[np.minimum(distance(u-4, 60), distance(v-4, 60)) < 1.5] = 8
        z[np.minimum(distance(u, 60), distance(v, 60)) < 2.5] = -14
    elif kind == "dots":
        u = x - 24*(np.floor(y/48) % 2)
        z[distance(u, 48)**2 + distance(y-24, 48)**2 <= 81] = 10
    elif kind == "denim":
        r = (x-x.mean())/105
        t = (y-y.mean())/160
        z[:] = np.rint(9*np.exp(-r*r-t*t))
        z[(x+y) % 7 < 1] = -10
        z[(x+y+3) % 7 < .6] = 10
    elif kind == "fleck":
        rng = np.random.default_rng(seed)
        ink = Image.new("L", (2*w, 2*h))
        draw = ImageDraw.Draw(ink)
        for _ in range(round(w*h*unit**2/125)):
            i, j = rng.random(2) * (2*w, 2*h)
            length = rng.uniform(6, 16)/unit
            rise = rng.choice([-1, 1]) * length * .45
            draw.line((i, j, i+length, j+rise), int(rng.integers(1, 3)),
                      width=max(1, round(3/unit)))
        z = np.array([0, -12, 9], np.int8)[np.asarray(ink)]
    else:
        axis = y if kind == "stripes_h" else x
        p, band = (15, 3) if kind == "ribs" else (42, 13)
        u = axis % p
        z[:] = np.where(u < band, -12, np.where(u < band+2, 8, 0))

    rgb = a[y0:y1, x0:x1, :3]
    hi = rgb.repeat(2, 0).repeat(2, 1)
    for delta in np.unique(z):
        if delta:
            hi[z == delta] = _tone(base, int(delta))
    low = np.asarray(Image.fromarray(hi).resize((w, h), BOX))
    keep = mask[y0:y1, x0:x1] & (z.reshape(h, 2, w, 2) != 0).any((1, 3))
    rgb[keep] = low[keep]
    rgb[keep & (rgb == 0).all(axis=2)] = 1
    result = _finish(card_rgba, a)
    result.info["_pattern16"] = (tuple(map(int, base)), Image.fromarray(mask))
    return result


def stitch(card_rgba, path_pts, colour=None, dash=14, gap=10, width=5):
    """Use original fabric mask after overlay, else sample the seam corridor."""
    if card_rgba.mode != "RGBA":
        raise ValueError("Expected RGBA")
    pts = np.asarray(list(path_pts), float)
    if not np.isfinite([dash, gap, width]).all() or min(dash, width) <= 0 or gap < 0:
        raise ValueError("Invalid seam dimensions")
    if len(pts) < 2:
        return card_rgba.copy()
    if pts.shape != (len(pts), 2) or not np.isfinite(pts).all():
        raise ValueError("Expected finite (x, y) points")
    w, h = card_rgba.size
    ink = np.zeros((2*h, 2*w), np.uint8)
    offset = 0.
    for p, q in zip(pts, pts[1:]):
        length = np.linalg.norm(q-p)
        if not length:
            continue
        dx, dy = (q-p)/length
        x0, y0 = np.maximum(0, np.floor(2*np.minimum(p, q)-width)).astype(int)
        x1, y1 = np.minimum((2*w, 2*h), np.ceil(2*np.maximum(p, q)+width)).astype(int)
        if x1 > x0 and y1 > y0:
            x = np.arange(x0, x1)[None, :]*.5 + .25 - p[0]
            y = np.arange(y0, y1)[:, None]*.5 + .25 - p[1]
            along = x*dx + y*dy
            across = y*dx - x*dy
            hit = (along >= 0) & (along < length) & (abs(across) <= width/2)
            hit &= (offset+along) % (dash+gap) < dash
            ink[y0:y1, x0:x1][hit] = 255
        offset += length
    alpha = np.asarray(Image.fromarray(ink).resize((w, h), BOX))
    a = np.array(card_rgba)
    visible = (alpha > 0) & (a[..., 3] > 128)
    if not visible.any():
        return card_rgba.copy()
    meta = card_rgba.info.get("_pattern16")
    if meta and meta[1].size == (w, h):
        base, original = meta
        visible &= np.asarray(original, dtype=bool)
    else:
        values, counts = np.unique(a[..., :3][visible], axis=0, return_counts=True)
        base = values[counts.argmax()]
        visible &= _mask(a, base)
    thread = _tone(base, -14) if colour is None else _rgb(colour)
    if not thread.any():
        thread = np.ones(3, np.uint8)
    mix = alpha[visible][:, None]/255.
    rgb = a[..., :3]
    rgb[visible] = np.rint(rgb[visible]*(1-mix) + thread*mix)
    rgb[visible & (rgb == 0).all(axis=2)] = 1
    return _finish(card_rgba, a)


def demo(out_dir):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    base = (105, 147, 175)
    bean = Image.new("RGBA", (600, 840))
    ImageDraw.Draw(bean).rounded_rectangle(
        (0, 0, 599, 839), radius=275, fill=base+(255,),
        outline=(67, 36, 65, 255), width=30)
    bean = bean.resize((300, 420), BOX)
    original = np.asarray(bean)
    protected = ~_mask(original, _rgb(base))
    sheet = Image.new("RGB", (1280, 920), "#f4efe7")
    for i, kind in enumerate(KINDS):
        card = overlay(bean, kind, base)
        assert card.tobytes() == overlay(bean, kind, base).tobytes()
        if kind == "denim":
            for x in (48, 60):
                card = stitch(card, [(x, 90), (x, 210), (x, 330)])
        pixels = np.asarray(card)
        assert np.array_equal(pixels[protected], original[protected])
        assert np.array_equal(pixels[..., 3], original[..., 3])
        assert np.any(pixels != original)
        card.save(out / (kind + ".png"))
        pos = (10+320*(i%4), 10+460*(i//4))
        sheet.paste(card, pos, card)
        ImageDraw.Draw(sheet).text((pos[0]+110, pos[1]+425), kind, fill="#432441")
    sheet.save(out / "sheet.png")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] != "demo":
        raise SystemExit("Usage: python pattern16.py demo out_dir")
    demo(sys.argv[2])
