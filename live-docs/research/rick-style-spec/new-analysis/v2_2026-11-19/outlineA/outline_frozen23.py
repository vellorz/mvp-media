#!/usr/bin/env python3
"""Head outline width measurer A (definitions v2, section 1).

outline.py <video> <frame> <cx> <cy> --base 0|1 --json out.json --debug out.jpg [--caption y0,y1]
"""
import argparse, json, sys
import numpy as np
import cv2
from scipy import ndimage

UP = 4               # upsampling factor of the crop
N_SCANS = 360        # scans placed evenly along the fill contour
STEP = 0.25          # profile sample step in upsampled px (=1/16 source px)


def read_frame(video, idx):
    cap = cv2.VideoCapture(video)
    i = 0
    while True:
        ok, f = cap.read()
        if not ok:
            raise SystemExit('frame %d not found' % idx)
        if i == idx:
            return f
        i += 1


def luma(bgr):
    b, g, r = [bgr[..., k].astype(np.float32) for k in range(3)]
    return 0.299 * r + 0.587 * g + 0.114 * b


def segment(bgr, cx, cy):
    """Fill = connected, fairly uniform, non-dark region containing the centre.
    Returns mask (uint8), reference luma, reference chroma."""
    sm = cv2.GaussianBlur(bgr, (0, 0), 1.0)
    Y = luma(sm)
    lab = cv2.cvtColor(sm, cv2.COLOR_BGR2Lab).astype(np.float32)
    h, w = Y.shape
    # reference colour: bright pixels in a small disc at the centre (eyes/mouth excluded by brightness)
    rr = max(4, int(0.02 * min(h, w)))
    yy, xx = np.ogrid[:h, :w]
    disc = (yy - cy) ** 2 + (xx - cx) ** 2 <= rr * rr
    vals = Y[disc]
    thr0 = np.percentile(vals, 75)
    sel = disc & (Y >= thr0 - 25)
    Yref = float(np.median(Y[sel]))
    abref = np.median(lab[..., 1:][sel], axis=0)
    abd = np.sqrt(((lab[..., 1:] - abref) ** 2).sum(-1))
    # iterate: grow, re-estimate reference from the whole fill
    for _ in range(3):
        cand = (Y > 0.70 * Yref) & (abd < 22)
        lbl, n = ndimage.label(cand)
        # seed label = most common label in disc
        ls = lbl[disc & cand]
        ls = ls[ls > 0]
        if len(ls) == 0:
            return None, Yref, abref
        seed = np.bincount(ls).argmax()
        m = lbl == seed
        m = ndimage.binary_fill_holes(m)          # eyes, mouth
        m = ndimage.binary_opening(m, iterations=2)
        lbl2, _ = ndimage.label(m)
        if lbl2[cy, cx] > 0:
            m = lbl2 == lbl2[cy, cx]
        else:
            ls2 = lbl2[disc & (lbl2 > 0)]
            if len(ls2) == 0:          # CRASH FIX (post-freeze): fill vanished after opening
                return None, Yref, abref
            m = lbl2 == np.bincount(ls2).argmax()
        inner = ndimage.binary_erosion(m, iterations=3) & (Y > 0.7 * Yref)
        Yref = float(np.median(Y[inner])) if inner.sum() > 50 else Yref
        abref = np.median(lab[..., 1:][inner], axis=0) if inner.sum() > 50 else abref
        abd = np.sqrt(((lab[..., 1:] - abref) ** 2).sum(-1))
    return m.astype(np.uint8), Yref, abref


def bilinear(img, xs, ys):
    return ndimage.map_coordinates(img, [ys, xs], order=1, mode='nearest')


def crossing(p, i0, i1, half):
    """linear interpolation of position between samples i0,i1 where p crosses half."""
    a, b = p[i0], p[i1]
    if a == b:
        return float(i0)
    return i0 + (half - a) / (b - a) * (i1 - i0)


def measure_scan(prof, i_edge, fillW_up):
    """v2.3. prof: luma along the outward normal (step STEP upsampled px); i_edge: sample index of
    the fill-mask edge. INK LEVEL = median of the dark run (iterated), fill = median 2..6 px inside,
    far plateau = first >= 2 px stretch after the dark run that is >= ink + 12 and has stopped rising."""
    n = len(prof)
    PX = int(round(UP / STEP))                       # samples per source px
    s_in0 = max(0, i_edge - 6 * PX)
    s_in1 = max(s_in0 + 1, i_edge - 2 * PX)
    fill = float(np.median(prof[s_in0:s_in1]))
    lo = max(0, i_edge - 2 * PX)
    if lo >= n:
        return None
    win = prof[lo:]
    gmin = float(win.min())
    t0 = fill - 0.3 * (fill - gmin)
    below = np.where(win < t0)[0]
    if len(below) == 0:
        return dict(fill=fill, dark=gmin, width=None, runlen=None, status='nodark')
    j = lo + below[0]
    ink = float(prof[j:j + 3 * PX + 1].min())        # start from the minimum
    ps = ndimage.gaussian_filter1d(prof, 0.5 * PX, mode='nearest')   # for the "stopped rising" test only
    P2, P3 = 2 * PX, 3 * PX
    def run_bounds(ink_level):
        half_ = 0.5 * (fill + ink_level)
        bb_ = np.where(prof[lo:] < half_)[0]
        if len(bb_) == 0:
            return None
        a0_ = lo + bb_[0]
        x0_ = crossing(prof, a0_ - 1, a0_, half_) if a0_ > 0 else float(a0_)
        lim_ = int(np.floor(x0_ + 0.25 * fillW_up / STEP))      # 25 % of fill width from inner crossing
        ab_ = np.where(prof[a0_:] >= half_)[0]
        a1_ = a0_ + ab_[0] if len(ab_) else n
        return a0_, x0_, lim_, min(a1_, lim_ + 1, n)

    def close_run(a0_, lim_, ink_level):
        """Far plateau for a given ink level: walking outward from the start of the dark run, the
        first place where the (smoothed) profile is >= ink level + 12 and stops rising over 2 px
        (a step smaller than 12 is part of the ink). Returns its index and the MEDIAN of the dark run
        up to it (the new ink level)."""
        inside = np.where(ps[a0_:] < ink_level + 12)[0]
        if len(inside) == 0:
            return None, None
        i = a0_ + inside[0]
        while i + P3 <= n and i <= lim_:
            if ps[i] >= ink_level + 12 and ps[min(n - 1, i + P2)] - ps[i] <= 3.0:
                return i, float(np.median(prof[a0_:i]))
            i += 1
        return None, None

    def iterate(ink_start):
        ink_ = ink_start
        for _ in range(30):
            rb_ = run_bounds(ink_)
            if rb_ is None:
                return None
            a0_, x0_, lim_, end_ = rb_
            plat_, ink_c = close_run(a0_, lim_, ink_)
            if plat_ is None:
                return None
            if abs(ink_c - ink_) < 0.25:
                return ink_c
            ink_ = ink_c
        return ink_

    # Ink level by iteration from the minimum: the first step takes the median of the whole dark run
    # (contiguous samples below the inner half level, within 25 % of the fill width); later steps
    # close the run at the far plateau. If that finds no far plateau (a dark background below the
    # half level fills the run), the iteration is restarted from the minimum itself.
    rb = run_bounds(ink)
    if rb is None:
        return dict(fill=fill, dark=ink, width=None, runlen=None, status='nodark')
    a0, x0, lim, end = rb
    first = float(np.median(prof[a0:max(end, a0 + 1)]))
    got = iterate(first)
    if got is None:
        got = iterate(ink)
    if got is None:
        return dict(fill=fill, dark=first, width=None, runlen=None, status='merged', why='noplateau', x0=x0, x1=None)
    ink = got
    rb = run_bounds(ink)
    a0, x0, lim, end = rb
    plat, _ = close_run(a0, lim, ink)
    if plat is None:
        return dict(fill=fill, dark=ink, width=None, runlen=None, status='merged', why='noplateau', x0=x0, x1=None)
    far = float(np.median(prof[plat:plat + P3 + 1]))
    if far - ink < 12:
        return dict(fill=fill, dark=ink, far=far, width=None, runlen=None, status='merged', why='farlow', x0=x0, x1=None)
    half2 = 0.5 * (ink + far)
    # outer crossing: last sample below the outer half level before the plateau, interpolated upward
    seg = np.where(prof[a0:plat + 1] < half2)[0]
    if len(seg) == 0:
        return dict(fill=fill, dark=ink, far=far, width=None, runlen=None, status='merged', why='nocross', x0=x0, x1=None)
    k = a0 + seg[-1]
    x1 = crossing(prof, k, k + 1, half2)
    width_up = (x1 - x0) * STEP
    width_src = width_up / UP
    return dict(fill=fill, dark=ink, far=far, width=round(width_src * 4) / 4, width_raw=width_src,
                runlen=width_up, status='ok', x0=x0, x1=x1)


def dominant_mode(widths):
    """v2.1: mode with the most scans within +/-1.5 px (ties: lower width), floor 8 and 15 %."""
    w = np.asarray(widths, float)
    n = len(w)
    if n == 0:
        return None, 0, None, None
    grid = np.arange(max(0, w.min() - 3), w.max() + 3, 0.01)
    dens = np.exp(-0.5 * ((grid[:, None] - w[None, :]) / 0.75) ** 2).sum(1)
    pk = np.where((dens[1:-1] >= dens[:-2]) & (dens[1:-1] > dens[2:]))[0] + 1
    best = None
    for k in sorted(pk, key=lambda k: grid[k]):
        m = grid[k]
        sel = np.abs(w - m) <= 1.5
        c = int(sel.sum())
        if c >= 8 and c >= 0.15 * n and (best is None or c > best[1]):
            best = (float(np.median(w[sel])), c, float(m), sel)
    return best if best else (None, 0, None, None)


def lowest_mode(widths):
    w = np.asarray(widths, float)
    n = len(w)
    if n == 0:
        return None, 0, None, None
    grid = np.arange(max(0, w.min() - 3), w.max() + 3, 0.01)
    dens = np.exp(-0.5 * ((grid[:, None] - w[None, :]) / 0.75) ** 2).sum(1)
    pk = np.where((dens[1:-1] >= dens[:-2]) & (dens[1:-1] > dens[2:]))[0] + 1
    for k in sorted(pk, key=lambda k: grid[k]):
        m = grid[k]
        sel = np.abs(w - m) <= 1.5
        c = int(sel.sum())
        if c >= 8 and c >= 0.15 * n:
            return float(np.median(w[sel])), c, float(m), sel
    return None, 0, None, None


def run(bgr, cx, cy, caption=None, debug=None):
    H, W = bgr.shape[:2]
    # coarse segmentation on a large crop
    R = 420
    x0, y0 = max(0, cx - R), max(0, cy - R)
    x1, y1 = min(W, cx + R), min(H, cy + R)
    m, Yref, abref = segment(bgr[y0:y1, x0:x1], cx - x0, cy - y0)
    if m is None or m.sum() < 20:
        return dict(status='unreadable', reason='no fill found')
    ys, xs = np.nonzero(m)
    bx0, bx1, by0, by1 = xs.min() + x0, xs.max() + x0, ys.min() + y0, ys.max() + y0
    fillW = bx1 - bx0 + 1
    res = dict(fill_w_px=int(fillW))
    if fillW < 60:
        res.update(status='too small', width_px=None, kept_scans=0, mode_scans=0)
        return res
    # fine crop, upsample 4x
    mg = int(0.35 * fillW) + 10
    X0, Y0 = max(0, bx0 - mg), max(0, by0 - mg)
    X1, Y1 = min(W, bx1 + mg + 1), min(H, by1 + mg + 1)
    crop = bgr[Y0:Y1, X0:X1]
    up = cv2.resize(crop, None, fx=UP, fy=UP, interpolation=cv2.INTER_LINEAR)  # linear: no ringing undershoot
    Yup = luma(up)
    mu, Yref2, _ = segment(up, (cx - X0) * UP + UP // 2, (cy - Y0) * UP + UP // 2)
    if mu is None:
        return dict(status='unreadable', reason='no fill (fine)')
    ys, xs = np.nonzero(mu)
    fillW = (xs.max() - xs.min() + 1) / UP
    res['fill_w_px'] = round(float(fillW), 2)
    if fillW < 60:
        res.update(status='too small', width_px=None, kept_scans=0, mode_scans=0)
        return res
    cnts, _ = cv2.findContours(mu.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    c = max(cnts, key=len)[:, 0, :].astype(np.float64)
    # smooth contour (circular) and resample by arc length
    sig = 2.0 * UP
    cs = np.stack([ndimage.gaussian_filter1d(c[:, k], sig, mode='wrap') for k in range(2)], 1)
    d = np.sqrt((np.diff(np.vstack([cs, cs[:1]]), axis=0) ** 2).sum(1))
    s = np.concatenate([[0], np.cumsum(d)])
    L = s[-1]
    t = np.arange(N_SCANS) * L / N_SCANS
    px = np.interp(t, s, np.append(cs[:, 0], cs[0, 0]))
    py = np.interp(t, s, np.append(cs[:, 1], cs[0, 1]))
    tx = np.gradient(np.concatenate([px[-2:], px, px[:2]]))[2:-2]
    ty = np.gradient(np.concatenate([py[-2:], py, py[:2]]))[2:-2]
    nn = np.hypot(tx, ty) + 1e-9
    # outward normal: check against mask
    nx, ny = ty / nn, -tx / nn
    test = bilinear(mu.astype(np.float32), px + nx * 3 * UP, py + ny * 3 * UP)
    if np.mean(test) > 0.5:
        nx, ny = -nx, -ny
    fillW_up = fillW * UP
    inside = 6 * UP
    outside = 0.25 * fillW_up + 8 * UP
    offs = np.arange(-inside, outside, STEP)
    i_edge = int(round(inside / STEP))
    Ys = ndimage.gaussian_filter(Yup, 0)  # no extra blur
    scans = []
    for k in range(N_SCANS):
        xs_ = px[k] + nx[k] * offs
        ys_ = py[k] + ny[k] * offs
        prof = bilinear(Yup, xs_, ys_)
        r = measure_scan(prof, i_edge, fillW_up)
        ang = np.degrees(np.arctan2(ny[k], nx[k]))  # image coords: +90 = straight down
        rec = dict(k=k, x=px[k] / UP + X0, y=py[k] / UP + Y0, nx=nx[k], ny=ny[k], ang=ang)
        drop = None
        if r is None or r['status'] in ('nodark', 'open'):
            drop = 'nodark'
            r = r or {}
        else:
            contrast = r['fill'] - r['dark']
            if contrast < 50:
                drop = 'contrast'
            elif r['dark'] > 0.55 * r['fill']:
                drop = 'darkratio'
        if drop is None and abs(((ang - 90) + 180) % 360 - 180) <= 40:
            drop = 'chin'
        # v2.2: only the lower side arcs (outward normal from horizontal to 50 deg below it)
        if drop is None and not (0.0 <= ang <= 50.0 or 130.0 <= ang <= 180.0 or ang == -180.0):
            drop = 'region'
        if drop is None and caption is not None and caption[0] <= rec['y'] <= caption[1]:
            drop = 'caption'
        if drop is None and r['status'] == 'merged':
            drop = 'merged'
        rec.update(fill=r.get('fill'), dark=r.get('dark'), width=r.get('width'), drop=drop,
                   x0=r.get('x0'), x1=r.get('x1'))
        if r.get('x0') is not None:
            rec['a_src'] = (offs[0] + r['x0'] * STEP) / UP
        if r.get('x1') is not None:
            rec['b_src'] = (offs[0] + r['x1'] * STEP) / UP
        scans.append(rec)
    kept = [sc for sc in scans if sc['drop'] is None]
    widths = [sc['width'] for sc in kept]
    mres = lowest_mode(widths)  # v2.2: lowest mode again
    val, cnt = mres[0], mres[1]
    res.update(kept_scans=len(kept), n_scans=N_SCANS,
               drops={k: sum(1 for sc in scans if sc['drop'] == k) for k in
                      ['nodark', 'contrast', 'darkratio', 'chin', 'region', 'caption', 'merged']})
    if val is None:
        res.update(status='unreadable', width_px=None, mode_scans=0)
    else:
        res.update(status='numeric', width_px=round(val, 2), mode_scans=cnt, mode_peak=round(mres[2], 3),
                   pct_of_fill=round(100 * val / fillW, 3))
    res['kept_widths_hist'] = np.histogram(widths, bins=np.arange(0, 120.5, 0.5))[0].tolist() if widths else []
    if debug:
        sel = mres[3]
        insel = set()
        if sel is not None:
            insel = {kept[i]['k'] for i in range(len(kept)) if sel[i]}
        dimg = up.copy()
        th = max(1, int(round(max(dimg.shape[:2]) / 1600)))
        for sc in scans:
            k = sc['k']
            p0 = (px[k] + nx[k] * offs[0], py[k] + ny[k] * offs[0])
            if sc.get('b_src') is not None:
                e = sc['b_src'] * UP
            else:
                e = offs[-1]
            p1 = (px[k] + nx[k] * e, py[k] + ny[k] * e)
            col = (0, 0, 255) if sc['drop'] else ((0, 255, 0) if k in insel else (255, 160, 0))
            if sc['drop'] in ('chin', 'region'):
                col = (128, 128, 128)
            cv2.line(dimg, (int(p0[0]), int(p0[1])), (int(p1[0]), int(p1[1])), col, th)
            if sc.get('a_src') is not None:
                a = sc['a_src'] * UP
                cv2.circle(dimg, (int(px[k] + nx[k] * a), int(py[k] + ny[k] * a)), th, (255, 0, 255), -1)
            if sc.get('b_src') is not None and sc['drop'] in (None, 'merged') and sc['b_src'] * UP < offs[-1]:
                b = sc['b_src'] * UP
                cv2.circle(dimg, (int(px[k] + nx[k] * b), int(py[k] + ny[k] * b)), th, (0, 255, 255), -1)
        cv2.putText(dimg, '%s w=%s kept=%d mode=%d fillW=%.1f' % (res['status'], res.get('width_px'),
                    len(kept), res.get('mode_scans', 0), fillW), (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.2 * th,
                    (0, 0, 255), 2 * th)
        sc_ = min(1.0, 1600 / max(dimg.shape[:2]))
        dimg = cv2.resize(dimg, None, fx=sc_, fy=sc_, interpolation=cv2.INTER_AREA)
        cv2.imwrite(debug, dimg, [cv2.IMWRITE_JPEG_QUALITY, 90])
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('video'); ap.add_argument('frame', type=int)
    ap.add_argument('cx', type=int); ap.add_argument('cy', type=int)
    ap.add_argument('--base', type=int, default=0)
    ap.add_argument('--json'); ap.add_argument('--debug')
    ap.add_argument('--caption', default=None, help='y0,y1 caption band in source px')
    ap.add_argument('--image', default=None, help='use pre-extracted frame image instead of decoding')
    a = ap.parse_args()
    idx = a.frame - a.base
    bgr = cv2.imread(a.image) if a.image else read_frame(a.video, idx)
    cap = tuple(float(v) for v in a.caption.split(',')) if a.caption else None
    res = run(bgr, a.cx, a.cy, cap, a.debug)
    res.update(video=a.video, frame_index0=idx, cx=a.cx, cy=a.cy)
    out = json.dumps(res, indent=1, default=float)
    if a.json:
        open(a.json, 'w').write(out)
    print(json.dumps({k: res.get(k) for k in ['status', 'width_px', 'fill_w_px', 'kept_scans', 'mode_scans', 'drops']}, default=float))


if __name__ == '__main__':
    main()
