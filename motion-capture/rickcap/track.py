"""rickcap.track - per-frame 2D capture of one Rick character from its SAM2 mask (segment.py).
Rick's cards: round head + bean torso (thick parts), stick limbs (thin parts), mitten hands, short line feet.
  body   = mask opened with a disk ~0.11 HW (thick parts); limbs = mask minus dilated body
  head   = bright low-chroma part of body in the upper half; ellipse fit -> centre, HW
  torso  = body minus head; PCA axis -> neck (top), hip (bottom), tilt
  limbs  = skeleton of the limb mask; every leaf endpoint >= .3 HW (geodesic) from the body is a limb end; geodesic path
           back to the body = limb polyline. leg/arm by attach height on the torso axis and whether the end is below the hip.
Keypoints: attach (hip/shoulder), knee/elbow = max distance from the attach->ankle chord, ankle = sharpest bend in the
last 35 % (foot), toe/hand = end."""
import cv2, numpy as np, heapq
from scipy import ndimage as ndi
from skimage.morphology import skeletonize

N8 = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]

def resample(P, n=13):
    P = np.asarray(P, float)
    if len(P) < 2: return np.repeat(P[:1], n, 0)
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    t = np.linspace(0, s[-1], n)
    return np.c_[np.interp(t, s, P[:, 0]), np.interp(t, s, P[:, 1])]

def dijkstra(sk, srcs):
    dist = {}; par = {}; pq = []
    for s in srcs: dist[s] = 0.0; par[s] = None; pq.append((0.0, s))
    heapq.heapify(pq); H, W = sk.shape
    while pq:
        d, p = heapq.heappop(pq)
        if d > dist[p]: continue
        for dy, dx in N8:
            q = (p[0] + dy, p[1] + dx)
            if 0 <= q[0] < H and 0 <= q[1] < W and sk[q]:
                nd = d + (1.4142 if dy and dx else 1.0)
                if nd < dist.get(q, 1e18): dist[q] = nd; par[q] = p; heapq.heappush(pq, (nd, q))
    return dist, par

def back(par, q):
    out = []
    while q is not None: out.append(q); q = par[q]
    return out  # end -> source

def bend_point(P, a=0.0, b=1.0):
    """index of max distance from chord between P[ia] and P[ib]"""
    n = len(P); ia, ib = int(a * (n - 1)), int(b * (n - 1))
    A, B = P[ia], P[ib]; d = B - A; L = np.hypot(*d) + 1e-9
    dist = np.abs((P[ia:ib + 1, 0] - A[0]) * d[1] - (P[ia:ib + 1, 1] - A[1]) * d[0]) / L
    return ia + int(np.argmax(dist)), float(dist.max() / L)

def analyse(img, mask, hw_prior):
    m = mask > 0
    if m.sum() < 100: return dict(ok=False)
    r = max(3, int(0.11 * hw_prior))
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
    body = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, k).astype(bool)
    lab, n = ndi.label(body)
    if n == 0: return dict(ok=False)
    sizes = ndi.sum(body, lab, range(1, n + 1)); body = lab == (1 + int(np.argmax(sizes)))
    # head = bright, low-chroma part of the body, upper region
    L = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
    white = (L[..., 0] > 195) & (np.abs(L[..., 1].astype(int) - 128) < 12) & (np.abs(L[..., 2].astype(int) - 128) < 16)
    ys, xs = np.nonzero(body); ytop, ybot = ys.min(), ys.max()
    hcand = body & white & (np.arange(img.shape[0])[:, None] < ytop + 0.55 * (ybot - ytop))
    hl, hn = ndi.label(hcand)
    if hn == 0: return dict(ok=False)
    hs = ndi.sum(hcand, hl, range(1, hn + 1)); hmask = hl == (1 + int(np.argmax(hs)))
    hy, hx = np.nonzero(hmask); pts = np.c_[hx, hy].astype(np.float32)
    hull = cv2.convexHull(pts)
    (ex, ey), (ma, mb), ang = cv2.fitEllipse(hull) if len(hull) >= 5 else ((hx.mean(), hy.mean()), (1, 1), 0)
    # equator: row of max white width inside the head blob's filled silhouette (robust to hats on top, torso below)
    hf = ndi.binary_fill_holes(hmask)
    rows_w = hf.sum(1); ry = np.nonzero(rows_w)[0]
    wsm = np.convolve(rows_w.astype(float), np.ones(5) / 5, 'same'); eq = int(np.argmax(wsm))
    xs_eq = np.nonzero(hf[max(0, eq - 2):eq + 3].any(0))[0]
    hw = float(xs_eq.max() - xs_eq.min() + 1); ex = float((xs_eq.max() + xs_eq.min()) / 2); ey = float(eq); ma = mb = hw; ang = 0.0
    hmask_d = cv2.ellipse(np.zeros(m.shape, np.uint8), (int(ex), int(ey)), (int(ma / 2 + .06 * hw), int(mb / 2 + .06 * hw)), ang, 0, 360, 1, -1).astype(bool)
    torso = body & ~hmask_d & (np.arange(img.shape[0])[:, None] > ey)
    tl, tn = ndi.label(torso)
    if tn == 0: return dict(ok=False)
    ts = ndi.sum(torso, tl, range(1, tn + 1)); torso = tl == (1 + int(np.argmax(ts)))
    torso &= (np.arange(img.shape[0])[:, None] > ey + 0.55 * hw)
    ty, tx = np.nonzero(torso)
    if len(ty) < 50: return dict(ok=False)
    pc = np.c_[tx, ty].astype(float); mu = pc.mean(0)
    ev, evec = np.linalg.eigh(np.cov((pc - mu).T)); ax = evec[:, 1] * (1 if evec[1, 1] > 0 else -1)
    proj = (pc - mu) @ ax; t0, t1 = np.percentile(proj, 0.5), np.percentile(proj, 99.5)
    # trim leg/arm overlaps hanging off the bean: bottom = last slice (along the axis) still wider than 45 % of the median width
    perp0 = np.array([ax[1], -ax[0]]); wv = (pc - mu) @ perp0
    bins = np.arange(np.floor(t0), np.ceil(t1) + 2, 2.0); idx = np.digitize(proj, bins)
    widths = np.array([np.ptp(wv[idx == i]) if (idx == i).sum() > 2 else 0 for i in range(1, len(bins))])
    if len(widths) > 5:
        med = np.median(widths[widths > 0]); good = np.nonzero(widths > 0.45 * med)[0]
        if len(good): t1 = min(t1, bins[good.max() + 1])
    hip = mu + ax * t1; neck = mu + ax * t0
    perp = np.array([ax[1], -ax[0]]); wid = (pc - mu) @ perp
    tilt = float(np.degrees(np.arctan2(ax[0], ax[1])))
    # limbs: thin mask parts outside the body + dark ink strokes inside the torso (arms drawn over the bean), minus the outline band
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    kk = max(7, int(0.16 * hw_prior) | 1)
    bh = cv2.morphologyEx(g, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (kk, kk)))
    ow = max(2, int(0.06 * hw_prior))
    inner = cv2.erode(body.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * ow + 1, 2 * ow + 1))).astype(bool)
    ink_in = inner & torso & (bh > 35) & (g < 140)
    ink_in = cv2.morphologyEx(ink_in.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)).astype(bool)
    bodyd = cv2.dilate(body.astype(np.uint8), np.ones((3, 3), np.uint8), iterations=max(1, r // 2)).astype(bool)
    limbm = (m & ~body) | ink_in
    band = bodyd & ~inner
    sk = skeletonize(limbm | (cv2.dilate(limbm.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & band & m))
    srcs = [tuple(p) for p in np.argwhere(sk & band)]
    out = dict(ok=True, hw=hw, head=dict(cx=float(ex), cy=float(ey), a=float(ma), b=float(mb), ang=float(ang)),
               neck=neck.tolist(), hip=hip.tolist(), tilt=tilt, torso_len=float(t1 - t0), torso_wid=float(np.ptp(np.percentile(wid, [1, 99]))),
               limbs=[])
    if not srcs: return out
    dist, par = dijkstra(sk, srcs)
    nb = ndi.convolve(sk.astype(np.uint8), np.ones((3, 3), np.uint8), mode='constant') - 1
    leaves = [tuple(p) for p in np.argwhere(sk & (nb == 1)) if tuple(p) in dist and dist[tuple(p)] > 0.3 * hw]
    # drop leaves whose path is mostly shared with a longer leaf (spurs): keep if its private branch > .1 HW
    leaves.sort(key=lambda p: -dist[p]); used = set(); limbs = []
    for e in leaves:
        path = back(par, e); priv = 0
        for q in path:
            if q in used: break
            priv += 1
        if priv < 0.12 * hw: continue
        used.update(path)
        P = np.array([(q[1], q[0]) for q in path[::-1]], float)  # attach -> end, (x,y)
        a = P[0]; frac = ((a - mu) @ ax - t0) / max(1, t1 - t0); side = float((a - mu) @ perp)
        kind = 'leg' if (frac > 0.72 and P[-1, 1] > hip[1] - 0.05 * hw) else ('arm' if frac > -0.15 else 'head')
        R = resample(P, 25); kp = {}
        if kind == 'leg':
            ia, sh = bend_point(R, 0.62, 1.0)  # ankle: bend in the foot end
            ia = ia if sh > 0.12 else 24
            ik, _ = bend_point(R, 0.0, ia / 24.0)
            kp = dict(root=R[0], mid=R[ik], ankle=R[ia], end=R[-1])
        else:
            ie, _ = bend_point(R, 0.0, 1.0); kp = dict(root=R[0], mid=R[ie], end=R[-1])
        limbs.append(dict(kind=kind, poly=R.tolist(), length=float(dist[e]), attach_frac=float(frac), side=side,
                          kp={k: v.tolist() for k, v in kp.items()}))
    legs = sorted([l for l in limbs if l['kind'] == 'leg'], key=lambda l: -l['length'])
    arms = sorted([l for l in limbs if l['kind'] == 'arm'], key=lambda l: -l['length'])
    def distinct(ls):
        keep = []
        for l in ls:
            if all(np.hypot(*(np.array(l['kp']['end']) - k['kp']['end'])) > 0.2 * hw for k in keep): keep.append(l)
        return keep[:2]
    out['limbs'] = distinct(legs) + distinct(arms)
    L2 = distinct(legs)
    if len(L2) == 2: out['hip_legs'] = ((np.array(L2[0]['kp']['root']) + L2[1]['kp']['root']) / 2).tolist()
    out['extra'] = [l for l in limbs if l['kind'] == 'head']
    return out

def draw(img, r):
    o = img.copy()
    if not r.get('ok'): return o
    h = r['head']; cv2.ellipse(o, (int(h['cx']), int(h['cy'])), (int(h['a'] / 2), int(h['b'] / 2)), h['ang'], 0, 360, (0, 255, 255), 2)
    cv2.line(o, tuple(map(int, r['neck'])), tuple(map(int, r['hip'])), (255, 0, 255), 3)
    for L in r['limbs']:
        P = np.array(L['poly'], np.int32); c = (0, 0, 255) if L['kind'] == 'leg' else (255, 128, 0)
        if L.get('id'): c = {'legA': (0, 0, 255), 'legB': (0, 200, 0), 'armA': (255, 128, 0), 'armB': (255, 0, 200)}.get(L['id'], c)
        cv2.polylines(o, [P], False, c, 2)
        for k, v in L['kp'].items(): cv2.circle(o, tuple(map(int, v)), 5, c, -1)
    return o
