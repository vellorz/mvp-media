"""browhair.py - brows never touch the hair (owner Dec 21 04:21Z, Rick check).

Rick: a solid, ink-edged hair or hat edge keeps a bare-skin gap above the highest brow (hand-measured 07B_07_40 bowler
brim: ~22 px on a ~330 px head = 0.067 HW). Fringes that reach the brow line come with NO brows (06A_06_3/41 bowl cut,
02E_02_52 curly, 01C_01_29 bangs). Brows may sit on a stubble tone only (02B_02_24 buzz cut, no ink edge).

For every head card with hair: brow ink = wide, flat dark components in the upper face; hair = saturated hair-coloured
fill (plus its 12 px ink edge). FAIL when the bare gap from any brow pixel to the hair zone is < MIN_HW head widths.
Cards with no brows or no hair pass trivially.

Usage: python3 checks/browhair.py FACEDIR [--kind monk] [--min 0.05]
"""
import os, sys, glob
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import turncards as T

HEADW = 804.0


def hair_mask(a, cy):
    """hair/hat = big non-skin masses inside the head disc (any colour, black hair too); features are small."""
    inner = T.ell_mask(a.shape, T.CX, cy, T.RX_IN - 14, T.RY_IN - 14)
    rgb = a[..., :3].astype(int)
    sk = rgb[inner & (a[..., 3] > 250) & (rgb.min(2) > 200)]
    skin = np.median(sk, 0) if len(sk) else np.array([248, 242, 240])
    non = inner & (a[..., 3] > 200) & (np.abs(rgb - skin).sum(2) > 90)
    # split the non-skin area by colour first (a rage flush can touch the hair), then keep the masses that reach the
    # head outline AND carry an inked edge (Rick hair/hats do; a colour flush does not)
    ys, xs = np.nonzero(non)
    keep = np.zeros(a.shape[:2], bool)
    if len(ys) == 0: return keep
    px = rgb[ys, xs].astype(np.float32)
    samp = px[np.random.default_rng(0).choice(len(px), min(len(px), 20000), replace=False)]
    _, lbl, cen = cv2.kmeans(samp, 4, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 20, 1.0), 2,
                             cv2.KMEANS_PP_CENTERS)
    lab_all = np.argmin(((px[:, None, :] - cen[None]) ** 2).sum(2), 1)
    rim = inner & ~T.ell_mask(a.shape, T.CX, cy, T.RX_IN - 40, T.RY_IN - 40)   # hair always reaches the head outline
    dark = rgb.mean(2) < 90
    ink_near = cv2.dilate(dark.astype(np.uint8), np.ones((15, 15), np.uint8)) > 0   # Rick hair has an ink edge
    bm = brow_mask(a, cy)
    bm_below = np.zeros_like(bm); bm_below[40:] = bm[:-40]           # skin 0.05 HW under the brows
    bm_below &= ~cv2.dilate((rgb.mean(2) < 110).astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool)
    for k in range(len(cen)):
        if cen[k].mean() < 90: continue                                     # ink itself is not hair fill
        seg = np.zeros(a.shape[:2], np.uint8); seg[ys[lab_all == k], xs[lab_all == k]] = 1
        seg = cv2.morphologyEx(seg, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
        n, lab, st, _ = cv2.connectedComponentsWithStats(seg, 8)
        for i in range(1, n):
            c = lab == i
            if not (st[i, 4] > 15000 and (rim & c).any()): continue         # not a brow, eye ring, glasses or mouth
            if st[i, 1] + st[i, 3] / 2 > cy - 0.15 * T.RY_IN and st[i, 1] > cy - 0.70 * T.RY_IN:
                continue                     # a lower-face colour flush (rage), not hair: hair starts at the crown
            if bm_below.sum() and (c & bm_below).sum() > 0.3 * bm_below.sum():
                continue                     # a face-wide wash (boyL rage_red): it fills the skin right under the brows
            cs, _ = cv2.findContours(c.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
            ol = np.zeros(c.shape, np.uint8); cv2.drawContours(ol, cs, -1, 1, 3)
            edge = (ol > 0) & ~rim
            if edge.sum() and ink_near[edge].mean() < 0.5: continue          # a colour flush: no inked edge
            keep |= c
    # dark hair (black, ink-coloured) masses
    n, lab, st, _ = cv2.connectedComponentsWithStats((dark & inner).astype(np.uint8), 8)
    for i in range(1, n):
        if st[i, 4] > 15000 and (rim & (lab == i)).any(): keep |= lab == i
    return keep & ~brow_mask(a, cy)


def brow_mask(a, cy):
    H, W = a.shape[:2]
    lum = a[..., :3].astype(int).mean(2); ink = (lum < 70) & (a[..., 3] > 200)
    Y, X = np.mgrid[:H, :W]
    inner = ((X - T.CX) / (T.RX_IN - 25)) ** 2 + ((Y - cy) / (T.RY_IN - 25)) ** 2 < 1
    m = (ink & inner & (Y > cy - 0.85 * T.RY_IN) & (Y < cy - 0.20 * T.RY_IN)).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    out = np.zeros((H, W), bool)
    for i in range(1, n):
        x, y, w, h, ar = st[i]
        if ar < 150 or w < 25 or w > 260 or h > 90: continue     # not a hair ink edge or a big outline run
        if w > 1.6 * h and ar / w >= 12: out |= lab == i          # brows are >= 13 px thick; thinner = a stray edge line
    return out


def brows(a, cy, hm):
    """brow candidates that are brows, not ink strands/edges of the hair itself: a brow has bare skin under it (a hair
    strand line or the fringe's own edge has hair fill under it or around it)."""
    bm = brow_mask(a, cy)
    hf = cv2.dilate(hm.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
    he = cv2.dilate(hm.astype(np.uint8), np.ones((17, 17), np.uint8)) > 0
    light = (a[..., :3].astype(int).mean(2) >= 150) & (a[..., 3] > 200) & ~hf
    n, lab, st, _ = cv2.connectedComponentsWithStats(bm.astype(np.uint8), 8)
    out = np.zeros_like(bm)
    for i in range(1, n):
        m = lab == i
        if (m & hf).sum() > 0.5 * m.sum(): continue            # lies in the hair: a strand line, not a brow
        if (m & he).sum() > 0.7 * m.sum(): continue            # runs along the hair: the hair/brim's own edge line
        sh = np.zeros_like(m); sh[10:] = m[:-10]; sh &= ~m      # 10 px under the stroke
        if sh.sum() and light[sh].mean() < 0.5: continue        # no skin under it
        out |= m
    return out


def gap_hw(a, cy):
    hm = hair_mask(a, cy)
    if hm.sum() == 0: return None
    zone = cv2.dilate(hm.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25))) > 0
    ball = brows(a, cy, hm)
    bm = ball & ~zone
    if bm.sum() == 0:
        if (ball & zone).any(): return 0.0      # a brow inside the hair edge
        return None
    dist = cv2.distanceTransform((~zone).astype(np.uint8), cv2.DIST_L2, 5)
    return float(dist[bm].min()) / HEADW


_CY = {}


def _one(args):
    p, d = args
    f = os.path.basename(p); k = f.split('_h_')[0]
    if k not in _CY:
        bp = os.path.join(d, f'{k}_h_back.png')
        _CY[k] = T.disc_cy(np.array(Image.open(bp).convert('RGBA'))) if os.path.exists(bp) else 544.0
    return f, gap_hw(np.array(Image.open(p).convert('RGBA')), _CY[k])


def main():
    d = sys.argv[1]
    kind = sys.argv[sys.argv.index('--kind') + 1] if '--kind' in sys.argv else ''
    mn = float(sys.argv[sys.argv.index('--min') + 1]) if '--min' in sys.argv else 0.05
    fs = [p for p in sorted(glob.glob(os.path.join(d, f'{kind}*_h_*.png')))
          if not (p.endswith('@B.png') or p.endswith('_back.png'))]
    from multiprocessing import Pool
    with Pool(int(os.environ.get('JOBS', os.cpu_count() or 2))) as pool:
        res = pool.map(_one, [(p, d) for p in fs], chunksize=8)
    bad, n, worst = [], 0, (9, '')
    for f, g in res:
        if g is None: continue
        n += 1
        if g < worst[0]: worst = (g, f)
        if g < mn: bad.append((f, round(g, 4)))
    if '--out' in sys.argv:
        with open(sys.argv[sys.argv.index('--out') + 1], 'w') as fh:
            fh.writelines('%s %.4f\n' % b for b in bad)
    print('browhair: %d cards with hair+brows, min gap %.4f HW (%s), threshold %.3f' % (n, worst[0], worst[1], mn))
    for b in bad[:20]: print('  FAIL', *b)
    print('FAIL %d' % len(bad) if bad else 'PASS')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
