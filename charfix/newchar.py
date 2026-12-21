"""newchar.py (track C, fix 14): NEW CHARACTERS for the Lisbon mock run, built from traced Rick parts.

Rick-style rules kept: one flat bean torso card (bean16 silhouette of an existing approved kind), flat garment colours with a soft
cylinder gradient (depth16 look, no gloss), near-black ink outline at the card's own width, noodle arms/legs and mittens reused from the
base kind, face2 heads (traced Rick eyes/brows/mouths) from the base kind + new hair/head pieces drawn as flat shapes.

  monk     : head = choirman face2 cards (bald disc, standard face2 parts) + TONSURE ring of brown hair (bald crown above);
             torso = brown hooded robe: cowl/hood collar round the neck, rope belt with knot and hanging cords, centre fold line;
             back = plain robe with the hood hanging down the back.
  shopman  : head = guestM face2 cards (traced Rick moustache, side tufts); torso = white shirt, dark green waistcoat, cream apron
             tied at the waist; back = waistcoat back + apron bow.
Writes face cards (<kind>_h_<key>@F/@L1..@R3 + h_back) into FACEOUT and body cards (<kind>_btop/_btopback/_body + copies of the
base kind's arm/leg/hand cards) into BODYOUT, then turncards.py / bodyturn.py / facevariants.py make the turn views and micro-variants.
Usage: python3 newchar.py FACESRC BODYSRC FACEOUT BODYOUT [monk,shopman]
"""
import os, sys, glob, shutil
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import turncards as T

INK = T.INK
SPECS = {
    'monk': dict(head='choirman', body='girl', hair=(92, 60, 36), robe=(112, 74, 44), robe_dark=(84, 54, 32), rope=(201, 168, 112)),
    'shopman': dict(head='guestM', body='girl', shirt=(244, 240, 232), vest=(47, 74, 58), apron=(236, 228, 210)),
    # soldier: head = postman face2 cards (Rick police #13 build); 3D hat = hats_caps.kepi (Rick #15 53.8 s, navy) added by
    # hat3d_rick at build time like every other hat. Torso INFERRED 1830s line infantry: Rick police navy tunic, red collar,
    # white cross-belts, brass buttons, white waist belt.
    'soldier': dict(head='postman', body='postman', coat=(24, 44, 112), facing=(176, 38, 40), belt=(240, 236, 226),
                    brass=(214, 170, 60), hat='kepi'),
    # boyL: head = kidS face2 cards with the pink knit cap re-dyed to a brown flat-cap tone; torso INFERRED period street boy:
    # cream shirt, brown braces, grey-brown short trousers as the bottom band of the torso card (legs stay Rick stick legs).
    'boyL': dict(head='kidS', body='kidS', cap=(112, 88, 64), shirt=(240, 232, 214), shorts=(92, 80, 66), braces=(120, 70, 40)),
    # bakers (draft Dec 21, INFERRED from Rick's tradesman builds): white double-breasted baker's jacket, two button
    # columns, red neckerchief, cream apron from the waist; heads = library aliases; 3D toque optional at build
    'baker1': dict(head='organbuilder', body='girl', fn='baker', jacket=(246, 244, 238), apron=(232, 222, 200), scarf=(196, 52, 48)),
    'baker2': dict(head='singerM', body='girl', fn='baker', jacket=(246, 244, 238), apron=(232, 222, 200), scarf=(196, 52, 48)),
    'baker3': dict(head='archivist', body='girl', fn='baker', jacket=(246, 244, 238), apron=(232, 222, 200), scarf=(196, 52, 48)),
}


def load(p): return np.array(Image.open(p).convert('RGBA'))


def save(a, p): Image.fromarray(a.astype(np.uint8), 'RGBA').save(p, compress_level=6)


# ---------------------------------------------------------------- heads

def tonsure_region(shape, cy, back=False):
    """v2 (owner Dec 21 03:33Z: the thin high band read as a headband). Classic friar tonsure: a THICK ring of hair sitting
    low, its bangs cut straight just above the brows, the sides dropping to the cheeks along the head outline, a bald dome
    above. back=True: seen from behind the ring joins the hair that runs down to the nape (bald crown on top)."""
    H, W = shape[:2]
    X = np.arange(W)[None, :].astype(float); Y = np.arange(H)[:, None].astype(float)
    u = np.clip((X - T.CX) / T.RX_IN, -1, 1)
    R = T.RY_IN
    top = cy - 0.75 * R + 0.30 * R * u ** 2                       # dome edge: bald crown clearly visible above the ring
    inner = T.ell_mask(shape, T.CX, cy, T.RX_IN, T.RY_IN)
    if back:
        bot = cy + 0.50 * R - 0.25 * R * u ** 2                   # nape (stops above the collar)
        return inner & (Y >= top) & (Y <= bot)
    side = np.clip((np.abs(u) - 0.70) / 0.20, 0, 1); side = side * side * (3 - 2 * side)   # smoothstep 0.70-0.90
    scallop = 7 * np.sin(X / 19.0) ** 2                           # cut-hair edge (small rounded bumps)
    bot = cy - 0.58 * R + 0.04 * R * u ** 2 + side * 0.66 * R + scallop
    return inner & (Y >= top) & (Y <= bot)


def tonsure_profile_region(shape, cy):
    """profile view (face to the RIGHT, @PR): the ring runs straight across the side of the head at bang height, and the back
    half of the head carries the fringe down toward the nape (bald crown above, like the back view)."""
    H, W = shape[:2]
    X = np.arange(W)[None, :].astype(float); Y = np.arange(H)[:, None].astype(float)
    u = np.clip((X - T.CX) / T.RX_IN, -1, 1)
    R = T.RY_IN
    top = cy - 0.75 * R + 0.10 * R * (u + 1) ** 2 / 4 * 0 + 0.06 * R * (1 - u)        # crown edge, a touch lower at the back
    back = np.clip((-u + 0.10) / 0.80, 0, 1); back = back * back * (3 - 2 * back)      # 0 near the middle -> 1 at the back
    scallop = 7 * np.sin(X / 19.0) ** 2
    bot = cy - 0.58 * R + scallop * (1 - back) + back * 0.85 * R                        # bangs at the front, nape at the back
    inner = T.ell_mask(shape, T.CX, cy, T.RX_IN, T.RY_IN)
    return inner & (Y >= top) & (Y <= bot) & (u < 0.88)


def paint_ring(img, region, col, cy):
    T.paint_hair(img, region, col, cy, strands=False)
    # short strand ticks along the band (hair texture), ink edges
    H, W = region.shape
    m = np.zeros((H, W), np.uint8)
    dark = tuple(int(c * 0.72) for c in col)
    ys, xs = np.nonzero(region)
    for x in range(int(T.CX - T.RX_IN), int(T.CX + T.RX_IN), 46):
        col_y = ys[xs == x]
        if len(col_y) < 12: continue
        y0, y1 = col_y.min() + 6, col_y.max() - 6
        cv2.line(m, (x, int(y0)), (x + 10, int(y1)), 255, 5, cv2.LINE_AA)
    img[(m > 127) & region, :3] = dark
    T.ink_edge(img, region, T.ell_mask(img.shape, T.CX, cy, T.RX_IN, T.RY_IN), w=9)


def monk_heads(src, out, spec):
    base = spec['head']
    back = load(os.path.join(src, f'{base}_h_back.png')); cy = T.disc_cy(back)
    reg = tonsure_region(back.shape, cy)
    n = 0
    for p in sorted(glob.glob(os.path.join(src, f'{base}_h_*.png'))):
        fn = os.path.basename(p).replace(base + '_h_', 'monk_h_', 1)
        a = load(p)
        if a.shape != back.shape: continue
        r = reg.copy()
        # never paint over features: features sit below the band (eyes at cy-ish), brows at cy-0.28R; keep band above brows
        paint_ring(a, r, spec['hair'], cy)
        save(a, os.path.join(out, fn)); n += 1
    return n


def dye_heads(src, out, base, kind, col):
    """copy base heads, re-dyeing saturated magenta/pink pixels (the kidS knit cap) to col, keeping their shading."""
    n = 0
    for p in sorted(glob.glob(os.path.join(src, f'{base}_h_*.png'))):
        a = load(p); rgb = a[..., :3].astype(float)
        hsv = cv2.cvtColor(a[..., :3].astype(np.uint8), cv2.COLOR_RGB2HSV).astype(float)
        m = (a[..., 3] > 0) & (hsv[..., 1] > 90) & ((hsv[..., 0] > 150) | (hsv[..., 0] < 4)) & (hsv[..., 2] > 70)
        lum = hsv[..., 2] / 200.0
        new = np.clip(np.array(col, float)[None, None, :] * np.clip(lum, 0.5, 1.3)[..., None], 0, 255)
        rgb[m] = new[m]; a[..., :3] = rgb.astype(np.uint8)
        save(a, os.path.join(out, os.path.basename(p).replace(base + '_h_', kind + '_h_', 1))); n += 1
    return n


def alias_heads(src, out, base, kind):
    n = 0
    for p in sorted(glob.glob(os.path.join(src, f'{base}_h_*.png'))):
        shutil.copyfile(p, os.path.join(out, os.path.basename(p).replace(base + '_h_', kind + '_h_', 1))); n += 1
    return n


# ---------------------------------------------------------------- bodies

def silhouette(card):
    return card[..., 3] > 128


def flat_fill(sil, col, w_ink=15, grad=0.14):
    """flat garment fill with a soft horizontal cylinder gradient and an ink outline at w_ink."""
    H, W = sil.shape
    out = np.zeros((H, W, 4), np.uint8)
    xs = np.nonzero(sil.any(0))[0]; cx = (xs.min() + xs.max()) / 2; hw = (xs.max() - xs.min()) / 2
    u = np.clip((np.arange(W) - cx) / hw, -1, 1)
    shade = 1 - grad * (np.abs(u) ** 2.2)[None, :]
    rgb = np.array(col, float)[None, None, :] * shade[..., None]
    out[..., :3] = np.clip(np.broadcast_to(rgb, (H, W, 3)), 0, 255)
    out[..., 3] = np.where(sil, 255, 0)
    ink_ring(out, sil, w_ink)
    return out, cx, hw


def ink_ring(out, sil, w):
    er = cv2.erode(sil.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * w + 1, 2 * w + 1)))
    ring = sil & (er == 0)
    out[ring, :3] = INK


def shape_mask(H, W, draw):
    m = np.zeros((H, W), np.uint8); draw(m); return m > 0


def paint(out, mask, col, sil, ink=8):
    mask = mask & sil
    out[mask, :3] = col
    e = cv2.erode(mask.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * ink + 1, 2 * ink + 1)))
    edge = mask & (e == 0)
    out[edge, :3] = INK


def monk_body(bsrc, spec, back=False):
    base = load(os.path.join(bsrc, f"{spec['body']}_btop.png"))
    sil = silhouette(base); H, W = sil.shape
    out, cx, hw = flat_fill(sil, spec['robe'])
    ys = np.nonzero(sil.any(1))[0]; y0, y1 = ys.min(), ys.max(); hh = y1 - y0
    if not back:
        # hood / cowl collar: a darker crescent round the neck opening
        cowl = shape_mask(H, W, lambda m: cv2.ellipse(m, (int(cx), int(y0 + 0.02 * hh)), (int(hw * 0.92), int(hh * 0.20)), 0, 0, 180, 255, -1))
        neck = shape_mask(H, W, lambda m: cv2.ellipse(m, (int(cx), int(y0 - 0.02 * hh)), (int(hw * 0.48), int(hh * 0.11)), 0, 0, 180, 255, -1))
        paint(out, cowl, spec['robe_dark'], sil)
        paint(out, neck & sil, tuple(int(c * 0.55) for c in spec['robe']), sil, ink=6)
        # centre fold line under the cowl
        cv2.line(out, (int(cx + 6), int(y0 + 0.24 * hh)), (int(cx + 2), int(y1 - 0.06 * hh)), (*INK, 255), 5, cv2.LINE_AA)
    else:
        # hood hanging down the back: pointed sack shape
        hood = shape_mask(H, W, lambda m: cv2.fillPoly(m, [np.array([[cx - hw * 0.78, y0 + 0.02 * hh], [cx + hw * 0.78, y0 + 0.02 * hh],
                                                                      [cx + hw * 0.55, y0 + 0.28 * hh], [cx, y0 + 0.46 * hh],
                                                                      [cx - hw * 0.55, y0 + 0.28 * hh]], np.int32)], 255))
        paint(out, hood, spec['robe_dark'], sil)
    # rope belt with knot and two hanging cords
    by = int(y0 + 0.60 * hh)
    belt = shape_mask(H, W, lambda m: cv2.line(m, (int(cx - hw * 1.2), by), (int(cx + hw * 1.2), by + 6), 255, 22))
    paint(out, belt, spec['rope'], sil, ink=5)
    kx = int(cx - hw * 0.30) if not back else int(cx + hw * 0.30)
    knot = shape_mask(H, W, lambda m: cv2.circle(m, (kx, by + 3), 19, 255, -1))
    paint(out, knot, spec['rope'], sil, ink=5)
    if not back:
        for dx, ln in ((-8, 0.24), (10, 0.18)):
            cord = shape_mask(H, W, lambda m, dx=dx, ln=ln: cv2.line(m, (kx + dx, by + 14), (kx + dx + 4, int(by + ln * hh)), 255, 14))
            paint(out, cord, spec['rope'], sil, ink=4)
    ink_ring(out, sil, 15)
    return out


def shopman_body(bsrc, spec, back=False):
    base = load(os.path.join(bsrc, f"{spec['body']}_btop.png"))
    sil = silhouette(base); H, W = sil.shape
    out, cx, hw = flat_fill(sil, spec['shirt'], grad=0.10)
    ys = np.nonzero(sil.any(1))[0]; y0, y1 = ys.min(), ys.max(); hh = y1 - y0
    X = np.arange(W)[None, :]; Y = np.arange(H)[:, None]
    if not back:
        # waistcoat: two side panels meeting in a V below the collar, down to the waist
        v_top, v_bot = y0 + 0.10 * hh, y0 + 0.60 * hh
        half = np.clip((Y - v_top) / (v_bot - v_top), 0, 1) * hw * 0.10 + hw * 0.16
        vest = (np.abs(X - cx) > half) & (Y < y0 + 0.66 * hh) & (Y > y0)
        paint(out, vest, spec['vest'], sil)
        for k in range(3):
            yb = int(y0 + (0.30 + 0.11 * k) * hh)
            cv2.circle(out, (int(cx + hw * 0.24), yb), 9, (*INK, 255), -1, cv2.LINE_AA)
        # collar points
        for s in (-1, 1):
            pts = np.array([[cx + s * 6, y0 + 0.03 * hh], [cx + s * hw * 0.34, y0 + 0.03 * hh], [cx + s * hw * 0.12, y0 + 0.16 * hh]], np.int32)
            m = shape_mask(H, W, lambda m, pts=pts: cv2.fillPoly(m, [pts], 255))
            paint(out, m, spec['shirt'], sil, ink=5)
        # apron: from chest to the hem, narrower than the body, with a neck strap and waist ties
        apron = (np.abs(X - cx) < hw * 0.62) & (Y > y0 + 0.40 * hh)
        paint(out, apron, spec['apron'], sil)
        tie = shape_mask(H, W, lambda m: cv2.line(m, (int(cx - hw * 1.2), int(y0 + 0.47 * hh)), (int(cx + hw * 1.2), int(y0 + 0.47 * hh)), 255, 14))
        paint(out, tie, spec['apron'], sil, ink=4)
        pocket = shape_mask(H, W, lambda m: cv2.rectangle(m, (int(cx - hw * 0.30), int(y0 + 0.66 * hh)), (int(cx + hw * 0.30), int(y0 + 0.80 * hh)), 255, -1))
        paint(out, pocket, tuple(int(c * 0.93) for c in spec['apron']), sil, ink=5)
    else:
        vest = Y < y0 + 0.66 * hh
        paint(out, vest, spec['vest'], sil)
        tie = shape_mask(H, W, lambda m: cv2.line(m, (int(cx - hw * 1.2), int(y0 + 0.50 * hh)), (int(cx + hw * 1.2), int(y0 + 0.50 * hh)), 255, 14))
        paint(out, tie, spec['apron'], sil, ink=4)
        bow = shape_mask(H, W, lambda m: [cv2.ellipse(m, (int(cx + s * 26), int(y0 + 0.50 * hh)), (26, 16), 0, 0, 360, 255, -1) for s in (-1, 1)])
        paint(out, bow, spec['apron'], sil, ink=5)
        for s in (-1, 1):
            tail = shape_mask(H, W, lambda m, s=s: cv2.line(m, (int(cx), int(y0 + 0.52 * hh)), (int(cx + s * 30), int(y0 + 0.70 * hh)), 255, 12))
            paint(out, tail, spec['apron'], sil, ink=4)
        cv2.line(out, (int(cx), int(y0 + 0.66 * hh)), (int(cx), int(y1 - 0.04 * hh)), (*INK, 255), 4, cv2.LINE_AA)
    ink_ring(out, sil, 15)
    return out


def soldier_body(bsrc, spec, back=False):
    base = load(os.path.join(bsrc, f"{spec['body']}_btop.png"))
    sil = silhouette(base); H, W = sil.shape
    out, cx, hw = flat_fill(sil, spec['coat'], grad=0.16)
    ys = np.nonzero(sil.any(1))[0]; y0, y1 = ys.min(), ys.max(); hh = y1 - y0
    X = np.arange(W)[None, :]; Y = np.arange(H)[:, None]
    # red collar band
    paint(out, Y < y0 + 0.09 * hh, spec['facing'], sil, ink=6)
    # white cross-belts (X) shoulder to opposite hip, front and back alike
    for s in (-1, 1):
        b = shape_mask(H, W, lambda m, s=s: cv2.line(m, (int(cx + s * hw * 0.70), int(y0 + 0.08 * hh)), (int(cx - s * hw * 0.80), int(y0 + 0.74 * hh)), 255, 30))
        paint(out, b, spec['belt'], sil, ink=5)
    if not back:
        plate = shape_mask(H, W, lambda m: cv2.circle(m, (int(cx), int(y0 + 0.41 * hh)), 20, 255, -1))
        paint(out, plate, spec['brass'], sil, ink=5)
        for k in range(4):
            yb = int(y0 + (0.16 + 0.15 * k) * hh)
            if abs(yb - (y0 + 0.41 * hh)) < 30: continue
            cv2.circle(out, (int(cx), yb), 10, (*spec['brass'], 255), -1, cv2.LINE_AA)
            cv2.circle(out, (int(cx), yb), 10, (*INK, 255), 3, cv2.LINE_AA)
    else:
        cv2.line(out, (int(cx), int(y0 + 0.80 * hh)), (int(cx), int(y1 - 0.02 * hh)), (*INK, 255), 5, cv2.LINE_AA)
    wb = (Y > y0 + 0.74 * hh) & (Y < y0 + 0.82 * hh)
    paint(out, wb, spec['belt'], sil, ink=5)
    if not back:
        buck = shape_mask(H, W, lambda m: cv2.rectangle(m, (int(cx - 22), int(y0 + 0.735 * hh)), (int(cx + 22), int(y0 + 0.825 * hh)), 255, -1))
        paint(out, buck, spec['brass'], sil, ink=5)
    ink_ring(out, sil, 15)
    return out


def boy_body(bsrc, spec, back=False):
    base = load(os.path.join(bsrc, f"{spec['body']}_btop.png"))
    sil = silhouette(base); H, W = sil.shape
    out, cx, hw = flat_fill(sil, spec['shirt'], grad=0.10)
    ys = np.nonzero(sil.any(1))[0]; y0, y1 = ys.min(), ys.max(); hh = y1 - y0
    X = np.arange(W)[None, :]; Y = np.arange(H)[:, None]
    ytop_sh = y0 + 0.74 * hh
    paint(out, Y > ytop_sh, spec['shorts'], sil, ink=6)
    if not back:
        for s in (-1, 1):
            br = shape_mask(H, W, lambda m, s=s: cv2.line(m, (int(cx + s * hw * 0.42), int(y0)), (int(cx + s * hw * 0.36), int(ytop_sh + 8)), 255, 22))
            paint(out, br, spec['braces'], sil, ink=4)
            cv2.circle(out, (int(cx + s * hw * 0.36), int(ytop_sh + 18)), 8, (*INK, 255), -1, cv2.LINE_AA)
            pts = np.array([[cx + s * 5, y0 + 0.02 * hh], [cx + s * hw * 0.30, y0 + 0.02 * hh], [cx + s * hw * 0.10, y0 + 0.13 * hh]], np.int32)
            paint(out, shape_mask(H, W, lambda m, pts=pts: cv2.fillPoly(m, [pts], 255)), spec['shirt'], sil, ink=5)
        cv2.line(out, (int(cx), int(ytop_sh + 0.08 * hh)), (int(cx), int(y1 - 0.02 * hh)), (*INK, 255), 4, cv2.LINE_AA)
    else:
        for s in (-1, 1):
            br = shape_mask(H, W, lambda m, s=s: cv2.line(m, (int(cx + s * hw * 0.50), int(y0)), (int(cx - s * hw * 0.30), int(ytop_sh + 8)), 255, 22))
            paint(out, br, spec['braces'], sil, ink=4)
        cv2.line(out, (int(cx), int(ytop_sh + 0.08 * hh)), (int(cx), int(y1 - 0.02 * hh)), (*INK, 255), 4, cv2.LINE_AA)
    ink_ring(out, sil, 15)
    return out


def baker_body(bsrc, spec, back=False):
    base = load(os.path.join(bsrc, f"{spec['body']}_btop.png"))
    sil = silhouette(base); H, W = sil.shape
    out, cx, hw = flat_fill(sil, spec['jacket'], grad=0.10)
    ys = np.nonzero(sil.any(1))[0]; y0, y1 = ys.min(), ys.max(); hh = y1 - y0
    X = np.arange(W)[None, :]; Y = np.arange(H)[:, None]
    apron = (Y > y0 + 0.58 * hh) if back else ((np.abs(X - cx) < hw * 0.70) & (Y > y0 + 0.56 * hh))
    if not back:
        # double-breasted front: overlap line off-centre and two button columns
        cv2.line(out, (int(cx + hw * 0.18), int(y0 + 0.12 * hh)), (int(cx + hw * 0.18), int(y0 + 0.56 * hh)), (*INK, 255), 5, cv2.LINE_AA)
        for k in range(3):
            yb = int(y0 + (0.22 + 0.11 * k) * hh)
            for s_ in (-0.12, 0.42):
                cv2.circle(out, (int(cx + hw * s_), yb), 9, (*INK, 255), -1, cv2.LINE_AA)
        # red neckerchief knot at the collar
        pts = np.array([[cx - hw * 0.30, y0 + 0.02 * hh], [cx + hw * 0.30, y0 + 0.02 * hh], [cx, y0 + 0.16 * hh]], np.int32)
        paint(out, shape_mask(H, W, lambda m: cv2.fillPoly(m, [pts], 255)), spec['scarf'], sil, ink=5)
        paint(out, apron, spec['apron'], sil)
    else:
        paint(out, (Y < y0 + 0.07 * hh) & (np.abs(X - cx) < hw * 0.5), spec['scarf'], sil, ink=5)
        paint(out, apron, spec['apron'], sil)
        bow = shape_mask(H, W, lambda m: [cv2.ellipse(m, (int(cx + s * 26), int(y0 + 0.58 * hh)), (26, 16), 0, 0, 360, 255, -1) for s in (-1, 1)])
        paint(out, bow, spec['apron'], sil, ink=5)
    ink_ring(out, sil, 15)
    return out


BODYFN = {'monk': monk_body, 'shopman': shopman_body, 'soldier': soldier_body, 'boyL': boy_body, 'baker': baker_body}


def bodies(bsrc, bout, kind, spec):
    fn = BODYFN[spec.get('fn', kind)]
    front, back = fn(bsrc, spec), fn(bsrc, spec, back=True)
    save(front, os.path.join(bout, f'{kind}_btop.png'))
    save(back, os.path.join(bout, f'{kind}_btopback.png'))
    # full body card = legs + torso (same frame), and every limb/hand/leg card of the base kind under the new name
    legs = load(os.path.join(bsrc, f"{spec['body']}_blegs.png"))
    a = front[..., 3:4].astype(float) / 255
    body = (front.astype(float) * a + legs.astype(float) * (1 - a)); body[..., 3] = np.maximum(front[..., 3], legs[..., 3])
    save(body, os.path.join(bout, f'{kind}_body.png'))
    n = 0
    for p in glob.glob(os.path.join(bsrc, f"{spec['body']}_*.png")):
        b = os.path.basename(p)[len(spec['body']) + 1:]
        if b.startswith(('btop', 'body')): continue
        shutil.copyfile(p, os.path.join(bout, f'{kind}_{b}')); n += 1
    return n


if __name__ == '__main__':
    fs, bs, fo, bo = sys.argv[1:5]
    kinds = sys.argv[5].split(',') if len(sys.argv) > 5 else list(SPECS)
    os.makedirs(fo, exist_ok=True); os.makedirs(bo, exist_ok=True)
    for k in kinds:
        sp = SPECS[k]
        if k == 'monk': nh = monk_heads(fs, fo, sp)
        elif 'cap' in sp: nh = dye_heads(fs, fo, sp['head'], k, sp['cap'])
        else: nh = alias_heads(fs, fo, sp['head'], k)
        nb = bodies(bs, bo, k, sp)
        print(k, 'head cards', nh, 'limb cards', nb, flush=True)
