#!/usr/bin/env python3
"""Head outline width, definitions v2 section 1 + amendments v2.1, v2.2 and v2.3 (measurer B).

outline.py <video> <frame> <cx> <cy> --base 0|1 --caption y0,y1 --json out.json --debug out.jpg
"""
import argparse, json, math, sys
import numpy as np
import cv2
from scipy.ndimage import gaussian_filter1d, map_coordinates

N_SCANS = 720          # scans placed uniformly by arc length on the fill edge (>= 72)
STEP = 0.25            # sample step in source px (= 4x upsampling, bilinear: no ringing)
INNER = 6.0            # px of profile inside the fill edge
TANG = (-1.0, -0.5, 0.0, 0.5, 1.0)  # tangential offsets averaged (noise only, no radial blur)


def read_frame(video, frame, base):
    cap = cv2.VideoCapture(video)
    idx = frame - base
    cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
    ok, img = cap.read()
    if not ok:
        raise SystemExit('cannot read frame %d' % idx)
    return img


def _region(sm, L, seed, tol, Lmin=None):
    """flood fill (floating range) from seed, blocked by dark ink pixels; small bridges cut by an
    opening; holes (eyes, mouth, nose) filled."""
    H, W = L.shape
    sx, sy = seed
    sl = float(L[sy, sx])
    Lb = L if Lmin is None else Lmin
    barrier = ((Lb < 0.6 * sl) & (Lb < sl - 50)).astype(np.uint8)
    mask = np.zeros((H + 2, W + 2), np.uint8)
    mask[1:-1, 1:-1] = barrier
    cv2.floodFill(sm, mask, (sx, sy), (0, 0, 0), (tol,) * 3, (tol,) * 3,
                  4 | cv2.FLOODFILL_MASK_ONLY | (2 << 8))
    raw = (mask[1:-1, 1:-1] == 2).astype(np.uint8)
    op = cv2.morphologyEx(raw, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
    n, lab = cv2.connectedComponents(op, connectivity=4)
    if n < 2:
        return raw, None
    k = lab[sy, sx]
    if k == 0:
        ys, xs = np.nonzero(op)
        j = np.argmin((xs - sx) ** 2 + (ys - sy) ** 2)
        k = lab[ys[j], xs[j]]
    comp = (lab == k).astype(np.uint8)
    # cut protrusions narrower than ~6 % of the region size (max 15 px) (leaks through gaps in the ink into poles, glare):
    # open with a 15 px disc, keep the part holding the seed, then restore the original edge
    # within 15 px of that part
    ys_, xs_ = np.nonzero(comp)
    ksz = int(np.clip(0.06 * min(np.ptp(xs_) + 1, np.ptp(ys_) + 1), 3, 15)) | 1
    K = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (ksz, ksz))
    big = cv2.morphologyEx(comp, cv2.MORPH_OPEN, K)
    nb, labb = cv2.connectedComponents(big, connectivity=4)
    if nb >= 2:
        if labb[sy, sx] > 0:
            kb = labb[sy, sx]
        else:
            ys, xs = np.nonzero(big)
            j = np.argmin((xs - sx) ** 2 + (ys - sy) ** 2)
            kb = labb[ys[j], xs[j]]
        comp = comp & cv2.dilate((labb == kb).astype(np.uint8), K)
        n2, lab2 = cv2.connectedComponents(comp, connectivity=4)
        sizes = np.bincount(lab2.ravel()); sizes[0] = 0
        comp = (lab2 == np.argmax(sizes)).astype(np.uint8)
    cnts, _ = cv2.findContours(comp, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    c = max(cnts, key=cv2.contourArea)
    filled = np.zeros_like(comp)
    cv2.drawContours(filled, [c], -1, 1, -1)
    return raw, (filled, c, sl)


def _quality(filled, c, L, sl):
    """fraction of the fill boundary that has a dark (ink) pixel within 3 px, and solidity."""
    dark = (L < 0.6 * sl).astype(np.uint8)
    near = cv2.dilate(dark, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    pts = c[:, 0, :]
    inkfrac = float(near[pts[:, 1], pts[:, 0]].mean())
    area = cv2.contourArea(c)
    hull = cv2.contourArea(cv2.convexHull(c))
    sol = area / hull if hull > 0 else 0
    return inkfrac, sol


def segment_fill(img, cx, cy, search=80, tol=10):
    """Skin fill: connected, fairly uniform region bounded by ink, containing the centre (after hole
    filling) or, failing that, the nearest such region within `search` px. Returns
    (mask, seed, info) with mask None when no fill is found."""
    H0, W0 = img.shape[:2]
    R = 650
    X0, Y0 = max(0, cx - R), max(0, cy - R)
    X1, Y1 = min(W0, cx + R), min(H0, cy + R)
    sm = cv2.medianBlur(img[Y0:Y1, X0:X1], 5)
    L = cv2.cvtColor(sm, cv2.COLOR_BGR2GRAY).astype(np.float32)
    # ink barrier from the unblurred luma, thickened by a 3x3 minimum so thin or broken
    # (compressed) ink lines still close the fill
    Lmin = cv2.erode(cv2.cvtColor(img[Y0:Y1, X0:X1], cv2.COLOR_BGR2GRAY), np.ones((3, 3), np.uint8)).astype(np.float32)
    lx, ly = cx - X0, cy - Y0
    H, W = L.shape
    seeds = []
    for r in range(0, search + 1, 8):
        nang = max(1, int(2 * np.pi * r / 8))
        for a in np.linspace(0, 2 * np.pi, nang, endpoint=False):
            x, y = int(round(lx + r * np.cos(a))), int(round(ly + r * np.sin(a)))
            if 0 <= x < W and 0 <= y < H:
                seeds.append((x, y))
    covered = np.zeros((H, W), np.uint8)
    cands = []
    for (x, y) in seeds:
        if covered[y, x]:
            continue
        if Lmin[y, x] < 0.6 * L[y, x]:
            continue
        raw, reg = _region(sm.copy(), L, (x, y), tol, Lmin)
        if reg is None:
            continue
        filled, c, sl = reg
        ys, xs = np.nonzero(filled)
        fw = int(xs.max() - xs.min() + 1)
        fh = int(ys.max() - ys.min() + 1)
        if fw < 12 or fh < 12 or fw > 0.9 * W or fh > 0.9 * H:
            continue
        inkfrac, sol = _quality(filled, c, L, sl)
        if inkfrac < 0.6 or sol < 0.55:
            if raw.sum() < 400:
                covered |= raw
            continue
        covered |= filled   # only a valid fill masks later seeds
        contains = bool(filled[ly, lx]) if (0 <= lx < W and 0 <= ly < H) else False
        d = float(np.min(np.hypot(xs - lx, ys - ly)))
        cands.append(dict(box=(xs.min(), ys.min(), xs.max(), ys.max()), filled=filled, seed=(x + X0, y + Y0), area=int(filled.sum()), fw=fw,
                          contains=contains, dist=d, cdist=float(np.hypot(xs.mean() - lx, ys.mean() - ly)), inkfrac=inkfrac, sol=sol))
    info = dict(n_candidates=len(cands))
    if not cands:
        return None, None, info
    inside = [c for c in cands if c['contains']]
    # the head fill is the largest valid region whose bounding box holds the centre point
    # (an eye white, monocle or glasses lens that holds the centre lies inside the face's box)
    boxed = [c for c in cands if c['box'][0] <= lx <= c['box'][2] and c['box'][1] <= ly <= c['box'][3]]
    if boxed:
        # largest fill whose box holds the centre AND whose centroid lies near that centre
        # (within 0.35 x its width); this skips a large neighbour (moon, hat) the head overlaps
        # and an eye white / monocle that is smaller than the face
        best = None
        for c in sorted(boxed, key=lambda c: -c['area']):
            if c['cdist'] <= 0.35 * c['fw']:
                best = c
                break
        if best is None:
            best = min(boxed, key=lambda c: c['cdist'] / c['fw'])
        info['centre_on_fill'] = bool(best['contains'])
        if not best['contains']:
            info['note'] = 'centre not on fill pixel (eye/glasses/feature); fill box holds centre'
    else:
        best = min(cands, key=lambda c: (c['dist'], -c['area']))
        info['centre_on_fill'] = False
        info['moved_px'] = round(best['dist'], 1)
        info['note'] = 'centre outside every fill; nearest fill within %d px taken' % search
    info.update(inkfrac=round(best['inkfrac'], 3), solidity=round(best['sol'], 3))
    full = np.zeros((H0, W0), np.uint8)
    full[Y0:Y1, X0:X1] = best['filled'] * 255
    return full, best['seed'], info


def edge_points(filled):
    cnts, _ = cv2.findContours(filled, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    c = max(cnts, key=cv2.contourArea)[:, 0, :].astype(float)
    # smooth contour coordinates (closed) to get stable normals
    s = 3.0
    xs = gaussian_filter1d(c[:, 0], s, mode='wrap')
    ys = gaussian_filter1d(c[:, 1], s, mode='wrap')
    seg = np.hypot(np.diff(xs, append=xs[0]), np.diff(ys, append=ys[0]))
    cum = np.concatenate([[0], np.cumsum(seg)])
    L = cum[-1]
    t = np.arange(N_SCANS) * L / N_SCANS
    xx = np.interp(t, cum, np.append(xs, xs[0]))
    yy = np.interp(t, cum, np.append(ys, ys[0]))
    # tangent by central difference on the resampled closed curve
    tx = np.roll(xx, -1) - np.roll(xx, 1)
    ty = np.roll(yy, -1) - np.roll(yy, 1)
    n = np.hypot(tx, ty)
    tx /= n; ty /= n
    nx, ny = ty, -tx
    # orient outward: point away from the fill (test the mask)
    H, W = filled.shape
    px = np.clip((xx + 3 * nx).round().astype(int), 0, W - 1)
    py = np.clip((yy + 3 * ny).round().astype(int), 0, H - 1)
    inside = filled[py, px] > 0
    flip = np.where(inside, -1.0, 1.0)
    # use majority orientation (curve is consistently oriented)
    sgn = 1.0 if (flip > 0).mean() >= 0.5 else -1.0
    nx *= sgn; ny *= sgn
    # snap each point to the true mask boundary along the normal (last fill pixel centre)
    ex, ey = [], []
    for i in range(N_SCANS):
        best = 0.0
        for d in np.arange(-4, 4.01, 0.25):
            qx = int(round(xx[i] + d * nx[i])); qy = int(round(yy[i] + d * ny[i]))
            if 0 <= qx < W and 0 <= qy < H and filled[qy, qx]:
                best = d
        ex.append(xx[i] + best * nx[i]); ey.append(yy[i] + best * ny[i])
    return np.array(ex), np.array(ey), nx, ny


def first_cross(p, start, stop, level, direction):
    """first index position (fractional) going from start in direction where p crosses level."""
    i = start
    while 0 <= i + direction < len(p) and (i - stop) * direction < 0:
        a, b = p[i], p[i + direction]
        if (a - level) * (b - level) <= 0 and a != b:
            return i + direction * (a - level) / (a - b)
        i += direction
    return None


def _fixed_point(p, ps, fill, L, a0, lim, w):
    """v2.3: iterate ink level L = median of the dark run (contiguous samples below the inner half
    level, from the inner crossing), the run ending at the far plateau (first >= 2 px stretch at
    least 12 above L that has stopped rising). Returns (L, a, k) or None if no plateau."""
    for _ in range(30):
        hin = 0.5 * (fill + L)
        a = None
        for i in range(a0, len(p)):
            if p[i] < hin:
                a = i
                break
        if a is None:
            return None
        k = None
        for j in range(a + 1, min(lim, len(p) - w - 1)):
            seg = ps[j:j + w + 1]
            if seg.min() >= L + 12 and seg.max() - seg[0] <= 2.0 and seg[-1] - seg[0] <= 1.5:
                k = j
                break
        if k is None:
            return None
        e = a
        while e < k and p[e] < hin:
            e += 1
        run = p[a:e]
        if len(run) == 0:
            return None
        Ln = float(np.median(run))
        if abs(Ln - L) < 0.25:
            return Ln, a, k
        L = Ln
    return L, a, k


def scan(gray, x0, y0, nx, ny, maxlen):
    """Measure one scan (definition v2.3). Returns dict with width or drop reason."""
    out_len = maxlen + 6.0
    r = np.arange(-INNER, out_len + 1e-9, STEP)
    tx, ty = -ny, nx
    acc = np.zeros_like(r)
    for o in TANG:
        X = x0 + r * nx + o * tx
        Y = y0 + r * ny + o * ty
        acc += map_coordinates(gray, [Y, X], order=1, mode='nearest')
    p = acc / len(TANG)
    i0 = int(round(INNER / STEP))            # index of the edge point
    fill = float(np.median(p[0:i0 - int(2.0 / STEP) + 1]))   # fill luma: 6..2 px inside
    ps = gaussian_filter1d(p, 0.5 / STEP)   # light smoothing, for the plateau test only
    w = int(2.0 / STEP)
    a0 = max(0, i0 - int(2 / STEP))
    lim = i0 + int(maxlen / STEP)
    res = dict(fill=fill)
    # minimum of the first dark descent next to the fill (the iteration's start)
    runmin, k = p[a0], a0
    while k < len(p):
        if p[k] < runmin:
            runmin = p[k]
        if p[k] > runmin + 12 and runmin < fill - 25:
            break
        k += 1
    if runmin >= fill - 25:
        res['drop'] = 'contrast'; res['ink'] = float(runmin); return res, p
    # v2.3 ink level = median of the dark run, iterated to stability. Because the run may end at a
    # far plateau inside it (a step >= 12 above the ink level), several self-consistent levels can
    # exist (e.g. one on the edge undershoot alone, one on the whole ink). The iteration is started
    # from the minimum and from every level up to the median of the whole below-half-level run
    # (3-level steps); the highest self-consistent level that has a far plateau is the ink level,
    # so undershoot samples never set the level when the ink body is part of the run.
    hin0 = 0.5 * (fill + runmin)
    i = a0
    while i < len(p) and p[i] >= hin0:
        i += 1
    e = i
    while e < len(p) and p[e] < hin0:
        e += 1
    top = float(np.median(p[i:e])) if e > i else float(runmin)
    starts = list(np.arange(float(runmin), max(top, float(runmin)) + 3.0, 3.0))
    fps = []
    for L0 in starts:
        fp = _fixed_point(p, ps, fill, L0, a0, lim, w)
        if fp is not None:
            fps.append(fp)
    if not fps:
        res['drop'] = 'merged_noplateau'; res['ink'] = float(runmin); return res, p
    L, a, kp = max(fps, key=lambda t: t[0])     # highest self-consistent ink level
    res['ink'] = L
    res['dark'] = L
    if fill - L < 50:
        res['drop'] = 'contrast'; return res, p
    if L > 0.55 * fill:
        res['drop'] = 'darkness'; return res, p
    far = float(np.median(p[kp:kp + int(3.0 / STEP) + 1]))
    res['far'] = far
    if far - L < 12:
        res['drop'] = 'merged_far'; return res, p
    hin = 0.5 * (fill + L)
    hout = 0.5 * (L + far)
    # inner crossing: descent through hin at a
    ca = (a - 1) + (p[a - 1] - hin) / (p[a - 1] - p[a]) if a > 0 and p[a - 1] != p[a] else float(a)
    # outer crossing: last rise through hout before the plateau
    j = kp
    while j > a and p[j] >= hout:
        j -= 1
    if j <= a and p[j] >= hout:
        res['drop'] = 'nocross'; return res, p
    cb = j + (hout - p[j]) / (p[j + 1] - p[j]) if p[j + 1] != p[j] else float(j)
    width = (cb - ca) * STEP
    res['inner'] = (ca - i0) * STEP
    res['outer'] = (cb - i0) * STEP
    res['width'] = round(width * 4) / 4.0
    if width > maxlen:
        res['drop'] = 'run_long'; return res, p
    return res, p


def lowest_mode(ws):
    ws = np.asarray(ws, float)
    n = len(ws)
    if n == 0:
        return None, []
    grid = np.arange(ws.min() - 3, ws.max() + 3, 0.01)
    dens = np.exp(-0.5 * ((grid[:, None] - ws[None, :]) / 0.75) ** 2).sum(1)
    peaks = [i for i in range(1, len(grid) - 1) if dens[i] >= dens[i - 1] and dens[i] > dens[i + 1]]
    for i in peaks:  # ascending width
        m = grid[i]
        sel = np.abs(ws - m) <= 1.5
        if sel.sum() >= 8 and sel.sum() >= 0.15 * n:
            return float(np.median(ws[sel])), sel
    return None, []


def measure(img, cx, cy, caption=None, debug=None):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float64)
    filled, seed, sinfo = segment_fill(img, cx, cy)
    if filled is None:
        return dict(status='no fill', width_px=None, fill_w_px=None, kept_scans=0, mode_scans=0,
                    seg=sinfo, fill_centre=None)
    ys, xs = np.nonzero(filled)
    fill_w = int(xs.max() - xs.min() + 1)
    result = dict(fill_w_px=fill_w, seed=list(seed), seg=sinfo,
                  fill_centre=[round(float(xs.mean()), 1), round(float(ys.mean()), 1)])
    if fill_w < 60:
        result.update(status='too small', width_px=None, kept_scans=0, mode_scans=0)
        return result
    maxlen = 0.25 * fill_w
    ex, ey, nx, ny = edge_points(filled)
    scans = []
    for i in range(N_SCANS):
        # angle of the outward normal below horizontal (image y down)
        below = math.degrees(math.atan2(ny[i], abs(nx[i])))
        s = dict(x=float(ex[i]), y=float(ey[i]), nx=float(nx[i]), ny=float(ny[i]), below=below)
        if below > 50.0:
            s['drop'] = 'chin' if below >= 50.0 else 'region'
        elif below < 0.0:
            s['drop'] = 'region'
        elif caption and caption[0] <= ey[i] <= caption[1]:
            s['drop'] = 'caption'
        else:
            r, _ = scan(gray, ex[i], ey[i], nx[i], ny[i], maxlen)
            s.update(r)
        scans.append(s)
    kept = [s for s in scans if 'drop' not in s]
    ws = [s['width'] for s in kept]
    val, sel = lowest_mode(ws)
    for s, f in zip(kept, sel if len(sel) else [False] * len(kept)):
        s['in_mode'] = bool(f)
    reasons = {}
    for s in scans:
        reasons[s.get('drop', 'kept')] = reasons.get(s.get('drop', 'kept'), 0) + 1
    result.update(kept_scans=len(kept), mode_scans=int(np.sum(sel)) if len(sel) else 0,
                  drop_counts=reasons, widths=sorted(ws))
    if val is None:
        result.update(status='unreadable', width_px=None)
    else:
        result.update(status='ok', width_px=round(val, 2), pct_of_fill=round(100 * val / fill_w, 3))
    if debug:
        draw_debug(img, filled, scans, result, debug, cx, cy)
    return result


def draw_debug(img, filled, scans, result, path, cx, cy):
    x0, y0, w, h = cv2.boundingRect(filled)
    pad = int(0.35 * w) + 10
    H, W = img.shape[:2]
    X0, Y0 = max(0, x0 - pad), max(0, y0 - pad)
    X1, Y1 = min(W, x0 + w + pad), min(H, y0 + h + pad)
    crop = img[Y0:Y1, X0:X1]
    S = max(1, int(round(900 / max(crop.shape[:2]))))
    S = min(S, 8)
    big = cv2.resize(crop, None, fx=S, fy=S, interpolation=cv2.INTER_NEAREST)
    for s in scans:
        if s.get('drop') in ('region', 'chin'):
            continue
        a = (s['x'] - X0 + 0.5) * S, (s['y'] - Y0 + 0.5) * S
        if 'drop' in s:
            col = (0, 0, 255)
            e = (a[0] + 4 * s['nx'] * S, a[1] + 4 * s['ny'] * S)
            cv2.line(big, (int(a[0]), int(a[1])), (int(e[0]), int(e[1])), col, 1)
            continue
        col = (0, 255, 0) if s.get('in_mode') else (255, 160, 0)
        p1 = (a[0] + s['inner'] * s['nx'] * S, a[1] + s['inner'] * s['ny'] * S)
        p2 = (a[0] + s['outer'] * s['nx'] * S, a[1] + s['outer'] * s['ny'] * S)
        cv2.line(big, (int(p1[0]), int(p1[1])), (int(p2[0]), int(p2[1])), col, 1)
        cv2.circle(big, (int(p1[0]), int(p1[1])), 1, (255, 0, 255), -1)
        cv2.circle(big, (int(p2[0]), int(p2[1])), 1, (0, 255, 255), -1)
    txt = '%s w=%s fillw=%d kept=%d mode=%d' % (result['status'], result.get('width_px'),
                                                 result['fill_w_px'], result['kept_scans'], result['mode_scans'])
    cv2.putText(big, txt, (5, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 3)
    cv2.putText(big, txt, (5, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 1)
    cv2.imwrite(path, big)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('video'); ap.add_argument('frame', type=int)
    ap.add_argument('cx', type=float); ap.add_argument('cy', type=float)
    ap.add_argument('--base', type=int, default=0)
    ap.add_argument('--caption', default=None)
    ap.add_argument('--json', default=None)
    ap.add_argument('--debug', default=None)
    a = ap.parse_args()
    cap = None
    if a.caption:
        cap = tuple(float(v) for v in a.caption.split(','))
    img = read_frame(a.video, a.frame, a.base)
    res = measure(img, int(round(a.cx)), int(round(a.cy)), cap, a.debug)
    res.update(video=a.video, frame=a.frame, base=a.base, cx=a.cx, cy=a.cy, caption=a.caption)
    s = json.dumps(res)
    if a.json:
        open(a.json, 'w').write(s)
    print(json.dumps({k: res[k] for k in ('status', 'width_px', 'fill_w_px', 'kept_scans', 'mode_scans')}))


if __name__ == '__main__':
    main()
