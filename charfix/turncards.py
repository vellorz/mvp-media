"""turncards.py  (track C, mock run Dec 19 2026; fixes 1, 4, 14)

Draws the missing TURN VIEWS of every face2 head card, in 2D, from the approved front cards
(ygfz4h render-test/rvk3/face2cards, flat-hair commit bbd03a69 or later). Rules 715/716 (the turn is 2D):
a character stays one flat camera-facing card; a turn is a 1-frame swap to a drawn view.

Views written per kind and face key (facing screen RIGHT is drawn, LEFT is the mirror, rule 716 c):
  <kind>_h_<key>@QR.png / @QL.png   three-quarter: features slide toward the turn (centroid +14 % head width,
                                    Rick 6-16 %), far eye narrows (eye spacing 78 %, Rick ~75 %), mouth slides
                                    off-centre, NO nose (owner Dec 19), far ear, more hair on
                                    the far side.
  <kind>_h_<key>@PR.png / @PL.png   profile: one eye + one brow at the front, half mouth on the front edge,
                                    NO nose (owner Dec 19), ear mid-head, hair covers the back half,
                                    glasses become one lens + temple arm.
  <kind>_h_back@B.png               back of head (fix 4): hair mass covers the crown (short hair down to the
                                    eye line, long hair to ~75 % of the head, buns/tufts kept, side-tuft
                                    styles wrap a band round the back), no features. Bald/hat kinds keep the
                                    plain disc (matches Rick #04 f349 captain back = plain disc under the hat).

Usage:  python3 turncards.py SRC_DIR OUT_DIR [kind,kind|all] [key,key|all]
Deterministic (rule 718): no randomness, same input -> same bytes.
"""
import os, sys, glob, json
import numpy as np, cv2
from PIL import Image

RX_OUT, RY_OUT = 402.0, 387.0      # head disc incl. ink (faces152 W=754), measured on postman/choirman/sailor/gent
INK_W = 26                         # ring ink thickness (px)
RX_IN, RY_IN = RX_OUT - INK_W, RY_OUT - INK_W
CX = 512.0
# kinds whose hair is a ring round the head (monk tonsure): the back card keeps the ring, turned views add no back hair
STYLE_OVERRIDE = {'monk': 'ring'}
# back view only: side-tuft kinds wear 3D hats over the crown -> full Rick cap; gent's front is bald (bicorne 3D hat) -> plain back like Rick's bald/hat backs (#04 f349)
PROFILE_EYE_X = 702 + 0.12 * 2 * RX_OUT
PROFILE_MOUTH_X = CX + 0.62 * RX_IN + 0.08 * 2 * RX_OUT
BACK_STYLE = {'boyF': 'short', 'guestM': 'short', 'organbuilder': 'short', 'gent': 'none'}   # shopman: no hat -> keeps his own side tufts ('side')
# ears on 3/4 + profile views: owner Dec 20 asked to match Rick; set by track Q's Q13 Rick count (EARS=0 drops them)
EARS = os.environ.get('EARS', '0') == '1'   # Q13a: Rick shows ears 0/174 poses (11 videos) -> OFF by default
INK = (49, 27, 41)
SKIN = (251, 244, 241)
SHADE = (220, 214, 212)

# ---------------------------------------------------------------- geometry / colour helpers

def load(p):
    return np.array(Image.open(p).convert('RGBA'))


def save(a, p):
    Image.fromarray(a.astype(np.uint8), 'RGBA').save(p, optimize=False, compress_level=6)


def disc_cy(back):
    col = np.nonzero(back[:, 500:524, 3].max(1) > 128)[0]
    return float(col.max()) - RY_OUT


def ell_mask(shape, cx, cy, rx, ry):
    m = np.zeros(shape[:2], np.uint8)
    cv2.ellipse(m, (int(round(cx)), int(round(cy))), (int(round(rx)), int(round(ry))), 0, 0, 360, 255, -1)
    return m > 0


def cdist(a, col):
    return np.sqrt(((a[..., :3].astype(float) - np.array(col, float)) ** 2).sum(-1))


def hair_info(front, cy):
    """hair mask, hair colour and style ('none', 'short', 'long', 'side') from a front card with features removed."""
    a = front[..., 3] > 128
    skinlike = (cdist(front, SKIN) < 28) | (cdist(front, SHADE) < 22)
    ring = ell_mask(front.shape, CX, cy, RX_OUT + 10, RY_OUT + 10) & ~ell_mask(front.shape, CX, cy, RX_IN - 10, RY_IN - 10)
    inky = cdist(front, INK) < 45
    hair = a & ~skinlike & ~inky & ~ring
    n, lab, st, _ = cv2.connectedComponentsWithStats((a & inky & ~ring).astype(np.uint8), 8)
    for i in range(1, n):                       # dark (ink-coloured) hair masses: big solid blobs, not outlines
        if st[i, cv2.CC_STAT_AREA] > 5000:
            blob = lab == i
            hair |= blob
    # drop tiny specks
    n, lab, st, _ = cv2.connectedComponentsWithStats(hair.astype(np.uint8), 8)
    keep = np.zeros_like(hair)
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] > 400: keep |= lab == i
    hair = keep
    if hair.sum() < 3000:
        return hair, None, 'none'
    nonink = hair & ~inky
    col = np.median(front[nonink][:, :3], 0) if nonink.sum() > 0.25 * hair.sum() else np.median(front[hair][:, :3], 0)
    inner = ell_mask(front.shape, CX, cy, RX_IN, RY_IN)
    hin = hair & inner
    if hin.sum() < 2500:
        # side tufts (bald top, hair beside the ears): hair on both sides at ear height, outside the disc
        band = hair[int(cy - 0.3 * RY_IN):int(cy + 0.5 * RY_IN)]
        l = band[:, :int(CX - 0.8 * RX_IN)].sum(); r = band[:, int(CX + 0.8 * RX_IN):].sum()
        if l > 1500 and r > 1500:
            return hair, tuple(int(c) for c in col), 'side'
        return hair, tuple(int(c) for c in col), 'none'
    ys, xs = np.nonzero(hin)
    central = hin[:, int(CX - 0.45 * RX_IN):int(CX + 0.45 * RX_IN)].sum()
    if central < 0.08 * hin.sum():
        style = 'side'
    else:
        low = hin[int(cy + 0.05 * RY_IN):, :].sum()
        style = 'long' if low > 0.12 * hin.sum() else 'short'
    return hair, tuple(int(c) for c in col), style


def paint_hair(img, region, col, cy, strands=True, top=None):
    """fill region with the hair colour, a soft vertical depth gradient (depth16 look) and a few strand lines."""
    if col is None or not region.any():
        return
    H, W = region.shape
    ys = np.arange(H)[:, None].astype(float)
    y0 = top if top is not None else cy - RY_IN
    t = np.clip((ys - y0) / (2 * RY_IN), 0, 1)
    shade = 1.0 - 0.16 * t
    rgb = np.clip(np.array(col, float)[None, None, :] * shade[..., None], 0, 255)
    rgb = np.broadcast_to(rgb, (H, W, 3))
    img[region, :3] = rgb[region]
    img[region, 3] = 255
    if strands:
        dark = tuple(int(c * 0.72) for c in col)
        m = np.zeros((H, W), np.uint8)
        cx0, cyc = int(CX), int(cy - 0.55 * RY_IN)
        for dx in (-0.55, -0.22, 0.12, 0.42):
            p0 = (cx0 + int(dx * 0.25 * RX_IN), cyc)
            p1 = (cx0 + int(dx * RX_IN), int(cy + 0.15 * RY_IN))
            pm = (int((p0[0] + p1[0]) / 2 + dx * 40), int((p0[1] + p1[1]) / 2))
            pts = np.array([p0, pm, p1], np.int32)
            cv2.polylines(m, [pts], False, 255, 7, cv2.LINE_AA)
        sel = (m > 127) & region
        img[sel, :3] = dark


def ink_edge(img, region, clip, w=9):
    """ink line on the boundary of region, kept inside clip."""
    r = region.astype(np.uint8) * 255
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (w, w))
    edge = (cv2.dilate(r, k) > 0) & ~(cv2.erode(r, k) > 0) & clip
    img[edge, :3] = INK
    img[edge, 3] = 255


def ycut_mask(shape, cy, style):
    H, W = shape[:2]
    xs = np.arange(W)[None, :].astype(float)
    ys = np.arange(H)[:, None].astype(float)
    # C-H1 (Helium, Rick #12 f671): Rick's back hair cap covers 60.9 % of head height from the crown, smooth curved edge.
    # short: edge centre at cy + 0.16 RY_IN + 34 sag ~ 61 % (was 52 %); long hair hangs lower.
    y0 = cy + (0.45 * RY_IN if style == 'long' else 0.16 * RY_IN)
    yc = y0 + 34 * (1 - ((xs - CX) / RX_IN) ** 2)
    return ys < yc


# ---------------------------------------------------------------- feature extraction

def features(card, back, cy):
    """feature layer (eyes, brows, mouth, glasses, moustache, sweat...) = card minus the featureless back card,
    restricted to the face zone. Returns (mask, base) where base = card with features painted out."""
    zone = ell_mask(card.shape, CX, cy + 10, RX_IN * 0.93, RY_IN * 0.86)
    d = np.abs(card.astype(int) - back.astype(int)).sum(-1) > 36
    m = d & zone
    m = cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    m &= zone
    base = card.copy()
    base[m] = back[m]
    return m, base


def comps(mask):
    n, lab, st, cen = cv2.connectedComponentsWithStats(mask.astype(np.uint8), 8)
    return [(lab == i, st[i], cen[i]) for i in range(1, n) if st[i, cv2.CC_STAT_AREA] >= 12]


def remap_x(layer, mask, xmap_src):
    """horizontal remap: output column x takes source column xmap_src[x]. layer RGBA, mask bool."""
    H, W = mask.shape
    mx = np.broadcast_to(xmap_src[None, :].astype(np.float32), (H, W)).copy()
    my = np.broadcast_to(np.arange(H, dtype=np.float32)[:, None], (H, W)).copy()
    L = layer.copy(); L[~mask] = 0
    out = cv2.remap(L, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    om = cv2.remap(mask.astype(np.uint8) * 255, mx, my, cv2.INTER_LINEAR, borderValue=0) > 110
    return out, om


def inv_piecewise(src_pts, dst_pts, W=1024):
    """x_out -> x_src for a monotone piecewise-linear map src->dst."""
    xo = np.arange(W, dtype=float)
    return np.interp(xo, dst_pts, src_pts)


def over(dst, src, m):
    dst[m, :3] = src[m, :3]
    dst[m, 3] = 255


# ---------------------------------------------------------------- nose / ear

def nose(img, cy, r, y_off=0.20):
    """bump on the right silhouette: skin filled, ink outlined, ring opened where it joins the face."""
    y = int(cy + y_off * RY_IN)
    dy = (y - cy) / RY_OUT
    xe = CX + (RX_OUT - INK_W / 2) * np.sqrt(max(0.0, 1 - dy * dy))
    c = (int(xe + r * 0.45), y)
    cv2.ellipse(img, c, (int(r + INK_W * 0.75), int(r * 0.85 + INK_W * 0.75)), 0, 0, 360, (*INK, 255), -1, cv2.LINE_AA)
    cv2.ellipse(img, c, (int(r), int(r * 0.85)), 0, 0, 360, (*SKIN, 255), -1, cv2.LINE_AA)
    cv2.ellipse(img, (int(xe - r * 0.25), y), (int(r * 1.0), int(r * 0.80)), 0, 0, 360, (*SKIN, 255), -1, cv2.LINE_AA)
    return c


def ear(shape, cx, cy, rx=30, ry=46):
    layer = np.zeros((*shape[:2], 4), np.uint8)
    cv2.ellipse(layer, (int(cx), int(cy)), (rx + 11, ry + 11), 0, 0, 360, (*INK, 255), -1, cv2.LINE_AA)
    cv2.ellipse(layer, (int(cx), int(cy)), (rx, ry), 0, 0, 360, (*SKIN, 255), -1, cv2.LINE_AA)
    cv2.ellipse(layer, (int(cx + rx * 0.15), int(cy + ry * 0.05)), (int(rx * 0.42), int(ry * 0.5)), 0, 110, 250, (*INK, 255), 6, cv2.LINE_AA)
    return layer


def hairline_region(shape, cy, style, x_eye, x_top):
    """back-hair region for turned views: hairline runs from x_top at the crown to x_eye at the eye line."""
    X = np.arange(shape[1])[None, :].astype(float)
    Y = np.arange(shape[0])[:, None].astype(float)
    t = np.clip((cy - Y) / RY_IN, -1, 1)                       # 0 at eye line, 1 at crown
    xh = x_eye + (x_top - x_eye) * np.clip(t, 0, 1) ** 0.8
    return (X < xh) & ycut_mask(shape, cy, style)


def side_band(shape, cy, ys_min, ys_max, cx_band, rx_band, sag=36):
    X = np.arange(shape[1])[None, :].astype(float)
    Y = np.arange(shape[0])[:, None].astype(float)
    sag_x = sag * (1 - np.clip(((X - CX) / RX_IN) ** 2, 0, 1))
    band = (Y >= ys_min + sag_x) & (Y <= ys_max + sag_x)
    return band & ((((X - cx_band) / rx_band) ** 2) <= 1.0)


def under(card, layer):
    """put layer behind card (alpha over)."""
    a = card[..., 3:4].astype(float) / 255
    out = card.astype(float) * a + layer.astype(float) * (1 - a)
    out[..., 3] = np.maximum(card[..., 3], layer[..., 3])
    return out.astype(np.uint8)


# ---------------------------------------------------------------- views

def view_back(back, front_base, cy, style=None):
    hair, col, style0 = hair_info(front_base, cy)
    style = style or style0
    out = back.copy()
    if style in ('none', 'ring'):
        return out, style
    inner = ell_mask(back.shape, CX, cy, RX_IN, RY_IN)
    if style == 'horseshoe':
        Y = np.arange(back.shape[0])[:, None]
        region = inner & ycut_mask(back.shape, cy, 'short') & (Y > cy - 0.30 * RY_IN)
    elif style == 'side':
        ys = np.nonzero(hair[:, :int(CX - 0.8 * RX_IN)].any(1) | hair[:, int(CX + 0.8 * RX_IN):].any(1))[0]
        if len(ys) == 0: ys = np.nonzero(hair.any(1))[0]   # C-A2: side tufts inside 80 % -> use all hair rows
        if len(ys) == 0: ys = np.array([int(cy - 0.2 * RY_IN), int(cy + 0.2 * RY_IN)])
        # bald with side tufts: seen from behind the tufts join into one fringe that fills the lower back of the head
        # down to the nape (crown stays bald). The top edge dips in the middle (U), so it never reads as a headband.
        ytop = ys.min() + 0.15 * (ys.max() - ys.min())
        H, W = back.shape[:2]
        Y, X = np.mgrid[0:H, 0:W]
        u = np.clip((X - CX) / RX_IN, -1, 1)
        top = ytop + 0.18 * RY_IN * (1 - u ** 2)
        bot = cy + 0.95 * RY_IN - 0.30 * RY_IN * u ** 2         # nape: lower in the middle, follows the skull
        region = inner & (Y > top) & (Y < bot)
    else:
        region = inner & ycut_mask(back.shape, cy, style)
    paint_hair(out, region, col, cy, strands=False)   # C-H1: Rick back hair is a clean solid cap, no comb lines / seam
    ink_edge(out, region, inner, w=7)
    # put the front hair that sits OUTSIDE the disc back on top (buns, tufts, pins)
    outside = hair & ~inner
    out[outside] = front_base[outside]
    return out, style


def view_q(card, back, base, fm, cy, hair_style, hair_col):
    out = base.copy()
    inner = ell_mask(card.shape, CX, cy, RX_IN, RY_IN)
    # more hair on the far (left) side
    if hair_style in ('short', 'long'):
        far = inner & hairline_region(card.shape, cy, hair_style, CX - 0.78 * RX_IN, CX - 0.45 * RX_IN)
        paint_hair(out, far, hair_col, cy, strands=False)
        ink_edge(out, far, inner, w=9)
    # features: far eye at 416 -> 545 (x .8 width), near eye 625 -> 708; edges fixed
    # the same scale runs to the outer rim of ring eyes and glasses (they reach x 285-740): with the knots at 380/661 their
    # outer half was stretched 1.55x and the ring turned into a teardrop (Dec 21, shock faces)
    s = [CX - RX_OUT, 285, 452, 589, 661, 700, CX + RX_OUT]
    d = [CX - RX_OUT, 440, 574, 672, 744, 782, CX + RX_OUT]
    xm = inv_piecewise(s, d, card.shape[1])
    lay, lm = remap_x(card, fm, xm)
    lm &= inner
    over(out, lay, lm)
    # owner Dec 19 23:05: NO noses on any view (face2 is nose-free); nose() kept only for reference, never called
    eaar = ear(card.shape, CX - RX_OUT + 6, cy + 0.08 * RY_IN, 26, 42)
    out = under(out, eaar) if (hair_style != 'long' and EARS) else out
    return out


_BALD = None


def front_clear(base, cy):
    """profile only: hair that hangs down the FACING side (a side lock or tuft) sits in front of the nose line from the side and
    covers the eye (draft check Q39). Below the fringe the facing side becomes the plain head outline (assets/bald_head.png)."""
    global _BALD
    if _BALD is None: _BALD = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', 'bald_head.png'))
    H, W = base.shape[:2]; X = np.arange(W)[None, :]; Y = np.arange(H)[:, None]
    hair, hcol, _ = hair_info(base, cy)
    a = base[..., 3] > 128
    bald = cv2.warpAffine(_BALD, np.float32([[1, 0, 0], [0, 1, cy - disc_cy(_BALD)]]), (W, H))
    side = X > CX + 0.45 * RX_IN
    h = hair & a
    low = side & (Y > cy - 0.12 * RY_IN) & (Y < cy + 0.95 * RY_IN) & h
    if low.sum() < 900: return base                                          # nothing hangs in front of the face
    # the fringe: hair joined to the crown at the middle of the forehead
    mid = np.nonzero(h[:int(cy), int(CX) - 12:int(CX) + 13].all(1))[0]
    fringe = len(mid) > 40
    yc = (mid.max() + 26) if fringe else -1        # + X slope below: the cut rises toward the outline like a combed lock
    if fringe: yc = yc - 0.10 * np.clip(X - (CX + 0.45 * RX_IN), 0, None)
    zone = (X > CX + 0.30 * RX_IN) & (Y > yc)
    out = base.copy(); out[zone] = bald[zone]
    if fringe:                                                               # close the cut end of the fringe with the hair's own ink line
        body = (cv2.dilate(h.astype(np.uint8), np.ones((13, 13))) > 0) & a
        out[body & ~zone & (Y > yc - 10) & (X > CX + 0.28 * RX_IN)] = (*INK, 255)
    return out


def view_p(card, back, base, fm, cy, hair_style, hair_col):
    out = front_clear(base, cy)
    inner = ell_mask(card.shape, CX, cy, RX_IN, RY_IN)
    X = np.arange(card.shape[1])[None, :]
    Y = np.arange(card.shape[0])[:, None]
    if hair_style in ('short', 'long'):
        region = inner & hairline_region(card.shape, cy, hair_style, CX - 0.30 * RX_IN, CX + 0.30 * RX_IN)
        paint_hair(out, region, hair_col, cy)
        ink_edge(out, region, inner, w=9)
    elif hair_style == 'side':
        hair, _, _ = hair_info(base, cy)
        ys = np.nonzero(hair[:, :int(CX - 0.8 * RX_IN)].any(1) | hair[:, int(CX + 0.8 * RX_IN):].any(1))[0]
        if len(ys) == 0: ys = np.nonzero(hair.any(1))[0]   # C-A2: side tufts inside 80 % -> use all hair rows
        if len(ys) == 0: ys = np.array([int(cy - 0.2 * RY_IN), int(cy + 0.2 * RY_IN)])
        region = inner & ell_mask(card.shape, CX - 0.95 * RX_IN, (ys.min() + ys.max()) / 2, 0.26 * RX_IN, 0.36 * (ys.max() - ys.min()))
        paint_hair(out, region, hair_col, cy, strands=False)
        ink_edge(out, region, inner, w=9)
    ylim = cy + (KIND_SPLIT if KIND_SPLIT > 0.31 else 0.25) * RY_IN     # eyes/brows above, mouth/moustache below
    isup, near_side = Y < ylim, X >= 492
    # whole marks, never sliced: an eye that hangs below the split row (tall ovals, rings) was cut in two and its lower
    # half slid off with the mouth (Dec 21, seen on mum/customer/boyL smile). Glasses and other wide marks keep the split.
    isup = np.broadcast_to(isup, fm.shape).copy(); near_side = np.broadcast_to(near_side, fm.shape).copy()
    for m, st, cen in comps(fm):
        x, y, w, h = st[:4]
        if w > 0.30 * 2 * RX_IN: continue
        isup[m] = cen[1] < cy + KIND_SPLIT * RY_IN; near_side[m] = cen[0] >= CX
    up = fm & isup & near_side
    lo = fm & ~isup
    # eye/brow: near-eye centre 625 -> PROFILE_EYE_X, width x.78. Astra A3 (Dec 20, Rick #07, n=2 provisional): Rick's profile eye
    # sits ~0.36 HW from the head centre (ours was 0.24) -> +0.12 HW; mouth +0.08 HW (HW = head width 804 px)
    xs_up = (np.arange(card.shape[1]) - PROFILE_EYE_X) / 0.78 + 625
    lay, lm = remap_x(card, up, xs_up)
    lm &= inner
    for m, st, cen in comps(lm):
        if st[cv2.CC_STAT_AREA] < 160: lm &= ~m
    over(out, lay, lm)
    glasses = False
    for m, st, cen in comps(fm & (Y < ylim)):
        if st[cv2.CC_STAT_WIDTH] > 0.42 * 2 * RX_IN: glasses = True
    if lo.any():
        xs_ = np.nonzero(lo.any(0))[0]
        mx = (xs_.min() + xs_.max()) / 2
        tx = PROFILE_MOUTH_X
        # a low mouth (kidS, boyL, singerM) fell outside the round face and vanished: keep its centre on the skin
        my = float(np.median(np.nonzero(lo.any(1))[0]))
        tx = min(tx, CX + RX_IN * float(np.sqrt(max(0.0, 1 - ((my - cy) / RY_IN) ** 2))) - 34)
        xs_lo = (np.arange(card.shape[1]) - tx) / 0.55 + mx
        lay, lm = remap_x(card, lo, xs_lo)
        over(out, lay, lm & inner)
    ex, ey = CX - 0.22 * RX_IN, cy + 0.10 * RY_IN
    if hair_style != 'long' and EARS:
        e = ear(card.shape, ex, ey, 30, 46)
        m = (e[..., 3] > 0) & inner
        over(out, e, m)
    if KIND_GLASSES is not None: glasses = KIND_GLASSES     # Dec 21: glasses are a property of the character (neutral card)
    if glasses:
        ly = int(cy + 0.0 * RY_IN)
        cv2.line(out, (int(CX + 0.30 * RX_IN), ly - 20), (int(ex + 34), int(ey - 34)), (*INK, 255), 9, cv2.LINE_AA)
    return out


def kind_keys(src, kind):
    fs = sorted(glob.glob(os.path.join(src, f'{kind}_h_*@F.png')))
    return [os.path.basename(f)[len(kind) + 3:-6] for f in fs]


KIND_GLASSES = None
KIND_SPLIT = 0.30            # eye/mouth split, in RY_IN below the disc centre; run() sets it from the neutral card


def split_flush(card, cy, back=None, hair0=None, neutral=None):
    """Dec 21 (browhair check found it): a face-wide colour flush (rage, rage_red) is a TINT, not a feature. Remapping it
    with the eyes cut it into a box and its width fired the glasses test (a stray temple line through the head). Take it
    off the card, turn the clean face, then lay the flush field (ink inpainted out) back on the turned head's skin."""
    inner = ell_mask(card.shape, CX, cy, RX_IN - 4, RY_IN - 4)
    rgb = card[..., :3].astype(int)
    lum = rgb.mean(2)
    # this character's own skin (from the featureless card), not the default SKIN constant
    ref = neutral if neutral is not None else (back if back is not None else card)
    rr = ref[..., :3].astype(int)
    sm = inner & (ref[..., 3] > 200) & (rr.min(2) > 170)
    SK = np.median(rr[sm], 0).astype(int) if sm.sum() > 1000 else np.array(SKIN)
    hair = hair0 if hair0 is not None else np.zeros(card.shape[:2], bool)   # the neutral card's hair is never a flush
    HC = np.median(ref[..., :3][hair].astype(int), 0) if hair.sum() > 500 else np.array([0, 0, 0])
    # hair_info also lumps faint cheek shading lines into 'hair'; only hair-coloured pixels are hair here, else a
    # flush along such a line is never lifted and the turn drags it across the 3/4 face (boyL rage)
    if hair.sum() > 500: hair = hair & (np.abs(ref[..., :3].astype(int) - HC).sum(2) < 150)
    hair = cv2.dilate(hair.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
    sat = cv2.cvtColor(np.ascontiguousarray(card[..., :3]), cv2.COLOR_RGB2HSV)[..., 1]
    col = inner & ~hair & (card[..., 3] > 200) & (lum >= 110) & (np.abs(rgb - SK).sum(2) > 25) & \
          (rgb.min(2) < 236) & (sat > 40)                      # a coloured tint, not the skin's own shading
    if col.sum() < 0.12 * inner.sum(): return card, (lambda im: im)
    # the flush's soft fade edge and its rim next to the head outline go too (left behind they read as features)
    near = cv2.dilate(col.astype(np.uint8), np.ones((41, 41), np.uint8)) > 0
    col |= ell_mask(card.shape, CX, cy, RX_IN + 6, RY_IN + 6) & ~hair & near & (card[..., 3] > 200) & (lum >= 110) & \
           (np.abs(rgb - SK).sum(2) > 10) & (rgb.min(2) < 240)   # not the teeth whites
    inner = ell_mask(card.shape, CX, cy, RX_IN + 6, RY_IN + 6)
    inkish = cv2.dilate((lum < 110).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
    col_field = col & ~inkish                            # flush samples away from ink edges (no brown/ink bleed)
    clean = card.copy(); clean[col, :3] = back[col, :3] if back is not None else SK   # back = featureless shaded disc
    # what is left of the tint (its pale fade under a hat brim, the antialiased rim next to the outline) is shifted
    # back to skin by its own tint strength, else it turns into stray light lines on 3/4 and profile (boyL rage)
    hsv = cv2.cvtColor(np.ascontiguousarray(card[..., :3]), cv2.COLOR_RGB2HSV).astype(int)
    F = np.median(rgb[col], 0).astype(int)
    fh, fs = int(np.median(hsv[..., 0][col])), max(1, int(np.median(hsv[..., 1][col])))
    dh = np.abs(hsv[..., 0] - fh); dh = np.minimum(dh, 180 - dh)
    rest = ell_mask(card.shape, CX, cy, RX_IN + 16, RY_IN + 16) & ~hair & ~col & near & (card[..., 3] > 0) & \
           (dh < 14) & (hsv[..., 1] > 12)
    w = np.clip(hsv[..., 1] / fs, 0, 1)[rest][:, None]
    sh = (SK - F)[None, :] * w * (rgb[rest].mean(1, keepdims=True) / max(1, F.mean()))
    clean[rest, :3] = np.clip(rgb[rest] + sh, 0, 255).astype(np.uint8)
    # the open, unflushed skin (largest skin area) stays skin; features inside the flush (eyes, mouth) are inpainted
    skin = inner & ~col & (np.abs(rgb - SK).sum(2) < 30)
    n, lab, st, _ = cv2.connectedComponentsWithStats(skin.astype(np.uint8), 4)
    open_skin = (lab == 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))) if n > 1 else skin
    # a face-wide flush (boyL rage: the whole face) is tinted everywhere: the field is laid in FRONT coordinates on a
    # turned face, so any skin gap in it (the thin rim, the fade under a brim) showed up as light streaks on 3/4/profile
    full = col.sum() > 0.5 * (inner & ~hair).sum() and float(rgb[col].std(0).mean()) < 18   # one even wash (boyL rage)
    if full:
        # the turn treats anything that differs from the back disc as a feature; a lavender rim sliver left in the
        # clean card was dragged across the 3/4 face as a line. Keep only the inked features (with the whites they
        # enclose: teeth, eye shines); every other face pixel is the back disc.
        dark = (lum < 110) & ell_mask(card.shape, CX, cy, RX_IN - 24, RY_IN - 24) & ~hair
        dark = cv2.dilate(dark.astype(np.uint8), np.ones((5, 5), np.uint8))
        cs, _ = cv2.findContours(dark, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        feat = np.zeros_like(dark); cv2.drawContours(feat, cs, -1, 1, -1)
        face = inner & ~hair & ~(feat > 0) & (card[..., 3] > 200)
        if back is not None: clean[face, :3] = back[face, :3]
    if full: open_skin = np.zeros_like(open_skin)
    holes = (inner & ~col_field & ~open_skin).astype(np.uint8) * 255
    field = cv2.inpaint(np.ascontiguousarray(card[..., :3]), holes, 9, cv2.INPAINT_TELEA)
    field = cv2.medianBlur(field, 31)                    # a tint field has no small structure (no moustache/brow ghosts)
    field[open_skin] = SK
    field[~inner] = SK
    def tint(im):
        im = im.copy()
        d = np.abs(im[..., :3].astype(int) - SK).sum(2)
        # hair = the turned hair mass in the character's own hair colour (light construction streaks the k-means
        # lumps into 'hair' on a tinted turn must still take the tint - boyL rage)
        hm = hair_info(im, cy)[0] & (np.abs(im[..., :3].astype(int) - HC).sum(2) < 120)
        hair_t = cv2.dilate(hm.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
        # everything light on the face takes the tint (skin and the faint halo a moved moustache leaves), not hair/ink
        sk = inner & ~hair_t & (im[..., :3].astype(int).mean(2) >= 110) & (im[..., 3] > 200)
        # whites enclosed by ink (teeth cells, eye whites) keep their white; open skin (incl. a stray white left where
        # the front mouth was) takes the flush
        n, lab, st, _ = cv2.connectedComponentsWithStats(sk.astype(np.uint8), 4)
        if n > 1:
            big = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
            ink = cv2.dilate((im[..., :3].astype(int).mean(2) < 110).astype(np.uint8), np.ones((15, 15), np.uint8)) > 0
            white = (im[..., :3].min(2) >= 247) & (d > 12) & ink        # teeth cells / eye shines sit next to ink
            # ... and are ENCLOSED by ink; a white sliver between an outline and the skin is a turn streak, not teeth
            dk = im[..., :3].astype(int).mean(2) < 110
            nw, lw, sw, _ = cv2.connectedComponentsWithStats(white.astype(np.uint8), 8)
            for i in range(1, nw):
                x0, y0, ww, hh = sw[i, :4]
                cm = lw[max(0, y0 - 3):y0 + hh + 3, max(0, x0 - 3):x0 + ww + 3] == i
                ring = (cv2.dilate(cm.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0) & ~cm
                if dk[max(0, y0 - 3):y0 + hh + 3, max(0, x0 - 3):x0 + ww + 3][ring].mean() < 0.6:
                    white[lw == i] = False
            sk = ((lab == big) | sk) & ~white
        if full:   # an even wash: every light non-hair pixel takes the wash, shaded by its own lightness
            g = im[..., :3].astype(int).mean(2)
            sk = sk | (inner & ~hair_t & (im[..., 3] > 200) & (g >= 110) & (im[..., :3].max(2) - im[..., :3].min(2) < 40))
            if n > 1: sk &= ~white
            # flat wash (Rick faces are flat); only real shading near the outline (darker than 190) stays darker,
            # so faint light construction streaks of the turn vanish instead of showing as lines
            sc = np.clip(g[sk] / 190.0, 0, 1)[:, None]
            im[sk, :3] = np.clip(F[None, :] * sc, 0, 255).astype(np.uint8)
            return im
        im[sk, :3] = field[sk]
        return im
    return clean, tint


def drop_slivers(fm, base):
    """thin scratches beside the hair or a braid are not face marks: they come from the hair drawing sitting 1-3 px differently on the
    expression card than on the featureless head, and the turn carried them onto the cheek (Dec 21, boyL and kidS)"""
    rgb = base[..., :3].astype(int); skin = (rgb.min(2) > 185) & (rgb.max(2) - rgb.min(2) < 40)
    near = cv2.dilate((~skin).astype(np.uint8), np.ones((23, 23), np.uint8)) > 0
    out = fm.copy()
    for m, st, cen in comps(fm):
        x, y, w, h, n = st[:5]
        sub = np.pad(m[y:y + h, x:x + w], 1)
        thick = cv2.distanceTransform(sub.astype(np.uint8), cv2.DIST_L2, 5).max()
        if thick < 5.5 and near[m].mean() > 0.6: out &= ~m
    return out


VIEWS = 'QP'                 # set to 'Q' or 'P' to redo one view only


def run(src, out, kinds, keys):
    os.makedirs(out, exist_ok=True)
    log = {}
    for kind in kinds:
        back = load(os.path.join(src, f'{kind}_h_back.png'))
        cy = disc_cy(back)
        neutral = load(os.path.join(src, f'{kind}_h_neutral@F.png'))
        fm0, base0 = features(neutral, back, cy)
        hair, hcol, style = hair_info(base0, cy)
        global KIND_GLASSES, KIND_SPLIT
        # kidS/singerM faces sit low (eyes at +0.32 RY, others 0..+0.12): the split follows the character's own eyes
        ey = [(c[1] - cy) / RY_IN for m, st, c in comps(fm0) if st[4] > 400 and st[2] < 0.30 * 2 * RX_IN and -0.1 < (c[1] - cy) / RY_IN < 0.36]
        KIND_SPLIT = max(0.30, max(ey, default=0) + 0.14)
        Yn = np.arange(neutral.shape[0])[:, None]
        KIND_GLASSES = any(st[cv2.CC_STAT_WIDTH] > 0.42 * 2 * RX_IN for m, st, cen in comps(fm0 & (Yn < cy + 0.25 * RY_IN)))
        style = STYLE_OVERRIDE.get(kind, style)
        b, _ = view_back(back, base0, cy, BACK_STYLE.get(kind, style))
        save(b, os.path.join(out, f'{kind}_h_back@B.png'))
        ks = kind_keys(src, kind) if keys == ['all'] else keys
        n = 0
        for key in ks:
            if key == 'back': continue
            p = os.path.join(src, f'{kind}_h_{key}@F.png')
            if not os.path.exists(p): continue
            card = load(p)
            card, tint = split_flush(card, cy, back, hair, neutral)
            fm, base = features(card, back, cy); fm = drop_slivers(fm, base)
            for v, fn in (('Q', view_q), ('P', view_p)):
                if v not in VIEWS: continue
                im = tint(fn(card, back, base, fm, cy, style, hcol))
                save(im, os.path.join(out, f'{kind}_h_{key}@{v}R.png'))
                save(im[:, ::-1].copy(), os.path.join(out, f'{kind}_h_{key}@{v}L.png'))
            n += 1
        log[kind] = dict(cy=cy, hair_style=style, hair_rgb=hcol, keys=n)
        print(kind, log[kind], flush=True)
    with open(os.path.join(out, 'turncards_log.json'), 'w') as f:
        json.dump(log, f, indent=1)
    return log


if __name__ == '__main__':
    src, out = sys.argv[1], sys.argv[2]
    kinds = sys.argv[3].split(',') if len(sys.argv) > 3 and sys.argv[3] != 'all' else \
        sorted({os.path.basename(p).split('_h_')[0] for p in glob.glob(os.path.join(src, '*_h_back.png'))})
    keys = sys.argv[4].split(',') if len(sys.argv) > 4 else ['all']
    run(src, out, kinds, keys)
