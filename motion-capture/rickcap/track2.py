"""rickcap.track2 - per-frame 2D capture of one Rick character (v2).  Same analyse(img, mask, hw_prior) signature and output
schema as track.py (ok, hw, head, neck, hip, tilt, torso_len, torso_wid, limbs[kind,poly,length,attach_frac,side,kp], hip_legs,
extra) plus: conf{part: 0..1}, vis{part: bool}, arms[], legs[] (named keypoints), head.r, ink, dbg.

Rick's cards: white round head (ink outline, often a hat), coloured bean torso (ink outline), limbs = thin ink strokes (far limbs
lighter grey), mitten/ball hands, short bar feet.  Arms come out of the bean near the top or are drawn ACROSS it.

  head   = RANSAC circle on the contour of the white face region (hat brims, features, props are outliers) -> centre, r, HW = 2r
  torso  = mask opened (~.13 HW) minus the head disk; neck = torso top centre on the PCA axis, hip = torso bottom centre
           (mean of the bottom band, so a held drawing gives the same point); hip only if the bean bottom is visible
           (rounded taper, not on the frame edge, not a straight occluder cut)
  limbs  = skeleton of [thin mask parts + dark ink strokes over the bean + thin ink strokes outside the mask that touch the
           torso outline (far arms SAM dropped)].  Each free stroke end is traced back along the skeleton choosing the
           straightest branch at junctions, through the torso outline into the bean, until the stroke ends (shoulder over the
           bean) or merges with the outline (shoulder on the outline).  arm/leg from where it attaches and where it ends.
  arm    = shoulder (attach), elbow (max distance from shoulder-hand chord; midpoint if straight), hand (centre of the
           mitten blob at the end), side sL/sR = screen side of the shoulder w.r.t. the torso axis.
  conf   = per part 0..1 from fit quality (head arc coverage/residual, torso taper/visibility, limb ink support/length).
"""
import cv2, numpy as np
from scipy import ndimage as ndi
from skimage.morphology import skeletonize

N8 = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
RNG = np.random.default_rng(0)
DEBUG = False


def disk(r):
    r = max(1, int(round(r)))
    return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))


def resample(P, n=25):
    P = np.asarray(P, float)
    if len(P) < 2: return np.repeat(P[:1], n, 0)
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    if s[-1] <= 0: return np.repeat(P[:1], n, 0)
    t = np.linspace(0, s[-1], n)
    return np.c_[np.interp(t, s, P[:, 0]), np.interp(t, s, P[:, 1])]


def plen(P): P = np.asarray(P, float); return float(np.hypot(*np.diff(P, axis=0).T).sum()) if len(P) > 1 else 0.0


def bend_point(P, a=0.0, b=1.0):
    n = len(P); ia, ib = int(a * (n - 1)), int(b * (n - 1))
    if ib - ia < 2: return ia, 0.0
    A, B = P[ia], P[ib]; d = B - A; L = np.hypot(*d) + 1e-9
    dist = np.abs((P[ia:ib + 1, 0] - A[0]) * d[1] - (P[ia:ib + 1, 1] - A[1]) * d[0]) / L
    return ia + int(np.argmax(dist)), float(dist.max() / L)


# ---------------------------------------------------------------- head
def fit_circle(P):
    x, y = P[:, 0], P[:, 1]
    A = np.c_[2 * x, 2 * y, np.ones(len(x))]; b = x * x + y * y
    c, *_ = np.linalg.lstsq(A, b, rcond=None)
    r = np.sqrt(max(c[2] + c[0] ** 2 + c[1] ** 2, 1e-6))
    return c[0], c[1], r


def ransac_circle(P, rmin, rmax, it=900):
    n = len(P)
    if n < 12: return None
    i = np.random.default_rng(0).integers(0, n, (it, 3))     # fixed seed: a held drawing gives the same circle
    A, B, C = P[i[:, 0]], P[i[:, 1]], P[i[:, 2]]
    ax, ay, bx, by, cx, cy = A[:, 0], A[:, 1], B[:, 0], B[:, 1], C[:, 0], C[:, 1]
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ok = np.abs(d) > 1e-6; d[~ok] = 1
    ux = ((ax ** 2 + ay ** 2) * (by - cy) + (bx ** 2 + by ** 2) * (cy - ay) + (cx ** 2 + cy ** 2) * (ay - by)) / d
    uy = ((ax ** 2 + ay ** 2) * (cx - bx) + (bx ** 2 + by ** 2) * (ax - cx) + (cx ** 2 + cy ** 2) * (bx - ax)) / d
    r = np.hypot(ax - ux, ay - uy)
    ok &= (r > rmin) & (r < rmax)
    if not ok.any(): return None
    ux, uy, r = ux[ok], uy[ok], r[ok]
    D = np.abs(np.hypot(P[None, :, 0] - ux[:, None], P[None, :, 1] - uy[:, None]) - r[:, None])
    tol = np.maximum(1.5, 0.03 * r)[:, None]
    score = (D < tol).sum(1)
    outs = []; taken = []
    for k in np.argsort(-score)[:60]:
        if any(np.hypot(ux[k] - a, uy[k] - b) < 0.15 * r[k] and abs(r[k] - c) < 0.15 * r[k] for a, b, c in taken): continue
        taken.append((ux[k], uy[k], r[k]))
        cx, cy, rr = ux[k], uy[k], r[k]
        for _ in range(3):
            dd = np.abs(np.hypot(P[:, 0] - cx, P[:, 1] - cy) - rr); inl = dd < max(1.5, 0.03 * rr)
            if inl.sum() < 8: break
            cx, cy, rr = fit_circle(P[inl])
        dd = np.hypot(P[:, 0] - cx, P[:, 1] - cy) - rr; inl = np.abs(dd) < max(1.5, 0.03 * rr)
        ang = np.arctan2(P[inl, 1] - cy, P[inl, 0] - cx)
        cov = len(np.unique(((ang + np.pi) / (2 * np.pi) * 36).astype(int) % 36)) / 36.0
        rms = float(np.sqrt(np.mean(dd[inl] ** 2))) if inl.any() else 99
        outs.append(dict(cx=float(cx), cy=float(cy), r=float(rr), cov=cov, rms=rms, n=int(inl.sum())))
        if len(outs) >= 12: break
    return outs


def find_head(img, m, hw0, lab):
    H, W = m.shape
    L, a, b = lab[..., 0].astype(int), lab[..., 1].astype(int) - 128, lab[..., 2].astype(int) - 128
    # regions enclosed by ink (any colour that is not ink); the face is one of them, split from hat/torso by ink lines
    nonink = ~(((L < 75) & (np.hypot(a, b) < 30)) | (L < 50))
    pale = (L > 140) & (np.hypot(a, b) < 30)
    md = cv2.dilate(m.astype(np.uint8), disk(2)).astype(bool)
    comps = []
    for cm, ro in ((pale, 1), (pale, max(2, 0.04 * hw0)), (nonink, 1)):     # pale face region (also opened: cut thin bridges to pale clothes); ink-enclosed paint as fallback
        cand = cv2.morphologyEx((cm & md).astype(np.uint8), cv2.MORPH_OPEN, disk(ro))   # no closing: keep the head split from the torso by the ink line
        lab_, n = ndi.label(cand)
        if n == 0: continue
        sizes = ndi.sum(cand, lab_, range(1, n + 1))
        for i in np.argsort(-sizes)[:6]:
            if sizes[i] >= max(150, 0.03 * (0.785 * hw0 * hw0)): comps.append(lab_ == i + 1)
        if ro == 1 and cm is pale and n > 1:
            # a big mustache / mouth can cut the face in two: also try the hull of pale pieces lying close together
            cents = ndi.center_of_mass(cand, lab_, range(1, n + 1)); big = [i for i in np.argsort(-sizes)[:8] if sizes[i] > 0.005 * hw0 * hw0]
            for i in big[:4]:
                grp = [j for j in big if np.hypot(cents[j][0] - cents[i][0], cents[j][1] - cents[i][1]) < 0.6 * hw0]
                if len(grp) < 2: continue
                pts = np.vstack([np.argwhere(lab_ == j + 1)[:, ::-1] for j in grp]).astype(np.int32)
                hull = cv2.convexHull(pts); u = np.zeros((H, W), np.uint8); cv2.fillPoly(u, [hull], 1)
                comps.append(u.astype(bool) & md)
    if not comps: return None
    ys = np.nonzero(m.any(1))[0]; mtop, mbot = ys.min(), ys.max()
    best = None
    yy, xx = np.ogrid[:H, :W]
    for cmask in comps:
        comp = ndi.binary_fill_holes(cmask).astype(np.uint8)
        # seed: largest inscribed circle of the region (a hat-covered face still holds a big inscribed disk)
        dtc = cv2.distanceTransform(comp, cv2.DIST_L2, 5); r0 = float(dtc.max())
        if r0 < 0.12 * hw0: continue
        k0 = np.unravel_index(int(np.argmax(dtc)), dtc.shape); c0 = np.array([k0[1], k0[0]], float)
        cs, _ = cv2.findContours(comp, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        P = np.vstack([c[:, 0, :] for c in cs]).astype(float)
        P = P[(P[:, 0] > 2) & (P[:, 0] < W - 3) & (P[:, 1] > 2) & (P[:, 1] < H - 3)]
        dp = np.hypot(P[:, 0] - c0[0], P[:, 1] - c0[1]); P = P[(dp > 0.85 * r0) & (dp < max(2.6 * r0, 1.6 * hw0))]
        if len(P) < 20: continue
        if len(P) > 500: P = P[np.linspace(0, len(P) - 1, 500).astype(int)]
        hyps = ransac_circle(P, max(0.15 * hw0, 0.9 * r0), max(0.8 * hw0, 1.3 * r0)) or []
        if DEBUG: print(' comp area', int(comp.sum()), 'seed', c0, round(r0), 'P', len(P), 'hyps', [(round(h['cx']), round(h['cy']), round(h['r'])) for h in hyps[:5]])
        for c in hyps:
            if np.hypot(c['cx'] - c0[0], c['cy'] - c0[1]) > c['r'] - 0.8 * r0: continue      # must contain the seed disk
            inside = (xx - c['cx']) ** 2 + (yy - c['cy']) ** 2 < (0.85 * c['r']) ** 2
            fill = (comp.astype(bool) & inside).sum() / max(1, inside.sum())
            lowin = inside & (yy > c['cy'])
            inm = (md & lowin).sum() / max(1, lowin.sum())     # lower half inside the SAM mask (SAM often leaves the hat out)
            if inm < 0.8: continue
            # boundary support: angles where it is face-white just inside the circle and not face-white just outside
            ang = np.linspace(0, 2 * np.pi, 72, endpoint=False); ca, sa = np.cos(ang), np.sin(ang)
            def samp(rad):
                X = np.clip((c['cx'] + rad * ca).astype(int), 0, W - 1); Y = np.clip((c['cy'] + rad * sa).astype(int), 0, H - 1)
                return pale[Y, X], (X > 0) & (X < W - 1) & (Y > 0) & (Y < H - 1)
            pin, v1 = samp(0.9 * c['r']); pout, v2 = samp(1.12 * c['r']); pout2, _ = samp(1.25 * c['r'])
            sup = pin & ~pout & ~pout2 & v1 & v2
            bad = pin & (pout & pout2)                       # face-white continues outside: circle too small
            lower = sa > -0.2                                 # lower part of the head (hats cover the top)
            low_pale = pin[lower].mean()
            if DEBUG: print('   raw', round(c['cx']), round(c['cy']), round(c['r']), 'inm %.2f lowpale %.2f' % (inm, low_pale))
            if low_pale < 0.5: continue
            supf = sup.mean(); badf = bad.mean()
            top = 1.0 - np.clip((c['cy'] - mtop) / max(1, mbot - mtop), 0, 1)
            lum = 0.15 + float(pale[inside].mean())
            sz = np.exp(-0.5 * (np.log(c['r'] / (0.5 * hw0)) / 0.45) ** 2)       # loose prior on the catalogue head size
            score = max(0.0, supf - 1.5 * badf) * c['r'] * low_pale * lum * (0.4 + 0.6 * top) * (0.3 + 0.7 * sz)
            c['fill'] = float(max(fill, low_pale)); c['score'] = float(score); c['sup'] = float(supf); c['bad'] = float(badf)
            if DEBUG: print('  hyp', {k: round(v, 2) for k, v in c.items()}, 'r0', round(r0, 1))
            if best is None or score > best['score']: best = c
    return best


# ---------------------------------------------------------------- limbs: tracing on a skeleton
def sk_neighbors(sk, p):
    H, W = sk.shape; out = []
    for dy, dx in N8:
        q = (p[0] + dy, p[1] + dx)
        if 0 <= q[0] < H and 0 <= q[1] < W and sk[q]: out.append(q)
    return out


def walk_branch(sk, start, prev, n, visited):
    """follow the skeleton from start (coming from prev) up to n px, return the list of points (stops at junctions)"""
    path = [start]; p, pr = start, prev
    for _ in range(n):
        nb = [q for q in sk_neighbors(sk, p) if q != pr and q not in visited and q not in path]
        if len(nb) != 1: break
        pr, p = p, nb[0]; path.append(p)
    return path


def trace(sk, end, maxlen, look):
    """trace from a free end along the skeleton, at junctions continue with the straightest branch"""
    path = [end]; visited = {end}
    while len(path) < maxlen:
        p = path[-1]
        nb = [q for q in sk_neighbors(sk, p) if q not in visited]
        if not nb: break
        if len(nb) > 1:
            # collapse adjacent duplicates (8-neighbour clusters at junctions): candidate branches by short walk
            d0 = np.array(path[-1], float) - np.array(path[max(0, len(path) - look)], float)
            if np.hypot(*d0) < 1e-6: d0 = np.array([0.0, 0.0])
            best = None
            for q in nb:
                br = walk_branch(sk, q, p, look, visited)
                d1 = np.array(br[-1], float) - np.array(p, float)
                n0, n1 = np.hypot(*d0), np.hypot(*d1)
                cosang = float(d0 @ d1 / (n0 * n1)) if n0 > 0 and n1 > 0 else 0.0
                sc = cosang + 0.002 * len(br)
                if best is None or sc > best[0]: best = (sc, q, br)
            if best[0] < -0.2: break           # no forward continuation: stop
            q = best[1]
            for r in nb: visited.add(r)
        else:
            q = nb[0]
        visited.add(q); path.append(q)
    return path


def ridge_follow(resp, ok, p, d, step, maxn, thr, ok0=None, n0=0):
    """follow a thin dark ridge (blackhat response) from p in direction d; stays where ok; returns the points"""
    H, W = resp.shape; pts = []; d = d / (np.hypot(*d) + 1e-9); vals = []
    for _ in range(maxn):
        best = None
        for a in np.radians(np.arange(-36, 37, 6)):
            c, s_ = np.cos(a), np.sin(a); dd = np.array([c * d[0] - s_ * d[1], s_ * d[0] + c * d[1]])
            q1 = p + dd * step; q2 = p + dd * step * 0.5
            okm = ok0 if (ok0 is not None and len(pts) < n0) else ok
            if not (0 <= q1[0] < W - 1 and 0 <= q1[1] < H - 1) or not okm[int(q1[1]), int(q1[0])]: continue
            v = 0.6 * resp[int(q1[1]), int(q1[0])] + 0.4 * resp[int(q2[1]), int(q2[0])] - 0.05 * abs(np.degrees(a))
            if best is None or v > best[0]: best = (v, q1, dd)
        if best is None or best[0] < thr: break
        vals.append(best[0]); p = best[1]; d = 0.6 * d + 0.4 * best[2]; d /= np.hypot(*d) + 1e-9; pts.append(p.copy())
    return pts, (float(np.mean(vals)) if vals else 0.0)


def blob_centre(dark, p, rad):
    """centre of the thickest dark blob near p (mitten / ball hand)"""
    H, W = dark.shape; y0, y1 = max(0, int(p[1] - rad)), min(H, int(p[1] + rad + 1)); x0, x1 = max(0, int(p[0] - rad)), min(W, int(p[0] + rad + 1))
    sub = dark[y0:y1, x0:x1].astype(np.uint8)
    if sub.sum() < 5: return p, 0.0
    sub = ndi.binary_fill_holes(sub).astype(np.uint8)
    dt = cv2.distanceTransform(sub, cv2.DIST_L2, 3)
    yy, xx = np.mgrid[y0:y1, x0:x1]; near = np.hypot(xx - p[0], yy - p[1]) <= rad
    dt = dt * near
    k = np.unravel_index(int(np.argmax(dt)), dt.shape)
    return np.array([x0 + k[1], y0 + k[0]], float), float(dt[k])


# ---------------------------------------------------------------- main
def analyse(img, mask, hw_prior, want_dbg=False):
    H, W = mask.shape[:2]
    m = mask > 0
    if m.sum() < 150: return dict(ok=False, why='empty mask')
    hw0 = float(hw_prior)
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB); g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    conf = {}; vis = {}

    # ---- head
    hd = find_head(img, m, hw0, lab)
    if hd is None: return dict(ok=False, why='no head')
    cx, cy, r = hd['cx'], hd['cy'], hd['r']; hw = 2 * r
    conf['head'] = float(np.clip((hd['cov'] - 0.3) / 0.45, 0, 1) * np.clip(1.6 - hd['rms'] / max(1, 0.02 * r), 0, 1) * np.clip(hd['fill'] / 0.8, 0, 1))
    head_cut = (cx - r < 2) or (cx + r > W - 3) or (cy - r < 2) or (cy + r > H - 3)
    vis['head'] = True

    # ---- torso
    rt = max(3, 0.13 * hw)
    body = cv2.morphologyEx(ndi.binary_fill_holes(m).astype(np.uint8), cv2.MORPH_OPEN, disk(rt)).astype(bool)
    yy, xx = np.mgrid[:H, :W]
    hdisk = (xx - cx) ** 2 + (yy - cy) ** 2 < (r + 0.09 * hw) ** 2
    tor = body & ~hdisk & (yy > cy)
    tl, tn = ndi.label(tor)
    out = dict(ok=True, hw=float(hw), head=dict(cx=cx, cy=cy, a=hw, b=hw, ang=0.0, r=r), conf=conf, vis=vis, limbs=[], arms=[], legs=[], extra=[])
    torso_ok = False
    near = cv2.dilate(hdisk.astype(np.uint8), disk(0.15 * hw)).astype(bool)
    if tn:
        ts = ndi.sum(tor, tl, range(1, tn + 1))
        cands = [i for i in range(tn) if (near & (tl == i + 1)).any()] or list(range(tn))
        i = max(cands, key=lambda i: ts[i]); tor = tl == i + 1
        torso_ok = tor.sum() > 0.2 * hw * hw
    if torso_ok:
        # refine with the ink outline: the bean = paint regions enclosed by ink inside the opened mask (SAM fills gaps
        # between arms/legs and the body with background; those are separate paint regions behind the outline)
        Lc0 = lab[..., 0].astype(np.int16); ch0 = np.hypot(lab[..., 1].astype(np.float32) - 128, lab[..., 2].astype(np.float32) - 128)
        ink0 = ((Lc0 < 75) & (ch0 < 30)) | (Lc0 < 50)
        paint = tor & ~ink0
        pl, pn = ndi.label(paint)
        if pn:
            ps = ndi.sum(paint, pl, range(1, pn + 1))
            labf = lab.reshape(-1, 3).astype(np.float32)
            main = int(np.argmax(ps))                     # the bean's dominant paint colour
            col = labf[(pl == main + 1).ravel()].mean(0)
            # drop paint regions of a clearly different colour (background SAM swallowed between limbs and body);
            # interior details (stripes, badges) come back with the hole filling
            keep = tor.copy()
            mm8 = m.astype(np.uint8)
            outring = (cv2.dilate(mm8, disk(0.12 * hw)).astype(bool) & ~cv2.dilate(mm8, disk(3)).astype(bool))
            for k in range(pn):
                if k == main or ps[k] > 0.35 * tor.sum(): continue
                reg = pl == k + 1
                c2 = labf[reg.ravel()].mean(0); dcol = np.linalg.norm(c2 - col)
                if dcol < 30 or (reg & near).any(): continue      # the bean's top (under the head) is never a gap
                # background seen through a gap: colour like the surroundings just outside the mask near the region
                ys_, xs_ = np.nonzero(reg); y0_, y1_, x0_, x1_ = ys_.min(), ys_.max() + 1, xs_.min(), xs_.max() + 1; pad = int(0.3 * hw)
                sl = (slice(max(0, y0_ - pad), y1_ + pad), slice(max(0, x0_ - pad), x1_ + pad))
                orr = outring[sl]
                if orr.sum() < 20: continue
                bgc = lab[sl][orr].reshape(-1, 3).astype(np.float32).mean(0)
                if np.linalg.norm(c2 - bgc) < 0.7 * dcol:
                    keep &= ~reg
                    if DEBUG: print("  drop gap", int(ps[k]), xs_.mean(), ys_.mean())
            keep = ndi.binary_fill_holes(keep)
            keep = cv2.morphologyEx(keep.astype(np.uint8), cv2.MORPH_OPEN, disk(0.06 * hw)).astype(bool)
            kl, kn = ndi.label(keep)
            if kn: keep = kl == 1 + int(np.argmax(ndi.sum(keep, kl, range(1, kn + 1))))
            if DEBUG: print("  torso refine", int(tor.sum()), int(keep.sum()))
            if keep.sum() > 0.5 * tor.sum() * 0.6: tor = keep
    if not torso_ok:
        vis.update(torso=False, neck=False, hip=False); conf.update(torso=0.0, neck=0.0, hip=0.0)
        out.update(neck=[cx, cy + r], hip=[cx, cy + r], tilt=0.0, torso_len=0.0, torso_wid=0.0)
        return out
    ty, tx = np.nonzero(tor); pc = np.c_[tx, ty].astype(float); mu = pc.mean(0)
    ev, evec = np.linalg.eigh(np.cov((pc - mu).T))
    dh = mu - np.array([cx, cy]); dh = dh / (np.hypot(*dh) + 1e-9)
    # the bean's long axis is the eigenvector nearest the head->torso direction (a squat / head-cut bean is wider than tall)
    k = int(np.argmax(np.abs(evec.T @ dh))); ax = evec[:, k] * (1 if evec[:, k] @ dh > 0 else -1)
    if ev[1] < 1.15 * ev[0]: ax = dh            # nearly round blob: axis undefined -> head->centroid direction
    hc = np.array([cx, cy])
    for it_ in range(4):
        # axis = line neck -> hip (torso top centre -> bottom centre), refined from the PCA / head direction start
        perp = np.array([ax[1], -ax[0]])
        if perp[0] > 0: perp = -perp               # perp points screen-LEFT
        proj = (pc - mu) @ ax; wv = (pc - mu) @ perp
        t1 = np.percentile(proj, 99.7)
        band = proj > t1 - 0.06 * hw
        bot_c = pc[band].mean(0)
        anchor = mu + perp * ((bot_c - mu) @ perp)  # axis passes through the bottom-band centre
        dq = anchor - hc; bq = dq @ ax; cq = dq @ dq - r * r; disc = bq * bq - cq
        if disc > 0: neck = anchor + ax * (-bq + np.sqrt(disc))
        else: neck = anchor + ax * (proj.min())
        hip = anchor + ax * t1
        nd = hip - neck; nd = nd / (np.hypot(*nd) + 1e-9)
        if it_ < 3: ax = 0.5 * ax + 0.5 * nd; ax /= np.hypot(*ax)
    t0 = (neck - mu) @ ax
    bins = np.arange(t0, t1 + 2.0, 2.0); idx = np.digitize(proj, bins)
    widths = np.array([np.ptp(wv[idx == k]) if (idx == k).sum() > 2 else 0 for k in range(1, len(bins))])
    wmax = np.percentile(widths, 90) if len(widths) else 0
    tilt = float(np.degrees(np.arctan2(ax[0], ax[1])))
    # visibility of the bean bottom
    w_near = np.ptp(wv[(proj > t1 - 0.05 * hw) & (proj < t1 - 0.03 * hw)]) if ((proj > t1 - 0.05 * hw) & (proj < t1 - 0.03 * hw)).sum() > 2 else 0
    taper = w_near / max(1, wmax)
    on_edge = (pc[band][:, 1] >= H - 3).any() or (pc[band][:, 0] <= 2).any() or (pc[band][:, 0] >= W - 3).any()
    # straight occluder cut: bottom contour points of the mask in the band lie on a line wider than the bean tip
    hip_vis = (taper < 0.72) and not on_edge
    vis.update(torso=True, neck=bool(disc > 0 or True), hip=bool(hip_vis))
    tlen = float(t1 - t0); twid = float(np.percentile(wv, 99) - np.percentile(wv, 1))
    conf['torso'] = float(np.clip(tor.sum() / (0.6 * hw * hw), 0, 1) * (0.6 if (tor & ((yy >= H - 3) | (xx <= 2) | (xx >= W - 3))).any() else 1.0))
    conf['neck'] = float(conf['head'] * (1.0 if disc > 0 else 0.4))
    conf['hip'] = float(np.clip((0.8 - taper) / 0.4, 0, 1)) if hip_vis else 0.0
    out.update(neck=[float(neck[0]), float(neck[1])], hip=[float(hip[0]), float(hip[1])], tilt=tilt, torso_len=tlen, torso_wid=twid,
               torso=dict(mu=mu.tolist(), ax=ax.tolist(), t0=float(t0), t1=float(t1), taper=float(taper), on_edge=bool(on_edge)))

    # ---- limbs
    ow = max(2, int(round(0.05 * hw)))
    kk = max(9, int(0.22 * hw) | 1)
    bh = cv2.morphologyEx(g, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (kk, kk)))
    bodyd = cv2.dilate(body.astype(np.uint8), disk(1)).astype(bool)
    thin = m & ~bodyd & ~cv2.dilate(hdisk.astype(np.uint8), disk(0.04 * hw)).astype(bool)
    thin = cv2.morphologyEx(thin.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)).astype(bool)
    # character ink level from the thin mask parts (darkest third)
    tv = g[thin]
    ink_lvl = float(np.percentile(tv, 30)) if tv.size > 30 else 50.0
    inner = cv2.erode(tor.astype(np.uint8), disk(ow + 1)).astype(bool)
    Lc = lab[..., 0].astype(np.int16); chroma = np.hypot(lab[..., 1].astype(np.float32) - 128, lab[..., 2].astype(np.float32) - 128)
    inkcol = ((Lc < 72) & (chroma < 28)) | (Lc < 36)          # near-black, low chroma (coat colours are saturated)
    dark_in = inner & inkcol & (bh > 18)
    dark_in = cv2.morphologyEx(dark_in.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)).astype(bool)
    # drop blobs (buttons, badges) and short dashes inside the bean
    dl, dn = ndi.label(dark_in)
    if dn:
        objs = ndi.find_objects(dl)
        keep = np.zeros(dn + 1, bool)
        for k, sl in enumerate(objs):
            ext = max(sl[0].stop - sl[0].start, sl[1].stop - sl[1].start)
            area = (dl[sl] == k + 1).sum()
            keep[k + 1] = ext > 0.14 * hw and area < 0.12 * ext * ext + 3 * ext * ow
        dark_in = keep[dl]
        # pieces of the bean's own outline (SAM mask wider than the ink line): mostly hugging the torso boundary -> drop
        dbd = ndi.distance_transform_edt(tor)
        dl, dn = ndi.label(dark_in)
        if dn:
            frac = ndi.mean(dbd < 0.12 * hw + ow, dl, range(1, dn + 1))
            dark_in = (np.r_[False, np.asarray(frac) < 0.7])[dl]
    # ink outside the mask touching the torso outline (far arm dropped by SAM): thin, dark-ish, short
    roi = np.zeros_like(m)
    y0, y1 = int(max(0, ty.min() - 1.5 * hw)), int(min(H, ty.max() + 1.0 * hw)); x0, x1 = int(max(0, tx.min() - 2.6 * hw)), int(min(W, tx.max() + 2.6 * hw))
    roi[y0:y1, x0:x1] = True
    out_ink = roi & ~cv2.dilate(m.astype(np.uint8), disk(1)).astype(bool) & (bh > 40) & (g < max(120, ink_lvl + 70)) & (chroma < 28)
    out_ink = cv2.morphologyEx(out_ink.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)).astype(bool)
    if out_ink.any():
        dt_o = cv2.distanceTransform(out_ink.astype(np.uint8), cv2.DIST_L2, 3)
        ol, on = ndi.label(out_ink)
        torso_ring = cv2.dilate(tor.astype(np.uint8), disk(ow + 3)).astype(bool) & ~cv2.erode(tor.astype(np.uint8), disk(1)).astype(bool)
        shoulder_zone = torso_ring & (((np.c_[xx.ravel(), yy.ravel()] - mu) @ ax).reshape(H, W) < t0 + 0.65 * (t1 - t0))
        keep = np.zeros(on + 1, bool)
        for k, sl in enumerate(ndi.find_objects(ol)):
            comp = ol[sl] == k + 1
            ext = max(sl[0].stop - sl[0].start, sl[1].stop - sl[1].start)
            touch = (shoulder_zone[sl] & cv2.dilate(comp.astype(np.uint8), disk(2)).astype(bool)).any()
            thick = np.percentile(dt_o[sl][comp], 90)
            keep[k + 1] = touch and 0.25 * hw < ext < 1.7 * hw and thick < 0.07 * hw + 1.5 and comp.sum() < 0.12 * hw * ext + 50
        out_ink = keep[ol]
    # inside thin mask parts keep the ink strokes themselves (SAM often fills the gap between two legs / arm and body)
    thin_ink = thin & ((g < max(110, ink_lvl + 60)) | (bh > 35))
    thin_ink = cv2.morphologyEx(thin_ink.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)).astype(bool) & thin
    if thin_ink.sum() > 0.5 * thin.sum() * 0.3: thin = thin_ink
    limbm = thin | dark_in | out_ink
    ring = cv2.dilate(tor.astype(np.uint8), disk(ow + 2)).astype(bool) & ~inner     # the bean outline band
    bridge = ring & cv2.dilate(limbm.astype(np.uint8), disk(2)).astype(bool) & (m | out_ink)
    dom = limbm | bridge
    dom = cv2.morphologyEx(dom.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)).astype(bool) & ~hdisk
    sk = skeletonize(dom)
    # join stroke pieces across the bean outline band: an outside piece ending at the band + an ink piece inside the bean
    # (the arm crosses the outline; the outline itself is never added, so nothing can run along it)
    if dark_in.any():
        nb0 = ndi.convolve(sk.astype(np.uint8), np.ones((3, 3), np.uint8), mode='constant') - 1
        skl, skn = ndi.label(sk, np.ones((3, 3)))
        ins = np.argwhere(sk & dark_in)
        inkish = inkcol | (g < 80)
        if len(ins):
            for e in np.argwhere(sk & (nb0 == 1) & cv2.dilate(ring.astype(np.uint8), disk(ow)).astype(bool) & ~dark_in):
                d = np.hypot(*(ins - e).T); d[skl[ins[:, 0], ins[:, 1]] == skl[tuple(e)]] = 1e9
                k = int(np.argmin(d))
                if d[k] > 2.2 * ow + 6: continue
                q = ins[k]; n = int(d[k]) + 2
                ly = np.linspace(e[0], q[0], n).round().astype(int); lx = np.linspace(e[1], q[1], n).round().astype(int)
                if inkish[ly, lx].mean() < 0.6: continue
                ln = np.zeros(sk.shape, np.uint8); cv2.line(ln, (int(e[1]), int(e[0])), (int(q[1]), int(q[0])), 1, max(3, ow))
                dom = dom | ln.astype(bool)
        # small holes (joins, mitten rings) would make skeleton loops
        holes = ndi.binary_fill_holes(dom) & ~dom; hl_, hn_ = ndi.label(holes)
        if hn_:
            hs_ = ndi.sum(holes, hl_, range(1, hn_ + 1)); dom = dom | (np.r_[False, np.asarray(hs_) < (0.12 * hw) ** 2])[hl_]
        sk = skeletonize(dom)
    nbc = ndi.convolve(sk.astype(np.uint8), np.ones((3, 3), np.uint8), mode='constant') - 1
    ends = [tuple(p) for p in np.argwhere(sk & (nbc == 1))]
    dark = ((g < max(90, ink_lvl + 50)) & (chroma < 30)) | dark_in
    ks = max(5, int(0.1 * hw) | 1)
    resp_s = cv2.morphologyEx(lab[..., 0], cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (ks, ks))).astype(np.float32)
    resp_s = cv2.GaussianBlur(resp_s, (3, 3), 0)
    dbd_t = ndi.distance_transform_edt(tor); tor_e2 = dbd_t > 2
    side_bd = ndi.distance_transform_edt(~(~tor & ~cv2.dilate(hdisk.astype(np.uint8), disk(0.1 * hw)).astype(bool)))   # distance to the bean's side/bottom outline
    dtk = cv2.distanceTransform((dark | thin).astype(np.uint8), cv2.DIST_L2, 3)
    tproj = lambda P: ((np.asarray(P, float) - mu) @ ax - t0) / max(1.0, t1 - t0)
    tor_d = cv2.dilate(tor.astype(np.uint8), disk(ow + 2)).astype(bool)
    look = max(4, int(0.08 * hw)); maxlen = int(3.0 * hw)
    cands = []
    for e in ends:
        path = trace(sk, e, maxlen, look)
        if len(path) < 0.25 * hw: continue
        P = np.array([(q[1], q[0]) for q in path], float)        # end -> attach, (x,y)
        inT = np.array([tor_d[q] for q in path])
        cands.append(dict(P=P, inT=inT, e=e, start_in=bool(tor_d[e])))
    # each stroke is found from both ends; keep orientation: free end (hand/foot) outside or far from the shoulder zone
    limbs = []; used = np.zeros((H, W), bool)
    cands.sort(key=lambda c: -plen(c['P']))
    for c in cands:
        P = c['P']
        if not c['inT'].any(): continue                 # never reaches the torso: prop / hat / background
        k_in = int(np.argmax(c['inT']))                 # first point on/inside the torso outline (from the free end)
        Pf = P[::-1]                                    # attach -> free end
        a_pt = Pf[0]; e_pt = Pf[-1]
        if c['start_in'] and c['inT'][:max(2, len(P) // 4)].all():
            continue                                    # starts inside the bean: handled from its outside end (or a bean-only arm below)
        ip = np.round(P).astype(int)
        ov = used[ip[:, 1], ip[:, 0]].mean()
        if ov > 0.5: continue
        L = plen(P)
        if L < 0.3 * hw: continue
        fa, fe = tproj(a_pt), tproj(e_pt)
        side = float((a_pt - mu) @ perp)
        if fa > 0.7 and (e_pt - mu) @ ax > t1 - 0.1 * hw: kind = 'leg'
        elif fa < 0.8: kind = 'arm'
        else: kind = 'other'
        inkf = float(np.mean([dark[int(q[1]), int(q[0])] or thin[int(q[1]), int(q[0])] for q in P]))
        src = 'out' if out_ink[ip[:, 1], ip[:, 0]].mean() > 0.3 else ('bean' if dark_in[ip[:, 1], ip[:, 0]].mean() > 0.5 else 'mask')
        ext = 0.0
        if kind == 'arm' and dbd_t[int(a_pt[1]), int(a_pt[0])] < ow + 4 and len(Pf) > 6:
            # attach on the outline: the arm may continue over the bean as a low-contrast stroke (shadowed coat)
            dvec = Pf[0] - Pf[min(len(Pf) - 1, max(3, int(0.08 * hw)))]
            stp = max(2.0, 0.03 * hw)
            pts, mv = ridge_follow(resp_s, tor_e2 & (side_bd > ow + 3), Pf[0].copy(), dvec, stp, int(0.9 * hw / stp), 9.0, tor_e2, int(0.3 * hw / stp))
            dmax = max([side_bd[int(q[1]), int(q[0])] for q in pts] or [0])
            if len(pts) * stp > 0.12 * hw and mv > 12 and dmax > ow + 5 and tproj(pts[-1]) < min(0.5, fa):
                Pf = np.vstack([np.array(pts[::-1]), Pf]); a_pt = Pf[0]; fa = tproj(a_pt); side = float((a_pt - mu) @ perp)
                ext = len(pts) * max(2.0, 0.03 * hw) / hw
        R = resample(Pf, 25)
        hand, hr = blob_centre(dark | thin, e_pt, 0.12 * hw)
        mid = ip[len(ip) // 4: 3 * len(ip) // 4] if len(ip) > 8 else ip
        sw = float(np.median(dtk[mid[:, 1], mid[:, 0]])) if len(mid) else 1.0       # stroke half-width
        ball = max(1.25 * sw, 0.025 * hw) < hr < 0.11 * hw
        if src == 'out':
            if not ball or kind != 'arm' or fa < 0.08 or fa > 0.65: continue
            # a mitten is a free blob: little other ink around it (background line ends are not)
            rr_ = np.hypot(xx - hand[0], yy - hand[1]); ann = (rr_ > 1.8 * hr) & (rr_ < 3.5 * hr)
            if (dark & ann).sum() / max(1, ann.sum()) > 0.2: continue      # stroke outside the mask must end in a mitten
        if hr < 0.035 * hw or np.hypot(*(hand - e_pt)) > 0.12 * hw: hand = e_pt
        kp = {}
        if kind == 'leg':
            ia, sh = bend_point(R, 0.62, 1.0); ia = ia if sh > 0.12 else 24
            ik, kb = bend_point(R, 0.0, ia / 24.0)
            kp = dict(root=R[0], mid=R[ik], ankle=R[ia], end=R[-1])
        else:
            ie, eb = bend_point(R, 0.0, 1.0)
            if eb < 0.06: ie = 12
            kp = dict(root=R[0], mid=R[ie], end=hand)
        ln = L / hw
        cf = inkf * (1.0 if ((0.3 if kind == 'arm' else 0.18) < ln < 1.8) else 0.4) * (0.6 if src == 'out' else 1.0) * (1.0 if kind != 'other' else 0.3)
        if kind == 'arm' and not ball: cf *= 0.8
        for q in ip: used[max(0, q[1] - 2):q[1] + 3, max(0, q[0] - 2):q[0] + 3] = True
        limbs.append(dict(kind=kind, poly=R.tolist(), length=float(L), attach_frac=float(fa), side=side, src=src, conf=float(np.clip(cf * (0.85 if ext > 0 else 1.0), 0, 1)), ball=bool(ball), ext=ext, stroke_hw=sw,
                          hand_r=float(hr), kp={k: np.asarray(v, float).tolist() for k, v in kp.items()}))
    # bean-only arms: dark stroke drawn over the torso, both ends inside: shoulder = end nearest the outline in the upper
    # part, the other end must carry a hand blob
    if dark_in.any():
        d_e = ndi.distance_transform_edt(tor)
        for c in cands:
            if not (c['start_in'] and c['inT'].all()): continue
            P = c['P']; ip = np.round(P).astype(int)
            if used[ip[:, 1], ip[:, 0]].mean() > 0.3 or plen(P) < 0.3 * hw: continue
            A, B = P[-1], P[0]
            sa = d_e[int(A[1]), int(A[0])] + 0.5 * hw * max(0, tproj(A)); sb = d_e[int(B[1]), int(B[0])] + 0.5 * hw * max(0, tproj(B))
            if sb < sa: P = P[::-1]; A, B = B, A
            if tproj(A) > 0.6 or d_e[int(A[1]), int(A[0])] > 0.15 * hw: continue
            hand, hr = blob_centre(dark, B, 0.12 * hw)
            if hr < 0.035 * hw: continue
            R = resample(P[::-1], 25); ie, eb = bend_point(R, 0.0, 1.0)
            if eb < 0.06: ie = 12
            for q in ip: used[max(0, q[1] - 2):q[1] + 3, max(0, q[0] - 2):q[0] + 3] = True
            limbs.append(dict(kind='arm', poly=R.tolist(), length=plen(P), attach_frac=float(tproj(A)), side=float((A - mu) @ perp), src='bean',
                              conf=0.5, hand_r=hr, kp=dict(root=R[0].tolist(), mid=R[ie].tolist(), end=hand.tolist())))
    arms = sorted([l for l in limbs if l['kind'] == 'arm'], key=lambda l: -l['conf'] * l['length'])
    legs = sorted([l for l in limbs if l['kind'] == 'leg'], key=lambda l: -l['conf'] * l['length'])

    def distinct(ls, tol=0.2):
        keep = []
        for l in ls:
            if all(np.hypot(*(np.array(l['kp']['end']) - k['kp']['end'])) > tol * hw for k in keep): keep.append(l)
        return keep[:2]
    arms, legs = distinct(arms), distinct(legs, 0.07)
    for l in arms: l['sside'] = 'sL' if l['side'] > 0 else 'sR'
    for l in legs: l['sside'] = 'sL' if float(np.mean((np.array(l['poly']) - mu) @ perp)) > 0 else 'sR'
    if len(legs) == 2 and legs[0]['sside'] == legs[1]['sside']:
        a0, a1 = [float(np.mean((np.array(l['poly']) - mu) @ perp)) for l in legs]
        legs[0]['sside'], legs[1]['sside'] = ('sL', 'sR') if a0 > a1 else ('sR', 'sL')
    if len(arms) == 2 and arms[0]['sside'] == arms[1]['sside']:
        a0, a1 = arms[0]['side'], arms[1]['side']
        arms[0]['sside'], arms[1]['sside'] = ('sL', 'sR') if a0 > a1 else ('sR', 'sL')
    out['limbs'] = legs + arms
    out['extra'] = [l for l in limbs if l['kind'] == 'other']
    out['arms'] = [dict(side=l['sside'], shoulder=l['kp']['root'], elbow=l['kp']['mid'], hand=l['kp']['end'], poly=l['poly'], conf=l['conf'], src=l['src']) for l in arms]
    out['legs'] = [dict(side=l['sside'], hip=l['kp']['root'], knee=l['kp']['mid'], ankle=l['kp']['ankle'], toe=l['kp']['end'], poly=l['poly'], conf=l['conf'], src=l['src']) for l in legs]
    if len(legs) == 2: out['hip_legs'] = ((np.array(legs[0]['kp']['root']) + legs[1]['kp']['root']) / 2).tolist()
    if legs and not vis['hip']:
        # legs hanging from the bean bottom prove the bottom is visible
        if any(abs(tproj(l['kp']['root']) - 1) < 0.15 for l in legs): vis['hip'] = True; conf['hip'] = max(conf['hip'], 0.5)
    conf['armL'] = max([l['conf'] for l in arms if l['sside'] == 'sL'] or [0.0]); conf['armR'] = max([l['conf'] for l in arms if l['sside'] == 'sR'] or [0.0])
    conf['legL'] = max([l['conf'] for l in legs if l['sside'] == 'sL'] or [0.0]); conf['legR'] = max([l['conf'] for l in legs if l['sside'] == 'sR'] or [0.0])
    out['ink'] = ink_lvl
    if want_dbg: out['_dbg'] = dict(sk=sk, thin=thin, dark_in=dark_in, out_ink=out_ink, tor=tor)
    return out


COL = {'sL': (255, 128, 0), 'sR': (255, 0, 200), 'legL': (0, 0, 255), 'legR': (0, 200, 0)}


def draw(img, r, thick=2):
    o = img.copy()
    if not r.get('ok'): return o
    h = r['head']; cv2.circle(o, (int(round(h['cx'])), int(round(h['cy']))), int(round(h.get('r', h['a'] / 2))), (0, 255, 255), thick)
    cv2.drawMarker(o, (int(h['cx']), int(h['cy'])), (0, 255, 255), cv2.MARKER_CROSS, 12, thick)
    vis = r.get('vis', {})
    cv2.circle(o, tuple(map(int, r['neck'])), 5, (255, 255, 0), -1)
    if vis.get('hip', True):
        cv2.line(o, tuple(map(int, r['neck'])), tuple(map(int, r['hip'])), (255, 0, 255), thick)
        cv2.circle(o, tuple(map(int, r['hip'])), 6, (255, 0, 255), -1)
    else:
        cv2.line(o, tuple(map(int, r['neck'])), tuple(map(int, r['hip'])), (120, 120, 120), 1)
    for L in r['limbs']:
        P = np.array(L['poly'], np.int32)
        c = COL[L.get('sside', 'sL')] if L['kind'] == 'arm' else COL['legL' if L.get('sside') == 'sL' else 'legR']
        if L.get('id'): c = {'armA': (255, 128, 0), 'armB': (255, 0, 200), 'legA': (0, 0, 255), 'legB': (0, 200, 0)}.get(L['id'], c)
        cv2.polylines(o, [P], False, c, thick)
        for k, v in L['kp'].items():
            cv2.circle(o, tuple(map(int, v)), 6 if k in ('root', 'end') else 5, c, -1); cv2.circle(o, tuple(map(int, v)), 6, (0, 0, 0), 1)
    for L in r.get('extra', []):
        cv2.polylines(o, [np.array(L['poly'], np.int32)], False, (128, 128, 128), 1)
    return o
