#!/usr/bin/env python3
"""charA2.py - Method A2: a second pixel principle for the same character fields.

Differences from A (charA.py):
  head width / height : 1-D luma PROFILE scans along rows and columns through the head (half-max
                        crossings, interior dark features bridged), no mask segmentation.
  outline             : Euclidean DISTANCE TRANSFORM of (ink OR fill) evaluated on the fill boundary
                        (local stroke width = distance from the fill edge to the first non-ink pixel),
                        median per half; no 1-D ring scans.
  torso               : vertical + horizontal colour PROFILES through the body centre (runs of the
                        torso colour, gaps < 0.08 H bridged), no blob segmentation.
  legs / arms         : MEDIAL AXIS (skimage.medial_axis) of a luma-only ink mask; thickness =
                        area / skeleton length; sole = lowest medial-axis point + its radius;
                        limb class from the TURNING-ANGLE profile of the skeleton.
  hand                : equivalent diameter of the hand blob; foot: long side of the min-area
                        rectangle of the leg's bottom 0.15 H.
  eyes                : row and column dark-run profiles inside the head.
"""
import math
import numpy as np
import cv2
from scipy import ndimage as ndi
from skimage.morphology import medial_axis
from charA import luma, lab, _longest_path

W, H = 1080, 1920


def runs(b):
    d = np.diff(np.r_[0, b.astype(int), 0])
    return np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]


def prof_extent(p, c, mid, Lf, maxbridge, lim=None):
    """from index c walk both ways while p >= mid; dark runs shorter than maxbridge followed by fill-level
    luma are bridged (eyes, mouth). Returns sub-pixel (left, right) crossings or None."""
    n = len(p)
    if p[c] < mid:
        return None
    def walk(step):
        i = c
        while True:
            j = i + step
            if j < 0 or j >= n:
                return None
            if p[j] >= mid:
                i = j; continue
            # dark sample: look ahead for a return to fill level within maxbridge
            k = j; cnt = 0
            while 0 <= k < n and p[k] < mid and cnt <= maxbridge:
                k += step; cnt += 1
            if 0 <= k < n and cnt <= maxbridge and abs(p[k] - Lf) < 18 and (lim is None or lim[0] <= k <= lim[1]) and \
                    all(0 <= k + step * q < n and abs(p[k + step * q] - Lf) < 18 for q in range(1, 4)):
                i = k; continue
            a_, b_ = p[i], p[j]
            return i + step * (a_ - mid) / (a_ - b_ + 1e-6)
    l = walk(-1); r = walk(1)
    if l is None or r is None:
        return None
    return l, r


def head_profiles(img, L, box):
    x0, y0, x1, y1 = [int(v) for v in box]
    bw, bh = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    cen = L[y0 + bh // 4:y1 - bh // 4, x0 + bw // 4:x1 - bw // 4]
    Lf = float(np.percentile(cen, 75))
    X0, X1 = max(0, x0 - bw // 3), min(W, x1 + bw // 3)
    Y0, Y1 = max(0, y0 - bh // 3), min(H, y1 + bh // 3)
    Ld = float(np.percentile(L[Y0:Y1, X0:X1], 3))
    mid = 0.5 * (Lf + Ld)
    mb = int(0.22 * bw)
    best = None
    for y in range(y0 + bh // 5, y1 - bh // 5, 2):
        p = L[y, X0:X1]
        # start from the brightest-fill sample nearest to the centre
        c = cx - X0
        if p[c] < mid:
            cand = np.nonzero(np.abs(p - Lf) < 15)[0]
            if cand.size == 0:
                continue
            c = int(cand[np.argmin(np.abs(cand - c))])
        e = prof_extent(p, c, mid, Lf, mb, (x0 - 0.05 * bw - X0, x1 + 0.05 * bw - X0))
        if e is None:
            continue
        w = e[1] - e[0]
        if best is None or w > best[0]:
            best = (w, y, e[0] + X0, e[1] + X0)
    if best is None:
        return None
    Hw, yrow, xl, xr = best
    ccx = int(round(0.5 * (xl + xr)))
    hb = None; tops = []; bots = []
    mbv = int(0.3 * bh)
    for x in range(int(ccx - 0.2 * Hw), int(ccx + 0.2 * Hw) + 1, 3):
        p = L[Y0:Y1, x]
        c = yrow - Y0
        e = prof_extent(p, c, mid, Lf, mbv, (y0 - 0.05 * bh - Y0, y1 + 0.05 * bh - Y0))
        if e is None:
            continue
        tops.append(e[0] + Y0); bots.append(e[1] + Y0)
    if not tops:
        return None
    top, bot = float(np.median(tops)), float(np.max(bots))
    return dict(H=Hw, row=yrow, xl=xl, xr=xr, cx=0.5 * (xl + xr), top=top, bot=bot, height=bot - top, Lf=Lf, Ld=Ld, mid=mid)


def fill_flood(L, hp):
    """fill region = luma >= mid connected to the widest-row centre, eyes filled"""
    m = (L >= hp['mid']).astype(np.uint8)
    y = int(hp['row']); x = int(round(hp['cx']))
    X0, X1 = int(max(0, hp['xl'] - 0.3 * hp['H'])), int(min(W, hp['xr'] + 0.3 * hp['H']))
    Y0, Y1 = int(max(0, hp['top'] - 0.3 * hp['H'])), int(min(H, hp['bot'] + 0.3 * hp['H']))
    sub = m[Y0:Y1, X0:X1].copy()
    lab_, n = ndi.label(sub)
    k = lab_[y - Y0, x - X0]
    if k == 0:
        return None
    f = ndi.binary_fill_holes(lab_ == k)
    # cut what leaks outside the profile box (fill touching a light background through a gap)
    box = np.zeros_like(f); box[int(hp['top'] - Y0) - 2:int(hp['bot'] - Y0) + 3, int(hp['xl'] - X0) - 2:int(hp['xr'] - X0) + 3] = True
    f &= box
    full = np.zeros((H, W), bool); full[Y0:Y1, X0:X1] = f
    return full


def outline_edt(L, fill, hp, cap=None):
    Hp = hp['H']
    X0, X1 = int(max(0, hp['xl'] - 0.3 * Hp)), int(min(W, hp['xr'] + 0.3 * Hp))
    Y0, Y1 = int(max(0, hp['top'] - 0.3 * Hp)), int(min(H, hp['bot'] + 0.3 * Hp))
    sub = L[Y0:Y1, X0:X1]; f = fill[Y0:Y1, X0:X1]
    band = cv2.dilate(f.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(0.12 * Hp) * 2 + 1,) * 2)).astype(bool) & ~f
    if band.sum() < 20:
        return None
    plateau = float(np.percentile(sub[band], 5))
    # local threshold: half way between the plateau and the light side (median of band pixels above the
    # band median = far side / background level, but never above the fill level)
    bv = sub[band]
    light = float(np.median(bv[bv > np.median(bv)]))
    ref = min(hp['Lf'], light)
    thr = 0.5 * (plateau + ref)
    ink = (sub < thr) & ~f
    # upsample x4 so the EDT is sub-pixel
    S = 4
    im = (ink | f).astype(np.uint8)
    imu = cv2.resize(im, None, fx=S, fy=S, interpolation=cv2.INTER_NEAREST)
    # bilinear upsample of luma to place the edge sub-pixel
    Lu = cv2.resize(sub, None, fx=S, fy=S, interpolation=cv2.INTER_LINEAR)
    fu0 = cv2.resize(f.astype(np.uint8), None, fx=S, fy=S, interpolation=cv2.INTER_NEAREST)
    # sub-pixel fill = bilinear luma >= mid inside the (slightly grown) flood fill, holes filled
    fu = (Lu >= hp['mid']) & cv2.dilate(fu0, np.ones((2 * S + 1, 2 * S + 1), np.uint8)).astype(bool)
    fu = ndi.binary_fill_holes(fu | cv2.erode(fu0, np.ones((2 * S + 1, 2 * S + 1), np.uint8)).astype(bool))
    # inner edge of the line = fill half-max (mid); outer edge = half-max between plateau and the light side
    near = cv2.dilate(fu.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * S + 1, 2 * S + 1))).astype(bool)
    inku = ((Lu < thr) | (near & (Lu < hp['mid']))) & ~fu
    dt = cv2.distanceTransform((inku | fu).astype(np.uint8), cv2.DIST_L2, 5)
    # fill boundary pixels (upsampled)
    edge = fu & ~cv2.erode(fu.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
    ys, xs = np.nonzero(edge)
    cy, cx = (hp['top'] + hp['bot']) / 2 - Y0, hp['cx'] - X0
    ang = np.degrees(np.arctan2(ys / S - cy, xs / S - cx))
    keep = ~((ang > 50) & (ang < 130))  # chin sector (pointing down) skipped
    # the outward ink must touch the boundary: the neighbour outside must be ink
    w = dt[ys, xs] / S
    ok = keep & (w > 0.6) & (w < 0.12 * Hp)
    if cap is not None:
        cs = cap[Y0:Y1, X0:X1]
        ok &= ~cs[np.clip(ys // S, 0, cs.shape[0] - 1), np.clip(xs // S, 0, cs.shape[1] - 1)]
    left = w[ok & (xs / S < cx)]; right = w[ok & (xs / S >= cx)]
    res = dict(left_px=float(np.median(left)) if left.size > 20 else None,
               right_px=float(np.median(right)) if right.size > 20 else None, thr=thr, plateau=plateau)
    v = [x for x in (res['left_px'], res['right_px']) if x is not None]
    if len(v) == 2:
        res['lit_px'], res['shaded_px'] = min(v), max(v)
    else:
        res['lit_px'] = res['shaded_px'] = None
    return res


def eyes_profile(L, fill, hp):
    Hp = hp['H']
    rowsel = range(int(hp['top'] + 0.15 * hp['height']), int(hp['top'] + 0.75 * hp['height']), 1)
    best = None
    for y in rowsel:
        fr = fill[y]
        xs = np.nonzero(fr)[0]
        if xs.size < 5:
            continue
        a, b = xs.min(), xs.max()
        seg = (L[y, a:b + 1] < 0.5 * hp['Lf'])
        st, en = runs(seg)
        # interior runs only (not touching the fill extent)
        cand = [(s + a, e + a) for s, e in zip(st, en) if s > 2 and e < len(seg) - 2 and (e - s) >= 2 and (e - s) < 0.35 * Hp]
        for i in range(len(cand)):
            for j in range(i + 1, len(cand)):
                (s1, e1), (s2, e2) = cand[i], cand[j]
                sep = (s2 + e2) / 2 - (s1 + e1) / 2
                if not (0.1 * Hp <= sep <= 0.6 * Hp):
                    continue
                w1, w2 = e1 - s1, e2 - s2
                if max(w1, w2) > 2.5 * min(w1, w2):
                    continue
                sc = w1 + w2
                if best is None or sc > best[0]:
                    best = (sc, y, (s1 + e1) / 2, (s2 + e2) / 2, 0.5 * (w1 + w2))
    if best is None:
        return dict(eye_size_pct_H=None, eye_spacing_pct_H=None, eye_shape=None)
    _, y, c1, c2, ew = best
    hs = []
    for c in (c1, c2):
        col = L[:, int(round(c))] < 0.5 * hp['Lf']
        if not col[y]:
            continue
        a = y
        while a > 0 and col[a - 1]:
            a -= 1
        b = y
        while b < H - 1 and col[b + 1]:
            b += 1
        hs.append(b - a + 1)
    if not hs:
        return dict(eye_size_pct_H=None, eye_spacing_pct_H=None, eye_shape=None)
    eh = float(np.mean(hs))
    asp = eh / max(1.0, ew)
    shape = 'tall oval' if asp > 1.3 else ('wide oval' if asp < 0.77 else 'round')
    return dict(eye_size_pct_H=round(100 * eh / Hp, 2), eye_spacing_pct_H=round(100 * (c2 - c1) / Hp, 2), eye_shape=shape)


def torso_profiles(img, L, hp):
    Hp = hp['H']; cx = int(round(hp['cx'])); yb = int(round(hp['bot']))
    lb = lab(img)
    y_s = int(yb + 0.25 * Hp)
    if y_s >= H - 2:
        return None
    patch = lb[y_s - 3:y_s + 4, cx - 3:cx + 4].reshape(-1, 3)
    col = np.median(patch, 0)
    gap = int(0.08 * Hp)
    # vertical profile down the centre column (and +-0.1 H; the deepest of the three)
    bots = []
    for dx in (-int(0.1 * Hp), 0, int(0.1 * Hp)):
        x = cx + dx
        if not (0 <= x < W):
            continue
        d = np.linalg.norm(lb[yb:min(H, yb + int(2.6 * Hp)), x] - col, axis=1) < 22
        if not d[int(0.25 * Hp)]:
            continue
        i = int(0.25 * Hp); last = i
        while i < len(d) - 1:
            i += 1
            if d[i]:
                last = i
            elif i - last > gap:
                break
        if last >= len(d) - 2:
            return dict(leak=True)
        bots.append(yb + last)
    if not bots:
        return None
    tb = max(bots)
    # horizontal profiles (gaps < 0.06 H bridged)
    wmax = 0; tmask = np.zeros((H, W), bool)
    g2 = int(0.06 * Hp)
    X0, X1 = int(max(0, cx - 1.5 * Hp)), int(min(W, cx + 1.5 * Hp))
    for y in range(int(yb + 0.03 * Hp), tb + 1, 2):
        d = np.linalg.norm(lb[y, X0:X1] - col, axis=1) < 22
        c = cx - X0
        if not d[max(0, c - 3):c + 4].any():
            continue
        l = c; r = c; lastl = c; lastr = c
        while l > 0 and lastl - l <= g2:
            l -= 1
            if d[l]:
                lastl = l
        while r < len(d) - 1 and r - lastr <= g2:
            r += 1
            if d[r]:
                lastr = r
        if lastl <= 0 or lastr >= len(d) - 1:
            continue
        wmax = max(wmax, lastr - lastl + 1)
        tmask[y:y + 2, X0 + lastl:X0 + lastr + 1] = True
    return dict(bot=tb, h=tb - yb, width=wmax, mask=tmask, leak=False, color=col)


def turning_class(path):
    if path is None or len(path) < 15:
        return None
    k = int(0.15 * len(path)) + 2
    p = path[k:len(path) - k]
    if len(p) < 10:
        return None
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
    Lp = s[-1]
    n = 11
    u = np.linspace(0, Lp, n)
    xy = np.c_[np.interp(u, s, p[:, 0]), np.interp(u, s, p[:, 1])]
    hd = np.unwrap(np.arctan2(np.diff(xy[:, 1]), np.diff(xy[:, 0])))
    dth = np.degrees(np.diff(hd))
    tot = abs(dth.sum())
    absum = np.abs(dth).sum()
    if abs(tot) < 15 and absum < 25:
        return 'rigid card'
    # concentrated turning: largest sum over a window of 2 steps (0.2 L)
    conc = max(abs(dth[i:i + 2].sum()) for i in range(len(dth) - 1))
    if conc >= 0.7 * absum and absum >= 20:
        return 'jointed 2-segment'
    return 'curved noodle'


def limbs2(img, L, hp, tor, ink_thr, fill_lab, outline_px, cap=None, head_fill=None):
    Hp = hp['H']; cx = hp['cx']; tb = tor['bot']
    res = {}
    X0, X1 = int(max(0, cx - 1.8 * Hp)), int(min(W, cx + 1.8 * Hp))
    Y0, Y1 = int(max(0, hp['bot'])), int(min(H, hp['top'] + 4.5 * Hp))
    sub = L[Y0:Y1, X0:X1] < ink_thr
    rm = np.zeros_like(sub)
    tm = tor['mask'][Y0:Y1, X0:X1]
    r2 = int(max(4, 0.6 * (outline_px or 8) + 4))
    rm |= cv2.dilate(tm.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r2 + 1,) * 2)).astype(bool)
    if head_fill is not None:
        r1 = int(max(4, (outline_px or 8) * 1.5 + 3))
        rm |= cv2.dilate(head_fill[Y0:Y1, X0:X1].astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r1 + 1,) * 2)).astype(bool)
    lbR = lab(img[Y0:Y1, X0:X1])
    hm = (np.linalg.norm(lbR[..., 1:] - fill_lab[1:], axis=2) < 22) & (np.abs(lbR[..., 0] - fill_lab[0]) < 30)
    hm = ndi.binary_opening(hm, np.ones((3, 3), bool))
    rh = int(max(3, (outline_px or 6) * 1.3 + 3))
    hmd = cv2.dilate(hm.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * rh + 1,) * 2)).astype(bool)
    lm = sub & ~rm & ~hmd
    if cap is not None:
        lm &= ~cap[Y0:Y1, X0:X1]
    lm = ndi.binary_opening(lm, np.ones((3, 3), bool))
    near = cv2.dilate(tm.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r2 + 9,) * 2)).astype(bool)
    lab_, n = ndi.label(lm)
    ttop = np.nonzero(tm.any(1))[0].min() if tm.any() else 0
    tbl = tb - Y0
    legs, arms = [], []
    for i in range(1, n + 1):
        cm = lab_ == i
        a = cm.sum()
        if a < 0.003 * Hp * Hp:
            continue
        t = cm & near
        if not t.any():
            continue
        ty, tx = np.nonzero(t)
        ys, xs = np.nonzero(cm)
        if ty.mean() > tbl - 0.12 * (tbl - ttop) and ys.max() > tbl + 0.2 * Hp:
            legs.append(cm)
        else:
            arms.append((cm, tx.mean(), ty.mean()))

    def rfilter(m, anchor_xy):
        """keep the medial-axis points connected to the anchor whose radius is 0.5..3 x the radius near the
        anchor; rebuild the stroke as the union of their disks (drops thin background lines that merge)"""
        sk, dist = medial_axis(m, return_distance=True)
        ys, xs = np.nonzero(sk)
        if ys.size < 5:
            return m
        d0 = np.hypot(xs - anchor_xy[0], ys - anchor_xy[1])
        near_ = d0 <= np.percentile(d0, 20)
        r0 = float(np.median(dist[ys[near_], xs[near_]]))
        keep = (dist[ys, xs] >= 0.5 * r0) & (dist[ys, xs] <= 3.0 * r0)
        kk = np.zeros_like(sk); kk[ys[keep], xs[keep]] = True
        kk = cv2.dilate(kk.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & sk
        lab2, n2 = ndi.label(kk, np.ones((3, 3)))
        if n2 == 0:
            return m
        ya, xa = ys[near_], xs[near_]
        ids = [lab2[y, x] for y, x in zip(ya, xa) if lab2[y, x] > 0]
        if not ids:
            return m
        k = max(set(ids), key=ids.count)
        out = np.zeros(m.shape, np.uint8)
        for y, x in zip(*np.nonzero(lab2 == k)):
            cv2.circle(out, (int(x), int(y)), int(round(dist[y, x])), 1, -1)
        return out.astype(bool) & m

    def thick_ma(cm, ylo=None, yhi=None):
        m = cm.copy()
        if ylo is not None:
            m[:int(ylo)] = False
        if yhi is not None:
            m[int(yhi):] = False
        if m.sum() < 10:
            return None, None
        sk, dist = medial_axis(m, return_distance=True)
        path = _longest_path(sk)
        if path is None or len(path) < 6:
            return None, None
        Lp = np.sum(np.linalg.norm(np.diff(path, axis=0), axis=1))
        return float(m.sum() / max(1.0, Lp)), path
    if legs:
        legs.sort(key=lambda c: -c.sum())
        legs = legs[:1] if len(legs) == 1 else legs[:2]
        # two legs may form one component: split below the crotch
        parts = []
        for cm in legs:
            low = cm.copy(); low[:int(tbl + 0.1 * Hp)] = False
            l2, n2 = ndi.label(low)
            sz = np.bincount(l2.ravel()); sz[0] = 0
            for k in np.argsort(-sz)[:2]:
                if sz[k] > 0.002 * Hp * Hp:
                    parts.append(l2 == k)
        parts = parts[:2]
        soles, th, cls, ft = [], [], [], []
        for m in parts:
            yy0 = np.nonzero(m.any(1))[0].min(); xx0 = np.nonzero(m[yy0])[0].mean()
            m = rfilter(m, (xx0, yy0))
            sk, dist = medial_axis(m, return_distance=True)
            ys, xs = np.nonzero(sk)
            if ys.size == 0:
                continue
            j = int(ys.argmax())
            soles.append(ys[j] + dist[ys[j], xs[j]])
            yy = np.nonzero(m.any(1))[0]
            top, bot = yy.min(), yy.max()
            t_, path = thick_ma(m, top + 0.1 * (bot - top), top + 0.7 * (bot - top))
            if t_ is not None:
                th.append(t_)
            _, pfull = thick_ma(m, None, top + 0.75 * (bot - top))
            cls.append(turning_class(pfull))
            fb = m.copy(); fb[:int(bot - 0.15 * Hp)] = False
            pts = np.c_[np.nonzero(fb)[1], np.nonzero(fb)[0]].astype(np.float32)
            if len(pts) >= 5:
                (_, _), (rw, rh_), _ = cv2.minAreaRect(pts)
                ft.append(max(rw, rh_) + 1)
        if soles:
            sole = max(soles) + Y0
            res['sole_y'] = float(sole)
            touch = sole >= H - 4 or (cap is not None and cap[min(H - 1, int(sole) + 1):min(H, int(sole) + 12), :].any())
            if touch:
                res['leg_len_H'] = res['total_h_H'] = None; res['why_legs'] = 'sole not seen'
            else:
                res['leg_len_H'] = round((sole - tb) / Hp, 4)
                res['total_h_H'] = round((sole - hp['top']) / Hp, 4)
        res['leg_thick_px'] = round(float(np.median(th)), 2) if th else None
        res['leg_class_frame'] = cls
        res['foot_pct_H'] = round(100 * float(np.median(ft)) / Hp, 2) if ft else None
    else:
        res['why_legs'] = 'no legs'
    if arms:
        th, cls, hands = [], [], []
        hl, hn = ndi.label(hm)
        for cm, ax, ay in sorted(arms, key=lambda a: -a[0].sum())[:2]:
            cm = rfilter(cm, (ax, ay))
            t_, path = thick_ma(cm)
            if t_ is None:
                continue
            th.append(t_)
            cls.append(turning_class(path))
            d0 = np.hypot(path[0, 0] - ax, path[0, 1] - ay); d1 = np.hypot(path[-1, 0] - ax, path[-1, 1] - ay)
            ex, ey = path[-1] if d1 > d0 else path[0]
            best = None
            for k in range(1, hn + 1):
                bm = hl == k
                a = bm.sum()
                if a < 0.0015 * Hp * Hp or a > 0.15 * Hp * Hp:
                    continue
                yy, xx = np.nonzero(bm)
                dd = np.hypot(yy.mean() - ey, xx.mean() - ex)
                if dd > 0.25 * Hp:
                    continue
                if best is None or dd < best[0]:
                    best = (dd, math.sqrt(4 * a / math.pi))
            if best:
                hands.append(best[1])
        res['arm_thick_px'] = round(float(np.median(th)), 2) if th else None
        res['arm_class_frame'] = cls
        res['hand_pct_H'] = round(100 * float(np.median(hands)) / Hp, 2) if hands else None
    else:
        res['why_arms'] = 'no arms'
    return res


def measure(img, box, cap=None):
    L = luma(img)
    hp = head_profiles(img, L, box)
    if hp is None:
        return dict(status='no head profile')
    out = dict(status='ok', H_px=round(hp['H'], 1), head_aspect=round(hp['height'] / hp['H'], 4), head_top=hp['top'], head_bot=hp['bot'])
    fill = fill_flood(L, hp)
    if fill is None:
        out['status'] = 'no fill'; return out
    ol = outline_edt(L, fill, hp, cap)
    if ol:
        out.update(outline_lit_px=ol['lit_px'], outline_shaded_px=ol['shaded_px'], outline_left_px=ol['left_px'], outline_right_px=ol['right_px'])
    out.update(eyes_profile(L, fill, hp))
    tor = torso_profiles(img, L, hp)
    if tor is None or tor.get('leak'):
        out['torso_h_H'] = out['torso_w_H'] = None
        out['why_torso'] = 'leak' if tor else 'no torso colour'
        return out
    out.update(torso_h_H=round(tor['h'] / hp['H'], 4), torso_w_H=round(tor['width'] / hp['H'], 4))
    ink_thr = min(90.0, (ol['plateau'] + 0.5 * (min(hp['Lf'], 220) - ol['plateau'])) if ol else 80.0)
    fill_lab = np.median(lab(img)[fill], 0)
    out.update(limbs2(img, L, hp, tor, ink_thr, fill_lab, out.get('outline_lit_px'), cap, fill))
    return out
