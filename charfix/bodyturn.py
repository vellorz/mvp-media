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



def cloth_mask(col, inside):
    """pixels of the dominant cloth: same HUE as the cloth median (+-12 deg) for coloured cloth, or low saturation for white /
    grey cloth; dark ink excluded. Hue survives the painted shade side, where colour ratios shift (dark gold goes orange)."""
    c8 = np.clip(col, 0, 255).astype(np.uint8)
    hsv = cv2.cvtColor(np.ascontiguousarray(c8), cv2.COLOR_RGB2HSV).astype(np.float32)
    h, sat, v = hsv[..., 0], hsv[..., 1] / 255, hsv[..., 2] / 255
    if not inside.any(): return inside
    hm = np.median(h[inside]); sm = np.median(sat[inside]); vm = np.median(v[inside])
    if sm < 0.15:
        m = (sat < 0.22)
    else:
        dh = np.abs(h - hm); dh = np.minimum(dh, 180 - dh)
        m = (dh < 6) & (sat > 0.35 * sm)
    return m & (v > 0.35 * vm)


def interior(a, w, drop=None):
    """v3: card colour inside the ink ring; the ink ring, dropped seams and the outside are filled ROW-WISE from the nearest
    interior pixel of the same row (cloth bands such as ties and belts simply continue to the edge; the light is taken out
    before the slide, so this no longer streaks), and rows with no interior pixel copy the nearest filled row."""
    al = (a[..., 3] > 128).astype(np.uint8)
    er = cv2.erode(al, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * w + 7, 2 * w + 7))) > 0
    if drop is not None: er = er & ~drop
    H, W = er.shape
    col = a[..., :3].astype(np.float32)
    X = np.broadcast_to(np.arange(W)[None, :], (H, W))
    left = np.where(er, X, -1); left = np.maximum.accumulate(left, axis=1)
    right = np.where(er, X, W); right = np.minimum.accumulate(right[:, ::-1], axis=1)[:, ::-1]
    dl = np.where(left >= 0, X - left, 10 ** 6); dr = np.where(right < W, right - X, 10 ** 6)
    src = np.where(dl <= dr, left, right)
    rows_ok = er.any(1)
    src = np.where(rows_ok[:, None], src, 0).clip(0, W - 1)
    out = col[np.arange(H)[:, None], src]
    if not rows_ok.all() and rows_ok.any():
        ok = np.nonzero(rows_ok)[0]
        near = ok[np.clip(np.searchsorted(ok, np.arange(H)), 0, len(ok) - 1)]
        out[~rows_ok] = out[near[~rows_ok]]
    # dropped seam pixels inside the body: average of the left and right neighbours (no hard edge)
    if drop is not None:
        lv = col[np.arange(H)[:, None], np.clip(left, 0, W - 1)]; rv = col[np.arange(H)[:, None], np.clip(right, 0, W - 1)]
        mid = drop & (left >= 0) & (right < W)
        out[mid] = 0.5 * (lv[mid] + rv[mid])
    return out, er


def shading(col, er):
    """baked light of a card as a function of the position ACROSS the body (u = -1 left edge .. +1 right edge, per row):
    median over all rows of the CLOTH luminance / cloth median, in 48 bins, lightly smoothed. Pixels near the dominant cloth
    colour only (ties, lanyards, badges, buttons left out, so they never ghost into the light). The across-the-body profile
    catches the painted rim shade (a narrow band at the edge) and ignores pocket and chain shadows (lumps in a 2D blur).
    The slide moves the cloth (albedo); this light stays where the camera sees it (Rick: light does not turn with the character)."""
    lum = col.mean(2)
    H, W = lum.shape
    if not er.any(): return np.ones((H, W), np.float32)
    cloth = er & cloth_mask(col, er)
    if cloth.sum() < 0.3 * er.sum(): cloth = er
    ref = float(np.median(lum[cloth]))
    anyr = er.any(1)
    x0 = np.where(anyr, er.argmax(1), 0).astype(np.float32)
    x1 = np.where(anyr, W - 1 - er[:, ::-1].argmax(1), W - 1).astype(np.float32)
    U = (np.arange(W, dtype=np.float32)[None, :] - (x0 + x1)[:, None] / 2) / np.maximum((x1 - x0)[:, None] / 2, 1)
    NB = 48
    b = np.clip(((U + 1) / 2 * NB).astype(int), 0, NB - 1)
    prof = np.ones(NB, np.float32)
    for k in range(NB):
        m = cloth & (b == k)
        if m.sum() > 20: prof[k] = np.median(lum[m]) / max(ref, 1.0)
        else: prof[k] = np.nan
    ok = ~np.isnan(prof)
    prof = np.interp(np.arange(NB), np.nonzero(ok)[0], prof[ok]) if ok.any() else np.ones(NB)
    prof = np.convolve(np.pad(prof, 2, mode='edge'), np.ones(5) / 5, mode='valid')
    field = np.interp(np.clip(U, -1, 1), np.linspace(-1, 1, NB), prof).astype(np.float32)
    field[~anyr] = 1.0
    return np.clip(field, 0.5, 1.5)


def turn_card(front, back, yaw, w=None):
    H, W = front.shape[:2]
    al = front[..., 3] > 128
    xs = np.nonzero(al.any(0))[0]
    x0, x1 = xs.min(), xs.max()
    cx = (x0 + x1) / 2.0; hw = (x1 - x0) / 2.0
    w = w or outline_w(front)
    tf, inf = interior(front, w)
    # C-H1: Rick's backs are clean solid fills -> thin ink strokes (centre seams, creases) inside the back drawing are refilled
    # from the surrounding cloth (normalized convolution, no inpaint smear)
    bk = back
    lum8 = bk[..., :3].mean(2).astype(np.uint8)
    blackhat = cv2.morphologyEx(lum8, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_RECT, (21, 1)))   # thin dark vertical lines
    cand = (blackhat > 10) & (bk[..., 3] > 128)
    cand &= cv2.erode((bk[..., 3] > 128).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * (w or 15) + 15,) * 2)) > 0
    # only LONG thin vertical strokes (centre seams, side creases) go; outlines of bows, pockets, belts stay (drawn details)
    n, lab, st, _ = cv2.connectedComponentsWithStats(cand.astype(np.uint8), 8)
    seam = np.zeros_like(cand)
    for i in range(1, n):
        if st[i, cv2.CC_STAT_HEIGHT] > 150 and st[i, cv2.CC_STAT_WIDTH] < 30: seam |= lab == i
    seam = cv2.dilate(seam.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    tb, inb = interior(bk, w, drop=seam)
    flat = None
    tf0 = tf.copy(); tb0 = tb.copy()                       # painted colours: cloth masks are taken here (the albedo of a shade side can saturate)
    sf, sb = shading(tf, inf), shading(tb, inb)
    tf = np.clip(tf / sf[..., None], 0, 255); tb = np.clip(tb / sb[..., None], 0, 255)   # albedo (light removed)
    # C-H1 / Rick #12: backs are ONE flat cloth fill. The approved back cards carry a painted two-tone shade panel that
    # survives the light removal as a crease at 165-180 deg; flatten every cloth pixel (same hue as the dominant cloth) to the
    # light tone. Drawn details of another colour (belts, braces, cross-belts, bows) are kept.
    if inb.any():
        cloth = cloth_mask(tb0, inb)
        if cloth[inb].mean() > 0.3:
            lum = tb.mean(2)
            lit = cloth & inb & (lum >= np.percentile(lum[cloth & inb], 60))
            # thin off-colour strokes left on the back (seam highlights, crease lines) go too; wide drawn details stay
            other = (inb & ~cloth).astype(np.uint8)
            thin = (other > 0) & ~(cv2.morphologyEx(other, cv2.MORPH_OPEN, np.ones((11, 11), np.uint8)) > 0)
            flat = np.median(tb[lit], axis=0)
            # match the FRONT cloth tone (Rick: back and front are one cloth) so the side hand-over has no tone step
            fcl = inf & cloth_mask(tf0, inf)
            fmc = np.median(tf0[fcl], axis=0) if fcl.any() else flat
            same = cloth_mask(np.array([[fmc, flat]], np.float32), np.array([[True, False]]))[0, 1]
            if fcl.sum() > 0.3 * inf.sum() and same:
                lumf = tf.mean(2); flat = np.median(tf[fcl & (lumf >= np.percentile(lumf[fcl], 60))], axis=0)
            tb[cloth | thin] = flat
    # front cloth flattens toward one tone as the body turns past 15 deg (fully flat by 60): the painted shade side of the
    # front card then never meets the flat back at the side hand-over as a tone step. Drawn details keep their colour.
    tflat = np.clip((abs(views.wrap(yaw)) - 15) / 45, 0, 1)
    if tflat > 0 and inf.any():
        fcl = cloth_mask(tf0, inf)
        if fcl[inf].mean() > 0.3:
            lumf = tf.mean(2)
            fl = np.median(tf[fcl & inf & (lumf >= np.percentile(lumf[fcl & inf], 40))], axis=0)
            if flat is not None: fl = flat
            tf[fcl] = tf[fcl] * (1 - tflat) + fl * tflat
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
    xf = (cxf[:, None] + sphi * hwf[:, None] * 0.88).astype(np.float32)
    xb = (cxb[:, None] - sphi * hwb[:, None] * 0.88).astype(np.float32)
    cf = cv2.remap(tf, xf, my.copy(), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    cb = cv2.remap(tb, xb, my.copy(), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    # soft hand-over front -> back cloth across the side seam (no hard vertical seam in profile)
    wf = np.clip(0.5 + cphi / 0.06, 0, 1)[..., None]   # narrow hand-over: wide blends ghost two-colour outfits
    col = cf * wf + cb * (1 - wf)
    # camera-fixed light: the front card's shading at the same relative position across the narrowed body
    xs_sh = (cxf[:, None] + u * hwf[:, None]).astype(np.float32)
    sh = cv2.remap(sf, xs_sh, my.copy(), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    col = np.clip(col * sh[..., None], 0, 255)
    out = np.zeros((H, W, 4), np.uint8)
    out[..., :3] = col.astype(np.uint8)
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
