#!/usr/bin/env python3
"""charA.py - Method A: pixel measurement of one character on one full-res frame (1080x1920).

Input: BGR frame, head box (x0,y0,x1,y1 full res, from char_select.py), optional caption mask.
Principles (A): head-fill SEGMENTATION (flood of the flat bright fill), 1-D RING SCANS along contour
normals for the outline (width = samples darker than the midpoint between the ink PLATEAU and the
nearer of fill / far side, measured beyond the sharpening halo), torso colour blob, ink mask +
distance transform on skeleton for limbs, blob extents for hands / feet / eyes, polyline fits
for limb class.
Returns a dict of fields; a field that cannot be measured is None with a reason in 'why'.
"""
import math
import numpy as np
import cv2
from scipy import ndimage as ndi
from skimage.morphology import skeletonize

W, H = 1080, 1920


def luma(img):
    b, g, r = [img[..., i].astype(np.float32) for i in range(3)]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def lab(img):
    return cv2.cvtColor(img, cv2.COLOR_BGR2LAB).astype(np.float32)


# ------------------------------------------------------------------ head fill
def head_fill(img, L, box):
    x0, y0, x1, y1 = [int(v) for v in box]
    gx, gy = int(0.25 * (x1 - x0)) + 4, int(0.25 * (y1 - y0)) + 4
    X0, Y0, X1, Y1 = max(0, x0 - gx), max(0, y0 - gy), min(W, x1 + gx), min(H, y1 + gy)
    sub = L[Y0:Y1, X0:X1]
    cx0, cx1 = x0 + (x1 - x0) // 4 - X0, x1 - (x1 - x0) // 4 - X0
    cy0, cy1 = y0 + (y1 - y0) // 4 - Y0, y1 - (y1 - y0) // 4 - Y0
    cen = sub[cy0:cy1, cx0:cx1]
    p90 = float(np.percentile(cen, 90))
    # fill luma = mode-ish of the bright centre; threshold half way to the ink
    thr = 0.5 * (p90 + 45)
    lb = lab(img[Y0:Y1, X0:X1])
    cm = cen > thr
    ref = np.median(lb[cy0:cy1, cx0:cx1][cm], 0) if cm.any() else np.array([200, 128, 128])
    d = np.linalg.norm(lb[..., 1:] - ref[1:], axis=2)
    raw = (sub > thr) & (d < 22) & (np.abs(sub - np.median(cen[cm]) if cm.any() else 0) < 45)
    er = ndi.binary_erosion(raw, np.ones((5, 5), bool))
    lab_, n = ndi.label(er)
    if n == 0:
        return None
    cnt = np.bincount(lab_[cy0:cy1, cx0:cx1].ravel(), minlength=n + 1); cnt[0] = 0
    if cnt.max() == 0:
        return None
    k = int(cnt.argmax())
    comp = ndi.binary_dilation(lab_ == k, np.ones((5, 5), bool)) & raw
    holes_mask = comp.copy()
    comp = ndi.binary_fill_holes(comp)
    # close concavities cut by eyes touching the edge: fill holes of the closing, keep the original edge
    comp = ndi.binary_opening(comp, np.ones((3, 3), bool))
    full = np.zeros((H, W), bool); full[Y0:Y1, X0:X1] = comp
    rawf = np.zeros((H, W), bool); rawf[Y0:Y1, X0:X1] = holes_mask & comp
    leak = bool(comp[0].any() or comp[-1].any() or comp[:, 0].any() or comp[:, -1].any())
    return dict(mask=full, raw=rawf, thr=thr, leak=leak, fill_lab=ref, fill_L=float(np.median(cen[cm])) if cm.any() else p90)


def head_geometry(mask):
    ys, xs = np.nonzero(mask)
    rmin = np.full(H, 10 ** 6); rmax = np.full(H, -1)
    np.minimum.at(rmin, ys, xs); np.maximum.at(rmax, ys, xs)
    wid = np.where(rmax >= 0, rmax - rmin + 1, 0)
    Hpx = int(wid.max()); r = int(wid.argmax())
    top, bot = int(ys.min()), int(ys.max())
    return dict(H=Hpx, widest_row=r, top=top, bot=bot, cx=float(xs.mean()), cy=float(ys.mean()),
                xl=int(rmin[r]), xr=int(rmax[r]), height=bot - top + 1)


# ------------------------------------------------------------------ ring scans (outline)
def _sample(L, xs, ys):
    return cv2.remap(L, xs.astype(np.float32).reshape(1, -1), ys.astype(np.float32).reshape(1, -1), cv2.INTER_LINEAR).ravel()


def ink_width_profile(prof, t0, maxw):
    """prof sampled at t = t0, t0+1, ... ; fill side first. Returns (width, plateau, start_t, why)."""
    ts = np.arange(len(prof)) + t0
    inside = prof[(ts >= -7) & (ts <= -3)]
    Lf = float(np.median(inside))
    win = prof[ts >= -2]; tw = ts[ts >= -2]
    Lmin = float(win[:maxw + 4].min())
    if Lf - Lmin < 50:
        return None, None, None, 'low contrast'
    mid0 = 0.5 * (Lf + Lmin)
    below = np.where(win < mid0)[0]
    if below.size == 0:
        return None, None, None, 'no dark run'
    s = int(below[0])
    if tw[s] > 3:
        return None, None, None, 'run starts > 3 px out'
    # far edge of the ink = steepest rise after the run start (within maxw); far side = 3..9 px beyond it
    seg = win[s:s + maxw + 2]
    if seg.size < 3:
        return None, None, None, 'no far side'
    dv = np.diff(seg)
    e = s + int(np.argmax(dv))          # last ink sample before the steepest rise
    if e + 10 >= len(win):
        return None, None, None, 'no far side'
    core = win[s:e + 1]
    plateau = float(np.median(core[1:-1])) if core.size >= 4 else float(core.min())
    far = win[e + 3:e + 10]
    Lo = float(np.median(far))
    if Lo - plateau < 40:
        return None, None, None, 'far side dark'
    if plateau > 0.55 * Lf:
        return None, None, None, 'not ink-dark'
    ref = min(Lf, Lo)
    thr = 0.5 * (ref + plateau)
    # sub-pixel crossings at the two edges (linear interpolation)
    bl = win < thr
    s2 = s
    while s2 > 0 and bl[s2 - 1]:
        s2 -= 1
    e2 = e
    while e2 + 1 < len(win) and bl[e2 + 1]:
        e2 += 1
    if s2 > 0:
        a_, b_ = win[s2 - 1], win[s2]
        left = (s2 - 1) + (a_ - thr) / (a_ - b_ + 1e-6)
    else:
        left = float(s2)
    if e2 + 1 < len(win):
        b_, a_ = win[e2], win[e2 + 1]
        right = e2 + (thr - b_) / (a_ - b_ + 1e-6)
    else:
        right = float(e2)
    width = right - left
    # colour/core test: a bump of light inside the run = two objects
    if core.size >= 5 and (core[1:-1] > plateau + 0.6 * (thr - plateau) * 2).sum() > 1:
        return None, None, None, 'light bump inside run'
    if width > maxw:
        return None, None, None, 'too wide (hair/hat)'
    return float(width), plateau, float(tw[s2]), ''


def outline_ring(L, mask, geo, cap=None):
    m8 = mask.astype(np.uint8)
    cnts, _ = cv2.findContours(m8, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    c = max(cnts, key=cv2.contourArea)[:, 0, :].astype(np.float64)
    hull = cv2.convexHull(c.astype(np.float32))[:, 0, :].astype(np.float64)
    pts = []
    for i in range(len(hull)):
        a, b = hull[i], hull[(i + 1) % len(hull)]
        n = max(1, int(math.ceil(np.hypot(*(b - a)))))
        for k in range(n):
            pts.append(a + (b - a) * k / n)
    hp = np.array(pts)
    hs = np.c_[ndi.gaussian_filter1d(hp[:, 0], 4, mode='wrap'), ndi.gaussian_filter1d(hp[:, 1], 4, mode='wrap')]
    tg = np.roll(hs, -2, 0) - np.roll(hs, 2, 0); tg /= np.linalg.norm(tg, axis=1, keepdims=True) + 1e-9
    nr = np.c_[tg[:, 1], -tg[:, 0]]
    cx, cy = geo['cx'], geo['cy']
    if (((hp - [cx, cy]) * nr).sum(1)).mean() < 0:
        nr = -nr
    ang = np.degrees(np.arctan2(hp[:, 1] - cy, hp[:, 0] - cx)) % 360
    maxw = max(8, int(0.12 * geo['H']))
    scans = []
    dist_c = cv2.distanceTransform((~mask).astype(np.uint8), cv2.DIST_L2, 3)
    for k in range(72):
        th = 5.0 * k
        i = int(np.argmin(np.abs((ang - th + 180) % 360 - 180)))
        px, py = hp[i]; nx, ny = nr[i]
        rec = dict(angle=th, x=float(px), y=float(py), side='L' if px < cx else 'R', w=None)
        if ny > 0.766:
            rec['why'] = 'chin sector'; scans.append(rec); continue
        if dist_c[int(round(min(H - 1, max(0, py)))), int(round(min(W - 1, max(0, px))))] > 2.0:
            rec['why'] = 'hull bridge'; scans.append(rec); continue
        t = np.arange(-8, maxw + 14)
        xs, ys = px + nx * t, py + ny * t
        if xs.min() < 0 or ys.min() < 0 or xs.max() > W - 1 or ys.max() > H - 1:
            rec['why'] = 'leaves frame'; scans.append(rec); continue
        if cap is not None and cap[ys.astype(int).clip(0, H - 1), xs.astype(int).clip(0, W - 1)].any():
            rec['why'] = 'caption'; scans.append(rec); continue
        if not all(mask[int(round(ys[j])), int(round(xs[j]))] for j in range(0, 5)):
            rec['why'] = 'inside not fill'; scans.append(rec); continue
        prof = _sample(L, xs, ys)
        w, pl, st, why = ink_width_profile(prof, -8, maxw)
        rec.update(w=w, plateau=pl, why=why)
        if w is not None:
            tc = st + w / 2.0
            rec['ink_xy'] = (float(px + nx * tc), float(py + ny * tc))
        scans.append(rec)
    out = {}
    for sd in 'LR':
        v = [s['w'] for s in scans if s['side'] == sd and s['w'] is not None]
        out[sd] = (float(np.median(v)) if len(v) >= 3 else None, len(v))
    pls = [s['plateau'] for s in scans if s.get('plateau') is not None]
    res = dict(left_px=out['L'][0], left_n=out['L'][1], right_px=out['R'][0], right_n=out['R'][1],
               ink_plateau_L=float(np.median(pls)) if pls else None)
    vals = [v for v in (res['left_px'], res['right_px']) if v is not None]
    if len(vals) == 2:
        res['lit_px'], res['shaded_px'] = min(vals), max(vals)
        res['lit_side'] = 'L' if res['left_px'] <= res['right_px'] else 'R'
    else:
        res['lit_px'] = res['shaded_px'] = None
    res['scans'] = scans
    return res


# ------------------------------------------------------------------ eyes
def eyes(img, L, mask, geo, raw=None):
    Hp = geo['H']
    filled = ndi.binary_fill_holes(mask)
    if raw is not None:
        mask = raw
    # holes in the fill + concavities: use the convex hull of the fill, eroded
    m8 = filled.astype(np.uint8)
    cnts, _ = cv2.findContours(m8, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    hull = cv2.convexHull(max(cnts, key=cv2.contourArea))
    hm = np.zeros_like(m8); cv2.fillPoly(hm, [hull], 1)
    e = max(2, int(0.035 * Hp))
    hm = cv2.erode(hm, np.ones((2 * e + 1, 2 * e + 1), np.uint8)).astype(bool)
    fillL = float(np.median(L[mask]))
    dark = (L < 0.5 * fillL) & hm & ~mask
    lab_, n = ndi.label(dark)
    comps = []
    for i, sl in enumerate(ndi.find_objects(lab_)):
        cm = lab_[sl] == i + 1
        a = int(cm.sum())
        if a < max(6, 0.0004 * Hp * Hp):
            continue
        hh = sl[0].stop - sl[0].start; ww = sl[1].stop - sl[1].start
        ys, xs = np.nonzero(cm)
        cyy = sl[0].start + ys.mean(); cxx = sl[1].start + xs.mean()
        holes = ndi.binary_fill_holes(cm).sum() - a
        comps.append(dict(h=hh, w=ww, a=a, cx=cxx, cy=cyy, ring=holes > 0.15 * a))
    # candidate pairs: similar size (area ratio <= 2.5), similar row (|dy| <= 0.08 H), separation 0.1..0.6 H, upper 70 % of head
    best = None
    for i in range(len(comps)):
        for j in range(i + 1, len(comps)):
            p, q = comps[i], comps[j]
            if max(p['a'], q['a']) > 2.5 * min(p['a'], q['a']):
                continue
            if abs(p['cy'] - q['cy']) > 0.08 * Hp:
                continue
            sep = abs(p['cx'] - q['cx'])
            if not (0.1 * Hp <= sep <= 0.6 * Hp):
                continue
            if max(p['cy'], q['cy']) > geo['top'] + 0.8 * geo['height']:
                continue
            sc = p['a'] + q['a']
            if best is None or sc > best[0]:
                best = (sc, p, q)
    if best is None:
        return dict(eye_size_pct_H=None, eye_spacing_pct_H=None, eye_shape=None, why='no eye pair')
    _, p, q = best
    eh = 0.5 * (p['h'] + q['h']); ew = 0.5 * (p['w'] + q['w'])
    asp = eh / max(1, ew)
    if p['ring'] or q['ring']:
        shape = 'ring'
    elif asp > 1.3:
        shape = 'tall oval'
    elif asp < 0.77:
        shape = 'wide oval'
    else:
        shape = 'round'
    return dict(eye_size_pct_H=round(100 * eh / Hp, 2), eye_w_pct_H=round(100 * ew / Hp, 2), eye_spacing_pct_H=round(100 * abs(p['cx'] - q['cx']) / Hp, 2),
                eye_shape=shape, eye_aspect=round(asp, 3), eye_row_pct_head=round(100 * (geo['bot'] - 0.5 * (p['cy'] + q['cy'])) / geo['height'], 1))


# ------------------------------------------------------------------ body
def ink_mask(img, L, plateau, fill_L, ink_lab=None):
    """ink = dark (luma below plateau + 0.3 x (fill - plateau), max 90) AND, when the ink colour is known,
    within Lab distance 16 (a,b) of it: dark coloured clothes are not ink."""
    thr = plateau + 0.3 * (min(fill_L, 220) - plateau) if plateau is not None else 70
    thr = min(thr, 90)
    m = L < thr
    if ink_lab is not None:
        lb = lab(img)
        m &= np.linalg.norm(lb[..., 1:] - ink_lab[1:], axis=2) < 16
    return m, thr


def torso(img, L, ink, geo):
    Hp = geo['H']; cx = geo['cx']; yb = geo['bot']
    X0, X1 = int(max(0, cx - 1.6 * Hp)), int(min(W, cx + 1.6 * Hp))
    Y0, Y1 = int(min(H - 1, yb)), int(min(H, yb + 2.6 * Hp))
    if Y1 - Y0 < 10:
        return None
    lb = lab(img[Y0:Y1, X0:X1])
    sx0, sx1 = int(cx - 0.12 * Hp) - X0, int(cx + 0.12 * Hp) - X0
    sy0, sy1 = int(0.12 * Hp), int(0.4 * Hp)
    ink_s = ink[Y0:Y1, X0:X1]
    seed = lb[sy0:sy1, sx0:sx1][~ink_s[sy0:sy1, sx0:sx1]]
    if seed.size < 30:
        return None
    col = np.median(seed.reshape(-1, 3), 0)
    d = np.linalg.norm(lb - col, axis=2)
    m = (d < 20) & ~ink_s
    lab_, n = ndi.label(m)
    ids = lab_[sy0:sy1, sx0:sx1]
    cnt = np.bincount(ids.ravel(), minlength=n + 1); cnt[0] = 0
    if cnt.max() == 0:
        return None
    t = lab_ == int(cnt.argmax())
    t = ndi.binary_closing(t, np.ones((9, 9), bool))
    t = ndi.binary_fill_holes(t)
    rows = t.sum(1)
    mx = rows.max()
    rr = np.nonzero(rows >= 0.2 * mx)[0]
    bot = int(rr.max()) + Y0
    full = np.zeros((H, W), bool); full[Y0:Y1, X0:X1] = t
    leak = bool(t[-1].any() or t[:, 0].any() or t[:, -1].any())
    bgr = img[Y0:Y1, X0:X1][t]
    return dict(mask=full, bot=bot, width=int(mx), h=bot - yb, leak=leak, color=[int(v) for v in np.median(bgr, 0)[::-1]])


def _skel_path(comp):
    sk = skeletonize(comp)
    ys, xs = np.nonzero(sk)
    return sk, ys, xs


def _longest_path(sk):
    ys, xs = np.nonzero(sk)
    if len(ys) < 3:
        return None
    idx = -np.ones(sk.shape, int); idx[ys, xs] = np.arange(len(ys))
    nb = [[] for _ in range(len(ys))]
    for k, (y, x) in enumerate(zip(ys, xs)):
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if dy == 0 and dx == 0:
                    continue
                yy, xx = y + dy, x + dx
                if 0 <= yy < sk.shape[0] and 0 <= xx < sk.shape[1] and idx[yy, xx] >= 0:
                    nb[k].append(idx[yy, xx])

    def bfs(s):
        dist = -np.ones(len(ys), int); dist[s] = 0; prev = -np.ones(len(ys), int); q = [s]
        for u in q:
            for v in nb[u]:
                if dist[v] < 0:
                    dist[v] = dist[u] + 1; prev[v] = u; q.append(v)
        return dist, prev
    d, _ = bfs(0); a = int(d.argmax()); d, prev = bfs(a); b = int(d.argmax())
    path = [b]
    while path[-1] != a:
        path.append(prev[path[-1]])
    return np.c_[xs[path], ys[path]].astype(float)


def cross2(u, v):
    return u[0] * v[:, 1] - u[1] * v[:, 0]


def limb_class_fit(path):
    """A: line / 2-segment / quadratic-arc fits on the skeleton path"""
    if path is None or len(path) < 12:
        return None, {}
    # use the middle of the stroke: ends carry skeleton spurs (stroke caps, hand / foot rings)
    k = int(0.15 * len(path)) + 2
    path = path[k:len(path) - k]
    if len(path) < 10:
        return None, {}
    P = path - path.mean(0)
    Lp = np.sum(np.linalg.norm(np.diff(path, axis=0), axis=1))
    a, b = path[0], path[-1]
    ab = b - a; nab = np.linalg.norm(ab) + 1e-9
    dev = np.abs(cross2(ab, path - a)) / nab
    dline = dev.max() / Lp
    # 2-segment best breakpoint
    best = 1e9
    for k in range(int(0.15 * len(path)), int(0.85 * len(path))):
        r = 0
        for seg in (path[:k + 1], path[k:]):
            u = seg[-1] - seg[0]; nu = np.linalg.norm(u) + 1e-9
            r = max(r, (np.abs(cross2(u, seg - seg[0])) / nu).max())
        best = min(best, r)
    d2 = best / Lp
    # quadratic: fit coordinates as quadratic of arc-length parameter
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]
    s = s / s[-1]
    res = 0
    for c in (0, 1):
        co = np.polyfit(s, path[:, c], 2); res = max(res, np.abs(np.polyval(co, s) - path[:, c]).max())
    dq = res / Lp
    info = dict(dev_line=round(dline, 4), dev_2seg=round(d2, 4), dev_quad=round(dq, 4), length_px=round(Lp, 1))
    if dline < 0.035:
        return 'rigid card', info
    if d2 < 0.6 * dq and d2 < 0.03:
        return 'jointed 2-segment', info
    return 'curved noodle', info


def limbs(img, L, ink, geo, tor, outline_px, cap=None, fill_lab=None, ink_thr=None):
    Hp = geo['H']; cx = geo['cx']
    res = {}
    rm = np.zeros((H, W), bool)
    # remove head (fill + outline) and torso (fill + outline)
    hd = ndi.binary_fill_holes(geo['mask'])
    r1 = int(max(4, (outline_px or 8) * 1.5 + 3))
    rm |= cv2.dilate(hd.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r1 + 1,) * 2)).astype(bool)
    if tor is not None:
        r2 = int(max(4, 0.6 * (outline_px or 8) + 4))
        rm |= cv2.dilate(tor['mask'].astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r2 + 1,) * 2)).astype(bool)
    X0, X1 = int(max(0, cx - 1.8 * Hp)), int(min(W, cx + 1.8 * Hp))
    Y0, Y1 = int(max(0, geo['bot'] - 0.1 * Hp)), int(min(H, geo['top'] + 4.5 * Hp))
    roi = np.zeros((H, W), bool); roi[Y0:Y1, X0:X1] = True
    # hands (head-fill coloured blobs) and their outline rings are removed from the limb strokes
    if fill_lab is not None:
        lbR = lab(img[Y0:Y1, X0:X1])
        hm = (np.linalg.norm(lbR[..., 1:] - fill_lab[1:], axis=2) < 22) & (np.abs(lbR[..., 0] - fill_lab[0]) < 30)
        hm = ndi.binary_opening(hm, np.ones((3, 3), bool))
        rh = int(max(3, (outline_px or 6) * 1.3 + 3))
        hm = cv2.dilate(hm.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * rh + 1,) * 2)).astype(bool)
        rm[Y0:Y1, X0:X1] |= hm
    lm = ink & ~rm & roi
    if cap is not None:
        lm &= ~cap
    lm = ndi.binary_opening(lm, np.ones((3, 3), bool))
    lab_, n = ndi.label(lm)
    if tor is None:
        return dict(why='no torso')
    tb = tor['bot']
    trows = np.nonzero(tor['mask'].any(1))[0]; ttop = trows.min()
    tcols = np.nonzero(tor['mask'].any(0))[0]; tl, tr = tcols.min(), tcols.max()
    near_t = cv2.dilate(tor['mask'].astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r2 + 9,) * 2)).astype(bool)
    legs, arms = [], []
    for i, sl in enumerate(ndi.find_objects(lab_)):
        cm = lab_ == i + 1
        a = cm[sl].sum()
        if a < 0.01 * Hp * Hp * 0.3:
            continue
        touch = cm & near_t
        if not touch.any():
            continue
        ty, tx = np.nonzero(touch)
        ys, xs = np.nonzero(cm[sl]); ys = ys + sl[0].start; xs = xs + sl[1].start
        attach_y = ty.mean()
        if attach_y > tb - 0.12 * (tb - ttop) and ys.max() > tb + 0.2 * Hp:
            legs.append(dict(mask=cm, sl=sl, ymax=int(ys.max()), area=int(a)))
        else:
            arms.append(dict(mask=cm, sl=sl, attach=(tx.mean(), ty.mean()), area=int(a)))
    dtf = None

    def thickness(comp_mask, sl, frac=(0.2, 0.8)):
        # the stroke is found with the colour-gated ink mask; its width is read on the luma-only mask
        # (4:2:0 chroma smears the colour of thin strokes at their edges)
        pad = 4
        sl = (slice(max(0, sl[0].start - pad), min(H, sl[0].stop + pad)), slice(max(0, sl[1].start - pad), min(W, sl[1].stop + pad)))
        sub = comp_mask[sl]
        if ink_thr is not None:
            sub = cv2.dilate(sub.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool) & (L[sl] < ink_thr)
            lab2, n2 = ndi.label(sub)
            if n2 > 1:
                sz = np.bincount(lab2.ravel()); sz[0] = 0
                sub = lab2 == int(sz.argmax())
        dt = cv2.distanceTransform(sub.astype(np.uint8), cv2.DIST_L2, 5)
        sk = skeletonize(sub)
        path = _longest_path(sk)
        if path is None:
            return None, None
        k0, k1 = int(frac[0] * len(path)), int(frac[1] * len(path))
        seg = path[k0:k1].astype(int)
        v = dt[seg[:, 1], seg[:, 0]]
        return float(2 * np.median(v) - 1.0), path + [sl[1].start, sl[0].start]
    # legs: row-by-row trace from the attachment down through the limb-ink mask (runs must overlap the
    # previous extent +- g; merged background lines are clipped to the previous extent +- 0.2 H)
    if legs:
        g = max(3, int(0.06 * Hp)); clip = 0.2 * Hp
        tr = np.zeros((H, W), bool)
        for l in legs[:2]:
            ys, xs = np.nonzero(l['mask'][l['sl']]); ys += l['sl'][0].start; xs += l['sl'][1].start
            y0 = ys.min(); sel = ys <= y0 + 3
            ex0, ex1 = xs[sel].min(), xs[sel].max()
            tr[ys[sel], xs[sel]] = True
            y = y0 + 4; miss = 0; wref = None; wl_ = []
            while y < H and miss <= 2:
                lo, hi = int(max(0, ex0 - g)), int(min(W, ex1 + g + 1))
                row = lm[y, lo:hi]
                if not row.any():
                    miss += 1; y += 1; continue
                miss = 0
                # individual runs in the window; once the stroke width is known, runs thinner than
                # half of it are background lines and are ignored
                d = np.diff(np.r_[0, row.astype(int), 0])
                st, en = np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]
                if wref is not None:
                    keep = (en - st) >= 0.5 * wref
                    st, en = st[keep], en[keep]
                if len(st) == 0:
                    miss += 1; y += 1; continue
                if y < y0 + 4 + 0.15 * Hp:
                    wl_.extend((en - st).tolist())
                elif wref is None and wl_:
                    wref = float(np.median(wl_))
                idx = np.r_[[np.arange(a_, b_) for a_, b_ in zip(st, en)]] if False else np.concatenate([np.arange(a_, b_) for a_, b_ in zip(st, en)]) + lo
                # extend runs that touch the window edge (a foot can grow sideways), clipped
                left, right = idx.min(), idx.max()
                while left > 0 and lm[y, left - 1] and left > ex0 - clip:
                    left -= 1
                while right < W - 1 and lm[y, right + 1] and right < ex1 + clip:
                    right += 1
                seg = lm[y, left:right + 1].copy()
                tr[y, left:right + 1] |= seg
                xs_ = np.nonzero(seg)[0] + left
                ex0, ex1 = xs_.min(), xs_.max()
                y += 1
        lower = tr.copy(); lower[:int(tb + 0.08 * Hp)] = False
        ll, ln = ndi.label(lower)
        sizes = np.bincount(ll.ravel()); sizes[0] = 0
        order = [int(k) for k in np.argsort(-sizes) if sizes[k] > 0][:2]
        legm = [ll == k for k in order]
        if legm:
            sole = max(int(np.nonzero(m.any(1))[0].max()) for m in legm)
            res['sole_y'] = sole
            res['leg_len_H'] = round((sole - tb) / Hp, 4)
            res['total_h_H'] = round((sole - geo['top']) / Hp, 4)
            res['leg_touch_frame_bottom'] = bool(sole >= H - 3)
            res['leg_in_caption'] = bool(cap is not None and cap[min(H - 1, sole + 1):min(H, sole + 12), :].any())
            if res['leg_touch_frame_bottom'] or res['leg_in_caption']:
                res['why_legs'] = 'sole not seen (frame bottom or caption)'
                res['leg_len_H'] = res['total_h_H'] = None
            th, cls, ft = [], [], []
            for m in legm:
                ys, xs = np.nonzero(m)
                ymax, top = ys.max(), ys.min()
                upper = m.copy(); upper[int(top + 0.75 * (ymax - top)):] = False
                if upper.sum() > 20:
                    sl2 = ndi.find_objects(upper.astype(int))[0]
                    t_, path = thickness(upper, sl2)
                    if t_ is not None:
                        th.append(t_)
                        c, info = limb_class_fit(path)
                        cls.append(c)
                fb = ys >= ymax - 0.15 * Hp
                best = 0
                for y in np.unique(ys[fb]):
                    rl = m[y]
                    d = np.diff(np.r_[0, rl.astype(int), 0])
                    st, en = np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]
                    if len(st):
                        best = max(best, int((en - st).max()))
                if best:
                    ft.append(best)
            res['leg_thick_px'] = round(float(np.median(th)), 2) if th else None
            res['leg_class_frame'] = cls
            res['foot_pct_H'] = round(100 * float(np.median(ft)) / Hp, 2) if ft else None
            res['n_legs_found'] = len(legm)
        else:
            res['why_legs'] = 'leg trace empty'
    else:
        res['why_legs'] = 'no leg stroke attached below the torso'
    # arms
    if arms:
        th, cls, hands = [], [], []
        fl = fill_lab
        lbF = None
        for a_ in sorted(arms, key=lambda d: -d['area'])[:2]:
            t_, path = thickness(a_['mask'], a_['sl'])
            if t_ is None:
                continue
            th.append(t_)
            c, info = limb_class_fit(path)
            cls.append(c)
            # hand: blob of head-fill colour near the arm end farthest from the attachment
            ax, ay = a_['attach']
            d0 = np.hypot(path[0, 0] - ax, path[0, 1] - ay); d1 = np.hypot(path[-1, 0] - ax, path[-1, 1] - ay)
            ex, ey = path[-1] if d1 > d0 else path[0]
            r = int(0.3 * Hp)
            hx0, hx1, hy0, hy1 = int(max(0, ex - r)), int(min(W, ex + r)), int(max(0, ey - r)), int(min(H, ey + r))
            if fl is not None and hx1 > hx0 and hy1 > hy0:
                lb = lab(img[hy0:hy1, hx0:hx1])
                hm = (np.linalg.norm(lb[..., 1:] - fl[1:], axis=2) < 22) & (np.abs(lb[..., 0] - fl[0]) < 30)
                hm &= ~ndi.binary_fill_holes(geo['mask'])[hy0:hy1, hx0:hx1]
                hl, hn = ndi.label(hm)
                bestb = None
                for j, s2 in enumerate(ndi.find_objects(hl)):
                    cm = hl[s2] == j + 1
                    ys, xs = np.nonzero(cm)
                    by, bx = ys.mean() + s2[0].start + hy0, xs.mean() + s2[1].start + hx0
                    dd = np.hypot(by - ey, bx - ex)
                    ext = max(s2[0].stop - s2[0].start, s2[1].stop - s2[1].start)
                    if cm.sum() < 0.0015 * Hp * Hp or ext > 0.4 * Hp or dd > 0.25 * Hp:
                        continue
                    if bestb is None or dd < bestb[0]:
                        bestb = (dd, ext)
                if bestb:
                    hands.append(bestb[1])
        res['arm_thick_px'] = round(float(np.median(th)), 2) if th else None
        res['arm_class_frame'] = cls
        res['hand_pct_H'] = round(100 * float(np.median(hands)) / Hp, 2) if hands else None
        res['n_arms_found'] = len(th)
    else:
        res['why_arms'] = 'no arm stroke attached to the torso'
    return res


def measure(img, box, cap=None):
    L = luma(img)
    hf = head_fill(img, L, box)
    if hf is None:
        return dict(status='no head fill')
    geo = head_geometry(hf['mask']); geo['mask'] = hf['mask']
    out = dict(status='ok', H_px=geo['H'], head_h_px=geo['height'], head_aspect=round(geo['height'] / geo['H'], 4),
               head_top=geo['top'], head_bot=geo['bot'], head_cx=round(geo['cx'], 1), fill_leak=hf['leak'],
               head_color=[int(v) for v in np.median(img[hf['mask']], 0)[::-1]])
    ring = outline_ring(L, hf['mask'], geo, cap)
    out.update(outline_lit_px=ring['lit_px'], outline_shaded_px=ring['shaded_px'], outline_left_px=ring['left_px'],
               outline_right_px=ring['right_px'], outline_n=[ring['left_n'], ring['right_n']], lit_side=ring.get('lit_side'))
    pl = ring['ink_plateau_L']
    if pl is not None:
        sc = [s for s in ring['scans'] if s.get('plateau') is not None]
    out.update(eyes(img, L, hf['mask'], geo, hf['raw']))
    pts = [s['ink_xy'] for s in ring['scans'] if s.get('ink_xy')]
    ink_lab = None
    if len(pts) >= 3:
        lbI = lab(img)
        ink_lab = np.median(np.array([lbI[int(round(y)), int(round(x))] for x, y in pts]), 0)
        out['ink_lab'] = [round(float(v), 1) for v in ink_lab]
    ink, thr = ink_mask(img, L, pl, hf['fill_L'], ink_lab)
    out['ink_thr'] = round(float(thr), 1)
    ob = ink & cv2.dilate(hf['mask'].astype(np.uint8), np.ones((7, 7), np.uint8)).astype(bool) & ~hf['mask']
    out['outline_color'] = [int(v) for v in np.median(img[ob], 0)[::-1]] if ob.sum() > 10 else None
    tor = torso(img, L, ink, geo)
    if tor is not None:
        out.update(torso_h_H=round(tor['h'] / geo['H'], 4), torso_w_H=round(tor['width'] / geo['H'], 4), torso_leak=tor['leak'],
                   torso_color=tor['color'])
        if tor['leak']:
            out['torso_h_H'] = None; out['why_torso'] = 'torso blob leaks to ROI edge'
    else:
        out['torso_h_H'] = out['torso_w_H'] = None
    lm = limbs(img, L, ink, geo, tor, out['outline_lit_px'], cap, hf['fill_lab'], thr)
    out.update(lm)
    return out
