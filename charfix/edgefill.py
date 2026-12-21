"""edgefill.py - hair runs right up to the head outline (checks/headedge.py; the monk has his own fix in monkhair.py v4).

Where a hair shape stops just short of the head outline, a sliver of skin shows between two ink lines and the head edge
looks doubled. The gap depends only on the head and the view, not on the expression, so it is found once on the
featureless turned head and the same patch goes on every card: sliver -> hair colour, the hair's own ink line next to it
-> hair colour, the head outline stays.
"""
import numpy as np, cv2


def patch(bare, cy):
    """(mask, colours) for one featureless head card, or None"""
    rgb = bare[..., :3].astype(int); lum = rgb.mean(2); al = bare[..., 3] > 200
    light = (lum > 170) & (rgb.max(2) - rgb.min(2) < 40) & al
    ink = (lum < 62) & al
    hair = al & ~light & ~ink
    n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(hair.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), 8)
    big = [i for i in range(1, n) if st[i, 4] > 6000]
    if not big: return None                                                # bald, or ink-black hair
    hair = np.isin(lab, big)
    depth = cv2.distanceTransform(al.astype(np.uint8), cv2.DIST_L2, 5)
    ell = lambda k: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))
    body = cv2.dilate(cv2.morphologyEx(light.astype(np.uint8), cv2.MORPH_OPEN, ell(27)), ell(5)) > 0
    thin = light & ~body & (depth < 60)
    nearhair = cv2.dilate(hair.astype(np.uint8), ell(31)) > 0
    Y = np.arange(al.shape[0])[:, None]
    n, lab, st, _ = cv2.connectedComponentsWithStats((thin & nearhair & (Y < cy + 0.30 * 361)).astype(np.uint8), 8)
    sl = np.zeros_like(al)
    for i in range(1, n):
        if st[i, 4] >= 60: sl |= lab == i
    if not sl.any(): return None
    # the ink between sliver and hair, not the head outline (outermost ~20 px of the silhouette)
    closed = cv2.morphologyEx((hair | sl).astype(np.uint8), cv2.MORPH_CLOSE, ell(21)) > 0
    seam = closed & ~hair & ~sl & (cv2.dilate(sl.astype(np.uint8), ell(23)) > 0) & (depth > 21) & al
    m = cv2.dilate(sl.astype(np.uint8), ell(3)).astype(bool) & al & (depth > 14) | seam
    # nearest clean hair colour
    src = cv2.erode(hair.astype(np.uint8), ell(7)) > 0
    _, lb = cv2.distanceTransformWithLabels((~src).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
    ys, xs = np.nonzero(src); col = np.zeros((lb.max() + 1, 3), np.uint8); col[lb[ys, xs]] = bare[ys, xs, :3]
    out = bare[..., :3].copy(); out[m] = cv2.medianBlur(col[lb], 9)[m]
    return m, out


def apply(a, bare, p):
    if p is None: return a
    m, c = p
    ok = m & (np.abs(a[..., :3].astype(int) - bare[..., :3]).sum(2) < 40)    # a brow or drop drawn there stays
    a[ok, :3] = c[ok]
    return a


def main():
    """usage: python3 edgefill.py LIB_FACE2 DIR kind[,kind]   every F/Q/P/B card of the kinds in DIR, plus library F cards that need it"""
    import sys, os, glob, browfix as BF, turncards as T
    lib, d, ks = sys.argv[1:4]
    for k in ks.split(','):
        bare, cy = BF.bare_heads(lib, k); n = 0
        ps = {v: patch(im, cy) for v, (im, _) in bare.items()}
        for v, (im, _) in bare.items():
            if ps[v] is None: continue
            fs = {os.path.basename(f): f for f in glob.glob(os.path.join(lib, f'{k}_h_*@F.png'))} if v == 'F' else {}
            fs.update({os.path.basename(f): f for f in glob.glob(os.path.join(d, f'{k}_h_*@{v}.png'))})
            for b, f in fs.items(): T.save(apply(T.load(f), im, ps[v]), os.path.join(d, b)); n += 1
        for f in glob.glob(os.path.join(d, f'{k}_h_*@B.png')):
            a = T.load(f); p = patch(a, cy)
            if p: T.save(apply(a, a.copy(), p), f); n += 1
        print('EDGEFILL', k, {v: p is not None for v, p in ps.items()}, n, flush=True)


if __name__ == '__main__': main()
