"""bodyturn.py (track C, Dec 19 2026; fix 1, rules 715/716 a+b): 2D body turn drawings.

For each kind, draws the torso card at every BODY_STEP (15 deg) from -180 to 180 from the approved front and back
torso cards (ygfz4h render-test/rvk3/bodycards16c <kind>_btop.png / <kind>_btopback.png):
  (a) the outfit is the unwrapped round body (front + back) sliding across the card with cylinder foreshortening:
      output column u in [-1, 1] shows body angle phi = asin(u) - yaw; cos(phi) >= 0 -> front card at sin(phi),
      else back card at -sin(phi).
  (b) the card narrows like a door, width 0.62 + 0.38*|cos yaw|; the silhouette is the card's own (front alpha,
      horizontally scaled about the card centre) and the ink outline is redrawn at the card's own width (not thinned).
Output: <kind>_btop_y+045.png etc. (views.body_card names). Flat and camera-facing: nothing here is a 3D rotation.

Usage: python3 bodyturn.py BODYDIR OUTDIR [kind,kind|all]
"""
import os, sys, glob, math
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import views

INK = (49, 27, 41)


def load(p): return np.array(Image.open(p).convert('RGBA'))


def outline_w(a):
    """ink width of a card: median run of dark pixels from the alpha edge inward on the middle rows."""
    al = a[..., 3] > 128
    ys = np.nonzero(al.any(1))[0]
    runs = []
    for y in range(int(ys.min() + 0.3 * (ys.max() - ys.min())), int(ys.min() + 0.7 * (ys.max() - ys.min())), 7):
        xs = np.nonzero(al[y])[0]
        if len(xs) == 0: continue
        x = xs.min(); n = 0
        while x + n < a.shape[1] and al[y, x + n] and np.abs(a[y, x + n, :3].astype(int) - np.array(INK)).sum() < 60: n += 1
        runs.append(n)
    return int(np.median(runs)) if runs else 15


def interior(a, w):
    """card colour with the ink ring and the outside replaced by the nearest interior pixel (no dark bleed)."""
    from scipy import ndimage
    al = (a[..., 3] > 128).astype(np.uint8)
    er = cv2.erode(al, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * w + 7, 2 * w + 7))) > 0
    _, (iy, ix) = ndimage.distance_transform_edt(~er, return_indices=True)
    return a[iy, ix, :3].copy(), er


def turn_card(front, back, yaw, w=None):
    H, W = front.shape[:2]
    al = front[..., 3] > 128
    xs = np.nonzero(al.any(0))[0]
    x0, x1 = xs.min(), xs.max()
    cx = (x0 + x1) / 2.0; hw = (x1 - x0) / 2.0
    w = w or outline_w(front)
    tf, inf = interior(front, w)
    tb, inb = interior(back, w)
    d = views.door(yaw)
    # silhouette: front alpha scaled about cx
    X = np.arange(W, dtype=np.float32)
    srcx = (X - cx) / d + cx
    mx = np.broadcast_to(srcx[None, :], (H, W)).astype(np.float32)
    my = np.broadcast_to(np.arange(H, dtype=np.float32)[:, None], (H, W)).astype(np.float32)
    alpha = cv2.remap(front[..., 3], mx, my, cv2.INTER_LINEAR, borderValue=0)
    sil = alpha > 128
    # interior colour by cylinder slide, per row (the bean narrows at the shoulders and the bottom)
    def row_ext(m):
        anyr = m.any(1)
        x0r = np.where(anyr, m.argmax(1), cx).astype(np.float32)
        x1r = np.where(anyr, W - 1 - m[:, ::-1].argmax(1), cx).astype(np.float32)
        return (x0r + x1r) / 2, np.maximum((x1r - x0r) / 2, 1)
    cxf, hwf = row_ext(al)
    cxb, hwb = row_ext(back[..., 3] > 128)
    Xg = np.broadcast_to(X[None, :], (H, W))
    u = np.clip((Xg - cxf[:, None]) / (hwf[:, None] * d), -0.999, 0.999)
    phi = np.arcsin(u) - math.radians(views.wrap(yaw))
    cphi, sphi = np.cos(phi), np.sin(phi)
    xf = (cxf[:, None] + sphi * hwf[:, None] * 0.96).astype(np.float32)
    xb = (cxb[:, None] - sphi * hwb[:, None] * 0.96).astype(np.float32)
    cf = cv2.remap(tf, xf, my.copy(), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    cb = cv2.remap(tb, xb, my.copy(), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    front_side = cphi >= 0
    col = np.where(front_side[..., None], cf, cb)
    out = np.zeros((H, W, 4), np.uint8)
    out[..., :3] = col
    out[..., 3] = np.where(sil, 255, 0)
    # ink outline at the card's own width
    s8 = sil.astype(np.uint8)
    er = cv2.erode(s8, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * w + 1, 2 * w + 1)))
    ring = sil & (er == 0)
    out[ring, :3] = INK
    # antialias edge from the remapped alpha
    out[..., 3] = np.clip(alpha, 0, 255).astype(np.uint8)
    out[~sil & (alpha > 0), :3] = INK
    return out


def run(bodydir, outdir, kinds):
    os.makedirs(outdir, exist_ok=True)
    for k in kinds:
        fp = os.path.join(bodydir, f'{k}_btop.png'); bp = os.path.join(bodydir, f'{k}_btopback.png')
        if not (os.path.exists(fp) and os.path.exists(bp)):
            print('skip', k); continue
        front, back = load(fp), load(bp)
        w = outline_w(front)
        n = 0
        for y in range(-180, 181, views.BODY_STEP):
            if y == -180: continue
            Image.fromarray(turn_card(front, back, y, w)).save(os.path.join(outdir, '%s_btop_y%+04d.png' % (k, y)))
            n += 1
        print(k, 'cards', n, 'ink', w, flush=True)


if __name__ == '__main__':
    bd, od = sys.argv[1], sys.argv[2]
    ks = sys.argv[3].split(',') if len(sys.argv) > 3 and sys.argv[3] != 'all' else \
        sorted({os.path.basename(p)[:-9] for p in glob.glob(os.path.join(bd, '*_btop.png'))})
    run(bd, od, ks)
