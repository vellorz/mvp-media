#!/usr/bin/env python3
"""asset_track.py - library: method A (sparse LK similarity + NCC fallback, camA) and method B (dense Farneback flow, camB)
asset trackers, plus the shared field derivation of PREREGISTERED_derivations.md. All px returned at 1080 W."""
import math, csv, numpy as np, cv2
W, H = 540, 960; K = 2.0   # 540 -> 1080 px factor

def load_cam(path, n):
    """per frame f (1-based) the 2x3 transform frame f-1 -> frame f at 540x960."""
    C = {f: np.array([[1., 0, 0], [0, 1., 0]]) for f in range(1, n+2)}
    for r in csv.DictReader(open(path)):
        f = int(r['frame']); s = float(r['scale']); rot = float(r['rot'])
        M = cv2.getRotationMatrix2D((W/2, H/2), -rot, s); M[0, 2] += float(r['tx'])*W/100; M[1, 2] += float(r['ty'])*W/100
        C[f] = M
    return C

def h3(M): return np.vstack([M, [0, 0, 1]])
def apply(M, p): return M[:, :2] @ np.asarray(p, float) + M[:, 2]
def sim_params(M):
    s = math.hypot(M[0, 0], M[1, 0]); th = math.degrees(math.atan2(M[1, 0], M[0, 0])); return s, th

class Frames:
    def __init__(self, folder): self.d = folder; self.c = {}
    def __call__(self, f):
        if f not in self.c:
            im = cv2.imread(f'{self.d}/f{f:04d}.jpg', cv2.IMREAD_GRAYSCALE)
            if im is None: return None
            self.c[f] = im
        return self.c[f]

def _rel(Tobj, Ccam, c):
    """object transform and camera transform for the same frame step; returns relative dp (px 540), dlns, dth(deg)."""
    so, to = sim_params(Tobj); sc, tc = sim_params(Ccam)
    dp = apply(Tobj, c) - apply(Ccam, c)
    return dp, math.log(max(so, 1e-6)) - math.log(max(sc, 1e-6)), ((to - tc + 180) % 360) - 180

def _box_mask(c, hw, hh, S, TH, margin=1.0):
    pts = np.array([[-hw, -hh], [hw, -hh], [hw, hh], [-hw, hh]])*margin*S
    a = math.radians(TH); R = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
    P = (pts @ R.T + c).astype(np.int32); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [P], 255); return m

def _patch(g, c, hw, hh, S, TH, n=16):
    """patch of the oriented box resampled to n x n"""
    a = math.radians(TH); ca, sa = math.cos(a), math.sin(a); sx = 2*hw*S/n; sy = 2*hh*S/n
    M = np.array([[ca*sx, -sa*sy, 0], [sa*sx, ca*sy, 0]]); M[:, 2] = c - M[:, :2] @ np.array([n/2, n/2])
    return cv2.warpAffine(g, M, (n, n), flags=cv2.INTER_AREA | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)

def _rot_refine(g0, g1, c, hw, hh, S, M):
    """rotated-template search: the box patch of g0 rotated by -45..45 deg (1 deg, then 0.25 deg) is matched (NCC, with free
    translation +-10 px) in g1 around the LK prediction; replaces the LK rotation when it explains the next frame better
    (aperture problem: a spinning outline maps onto itself under LK)."""
    r = int(max(hw, hh)*S*0.9)
    if r < 6 or r > 120: return M
    cn = apply(M, c); s0, th0 = sim_params(M); pad = 10
    A = cv2.getRotationMatrix2D((float(cn[0]), float(cn[1])), 0, 1.0); A[:, 2] += np.array([r+pad, r+pad]) - cn
    tgt = cv2.warpAffine(g1, A, (2*(r+pad), 2*(r+pad)), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    def tpl(a):
        B = cv2.getRotationMatrix2D((float(c[0]), float(c[1])), -a, s0); B[:, 2] += np.array([r, r]) - c
        return cv2.warpAffine(g0, B, (2*r, 2*r), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    def score(a):
        res = cv2.matchTemplate(tgt, tpl(a), cv2.TM_CCOEFF_NORMED); _, mv, _, ml = cv2.minMaxLoc(res); return mv, ml
    base = score(th0)[0]; cand = {a: score(a) for a in range(-45, 46, 1)}; best = max(cand, key=lambda k: cand[k][0]); bs, bl = cand[best]
    for a in np.arange(best-0.75, best+0.76, 0.25):
        v, l = score(float(a))
        if v > bs: bs, best, bl = v, float(a), l
    if bs - base > 0.03 and bs > 0.5:
        R = cv2.getRotationMatrix2D((float(c[0]), float(c[1])), -best, s0)
        R[:, 2] += (cn + np.array(bl) - pad) - c   # centre lands at the matched position
        return R
    return M

def _stepA(g0, g1, c, hw, hh, S, TH, vp=(0.0, 0.0)):
    m = _box_mask(c, hw, hh, S, TH); vp = np.asarray(vp, np.float32)
    for q in (0.05, 0.01):
        pts = cv2.goodFeaturesToTrack(g0, 200, q, 3, mask=m)
        if pts is not None and len(pts) >= 6: break
    if pts is not None and len(pts) >= 6:
        for guess in ((vp,) if np.linalg.norm(vp) < 2 else (vp, np.zeros(2, np.float32))):
            p1 = (pts + guess.reshape(1, 1, 2)).astype(np.float32)
            p1, st, _ = cv2.calcOpticalFlowPyrLK(g0, g1, pts, p1, winSize=(21, 21), maxLevel=4, flags=cv2.OPTFLOW_USE_INITIAL_FLOW)
            p0b, stb, _ = cv2.calcOpticalFlowPyrLK(g1, g0, p1, pts.copy(), winSize=(21, 21), maxLevel=4, flags=cv2.OPTFLOW_USE_INITIAL_FLOW)
            ok = (st.ravel() == 1) & (stb.ravel() == 1) & (np.linalg.norm((p0b-pts).reshape(-1, 2), axis=1) < 1.0)
            if ok.sum() >= 6:
                M, inl = cv2.estimateAffinePartial2D(pts[ok], p1[ok], method=cv2.RANSAC, ransacReprojThreshold=1.0, maxIters=2000)
                if M is not None and inl.sum() >= max(5, 0.3*ok.sum()): return _rot_refine(g0, g1, c, hw, hh, S, M), 1.0, 'lk'
    # NCC template fallback (translation only), search centred on the predicted position
    x0, y0 = int(max(c[0]-hw*S, 0)), int(max(c[1]-hh*S, 0)); x1, y1 = int(min(c[0]+hw*S, W)), int(min(c[1]+hh*S, H))
    if x1-x0 < 6 or y1-y0 < 6: return None, 0, 'lost'
    tpl = g0[y0:y1, x0:x1]; mx = int(max(3*hw*S, 40)); my = int(max(3*hh*S, 40))
    X0, Y0 = max(int(x0+vp[0])-mx, 0), max(int(y0+vp[1])-my, 0); X1, Y1 = min(int(x1+vp[0])+mx, W), min(int(y1+vp[1])+my, H)
    reg = g1[Y0:Y1, X0:X1]
    if reg.shape[0] < tpl.shape[0] or reg.shape[1] < tpl.shape[1]: return None, 0, 'lost'
    if tpl.std() < 2: return np.array([[1., 0, 0], [0, 1., 0]]), 1.0, 'flat'
    r = cv2.matchTemplate(reg, tpl, cv2.TM_CCOEFF_NORMED); _, mv, _, ml = cv2.minMaxLoc(r)
    dx, dy = X0+ml[0]-x0, Y0+ml[1]-y0
    return _rot_refine(g0, g1, c, hw, hh, S, np.array([[1., 0, dx], [0, 1., dy]])), mv, 'ncc'

def _stepB(g0, g1, Ccam, c, hw, hh, S, TH, vp=(0.0, 0.0)):
    """dense Farneback flow in the region (g1 pre-shifted by the previous object displacement), relative to the camera;
    object pixels = box pixels with |relative flow| > 0.5 px; median + LSQ similarity on them."""
    vp = np.asarray(vp, float); sh = np.round(vp).astype(int) if np.linalg.norm(vp) >= 3 else np.zeros(2, int)
    mx, my = hw*S*1.6+10, hh*S*1.6+10
    x0, y0 = int(max(c[0]-mx, 0)), int(max(c[1]-my, 0)); x1, y1 = int(min(c[0]+mx, W)), int(min(c[1]+my, H))
    if x1-x0 < 10 or y1-y0 < 10: return None
    X0, Y0, X1, Y1 = x0+sh[0], y0+sh[1], x1+sh[0], y1+sh[1]
    if X0 < 0 or Y0 < 0 or X1 > W or Y1 > H: sh = np.zeros(2, int); X0, Y0, X1, Y1 = x0, y0, x1, y1
    fl = cv2.calcOpticalFlowFarneback(g0[y0:y1, x0:x1], g1[Y0:Y1, X0:X1], None, 0.5, 5, 25, 4, 7, 1.5, 0)
    fl = fl + sh.astype(np.float32)
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    P = np.stack([xx, yy], -1); Pc = P @ Ccam[:, :2].T + Ccam[:, 2]; rel = (P + fl) - Pc
    inbox = _box_mask(c, hw, hh, S, TH, 1.0)[y0:y1, x0:x1] > 0
    mag = np.linalg.norm(rel, axis=-1); mov = inbox & (mag > 0.8)
    if inbox.sum() < 10: return None
    frac = float(mov.sum()/inbox.sum())
    if frac < 0.15: return np.zeros(2), 0.0, 0.0, frac   # flow noise on a resting object (known-answer: drift at rest)
    med = np.median(rel[mov], axis=0)
    ev = cv2.cornerMinEigenVal(g0[y0:y1, x0:x1], 5); cm = mov & (ev > max(np.percentile(ev[inbox], 80), 1e-3))
    use = cm if cm.sum() >= 12 else mov   # aperture problem: edge pixels only give normal flow (no rotation)
    pts = P[use]; r = rel[use]
    q = pts - c; A = np.zeros((2*len(q), 4)); A[0::2, 0] = q[:, 0]; A[0::2, 1] = -q[:, 1]; A[0::2, 2] = 1
    A[1::2, 0] = q[:, 1]; A[1::2, 1] = q[:, 0]; A[1::2, 3] = 1
    sol, *_ = np.linalg.lstsq(A, r.reshape(-1), rcond=None); a, b = sol[0], sol[1]
    return med, math.log(max(math.hypot(1+a, b), 1e-6)), math.degrees(math.atan2(b, 1+a)), frac

def ring_cam(g0, g1, c, hw, hh, S, TH, fallback):
    """method C camera: similarity of the LOCAL background = features in a ring (box x2.2 minus box x1.15) around the object,
    LK + RANSAC; falls back to the global camera row when fewer than 8 inliers (parallax-safe compensation at the object's depth)."""
    outer = _box_mask(c, hw, hh, S, TH, 2.2); inner = _box_mask(c, hw, hh, S, TH, 1.15); ring = cv2.subtract(outer, inner)
    ring[int(.655*H):int(.745*H), :] = 0
    pts = cv2.goodFeaturesToTrack(g0, 300, 0.01, 5, mask=ring)
    if pts is None or len(pts) < 10: return fallback
    p1, st, _ = cv2.calcOpticalFlowPyrLK(g0, g1, pts, None, winSize=(21, 21), maxLevel=4); ok = st.ravel() == 1
    if ok.sum() < 10: return fallback
    M, inl = cv2.estimateAffinePartial2D(pts[ok], p1[ok], method=cv2.RANSAC, ransacReprojThreshold=1.0, maxIters=2000)
    if M is None or inl.sum() < 8: return fallback
    return M

def track(method, F, cam, fa, fb, kf, box):
    if method == 'B': return track_dd(F, cam, fa, fb, kf, box)
    """box = [x0,y0,x1,y1] at 540 on frame kf. Returns dict of per-frame arrays over [fa..fb] (lost frames truncated)."""
    hw, hh = (box[2]-box[0])/2, (box[3]-box[1])/2; c0 = np.array([(box[0]+box[2])/2, (box[1]+box[3])/2])
    res = {kf: dict(c=c0.copy(), X=np.zeros(2), LS=0.0, TH=0.0, a=0.0, q=1.0)}
    v_back = np.zeros(2)
    for direction in (-1, 1):
        c = c0.copy(); S = 1.0; THi = 0.0; X = np.zeros(2); LS = 0.0; TH = 0.0; ci = 0.0   # image-space pose: S, THi
        f = kf; vp = np.zeros(2) if direction == -1 else -v_back   # forward pass starts with the velocity seen backward
        while True:
            g = f + direction
            if g < fa or g > fb: break
            g0, g1 = F(f), F(g)
            if g0 is None or g1 is None: break
            Ccam = cam[g] if direction == 1 else cv2.invertAffineTransform(cam[f])
            if method == 'C': Ccam = ring_cam(g0, g1, c, hw, hh, S, THi, Ccam)
            if method in ('A', 'C'):
                T, qual, how = _stepA(g0, g1, c, hw, hh, S, THi, vp)
                if T is None or (how == 'ncc' and qual < 0.35): break
                dp, dls, dth = _rel(T, Ccam, c)
                so, to = sim_params(T); cn = apply(T, c); Sn = S*so; THn = THi+to
                # appearance residual: patch at g vs patch at f carried by T
                a = float(np.abs(_patch(g1, cn, hw, hh, Sn, THn) - _patch(g0, c, hw, hh, S, THi)).mean())
            else:
                rB = _stepB(g0, g1, Ccam, c, hw, hh, S, THi, vp)
                if rB is None: break
                med, dls, dth, frac = rB; dp = med
                cn = apply(Ccam, c) + med; sc, tc = sim_params(Ccam); Sn = S*sc*math.exp(dls); THn = THi + tc + dth
                Cw = Ccam; wp = cv2.warpAffine(g0, Cw, (W, H), borderMode=cv2.BORDER_REPLICATE)
                m = _box_mask(c if direction == 1 else cn, hw, hh, S, THi) > 0
                a = float(((np.abs(g1.astype(np.int16) - wp.astype(np.int16)) > 18) & m).sum()); qual = frac
            if not (0 <= cn[0] < W and 0 <= cn[1] < H): break
            X = X + dp; LS = LS + dls; TH = TH + dth   # pose at g = pose at f + relative step f->g (both directions)
            vp = cn - c
            if direction == -1 and f == kf: v_back = vp.copy()
            c, S, THi, f = cn, Sn, THn, g
            res[g] = dict(c=c.copy(), X=X.copy(), LS=LS, TH=TH, a=a, q=qual, S=S, THi=THi)
            if S < 0.15 or S > 8: break
    fr = sorted(res)
    return dict(frames=np.array(fr), c=np.array([res[f]['c'] for f in fr])*K, X=np.array([res[f]['X'] for f in fr])*K,
                LS=np.array([res[f]['LS'] for f in fr]), TH=np.array([res[f]['TH'] for f in fr]), a=np.array([res[f]['a'] for f in fr]),
                hw=hw*K, hh=hh*K, kf=kf, fa=fa, fb=fb, F=F, method=method, box=box,
                S=np.array([res[f].get('S', 1.0) for f in fr]), THi=np.array([res[f].get('THi', 0.0) for f in fr]))


def fm_rot(pa, pb):
    """Fourier-Mellin rotation (deg) from pa to pb (square float patches, same size): log-polar of the |FFT| (translation
    invariant), phase correlation along the angle axis. Valid for |rotation| < 90 deg."""
    n = pa.shape[0]; win = np.outer(np.hanning(n), np.hanning(n)).astype(np.float32)
    A = np.fft.fftshift(np.abs(np.fft.fft2((pa-pa.mean())*win))).astype(np.float32); B = np.fft.fftshift(np.abs(np.fft.fft2((pb-pb.mean())*win))).astype(np.float32)
    A, B = np.log1p(A), np.log1p(B); c = (n/2, n/2); Mx = n/2
    la = cv2.warpPolar(A, (n, 360), c, Mx, cv2.WARP_POLAR_LOG); lb = cv2.warpPolar(B, (n, 360), c, Mx, cv2.WARP_POLAR_LOG)
    (dx, dy), resp = cv2.phaseCorrelate(la[:, n//8:].astype(np.float64), lb[:, n//8:].astype(np.float64))
    ang = dy * 360.0/360
    ang = ((ang + 90) % 180) - 90
    return float(ang), float(resp)

def ori_rot(pa, pb):
    """rotation (deg) from pa to pb by circular cross-correlation of magnitude-weighted gradient-direction histograms
    (1 deg bins, signed directions, circular mask), mean removed so a round outline cancels. Returns (angle, peak sharpness)."""
    n = pa.shape[0]; yy, xx = np.mgrid[0:n, 0:n]; msk = ((xx-n/2)**2 + (yy-n/2)**2) <= (n/2)**2
    def hist(p):
        gx = cv2.Sobel(p, cv2.CV_32F, 1, 0, ksize=3); gy = cv2.Sobel(p, cv2.CV_32F, 0, 1, ksize=3)
        mag = np.hypot(gx, gy)[msk]; ang = (np.degrees(np.arctan2(gy, gx))[msk] + 360) % 360
        h = np.bincount(ang.astype(int) % 360, weights=mag, minlength=360)
        h = np.convolve(np.concatenate([h[-3:], h, h[:3]]), np.ones(7)/7, 'valid'); return h - h.mean()
    ha, hb = hist(pa), hist(pb)
    cc = np.real(np.fft.ifft(np.conj(np.fft.fft(ha))*np.fft.fft(hb)))
    k = int(np.argmax(cc)); sh = k if k <= 180 else k - 360
    if sh < -60 or sh > 60:
        cc2 = cc.copy(); idx = (np.arange(360) + 180) % 360 - 180; cc2[np.abs(idx) > 60] = -np.inf; k = int(np.argmax(cc2)); sh = k if k <= 180 else k-360
    sharp = float(cc[k] / (np.abs(cc).mean() + 1e-9))
    return float(sh), sharp

def track_dd(F, cam, fa, fb, kf, box, T=18):
    """Method B (v2): three-frame difference blob. Object at frame f = pixels that differ from BOTH the camera-warped f-1 and the
    camera-warped f+1 (|diff| > T), opened 3x3; the blob union nearest the predicted centre (previous + last step) is the
    object. Position = blob centroid; rotation = change of the blob's principal axis (only when elongation >= 1.5); scale = sqrt
    of the blob-area ratio (only when the blob is complete). At rest (blob < 5 % of the box) the object is carried by the camera."""
    hw, hh = (box[2]-box[0])/2, (box[3]-box[1])/2; c0 = np.array([(box[0]+box[2])/2, (box[1]+box[3])/2]); diag = math.hypot(hw, hh)
    ker = np.ones((3, 3), np.uint8); cache = {}
    def warp_k(f_src, f_dst):
        M = np.eye(3)
        if f_dst > f_src:
            for q in range(f_src+1, f_dst+1): M = h3(cam[q]) @ M
        else:
            for q in range(f_src, f_dst, -1): M = h3(cv2.invertAffineTransform(cam[q])) @ M
        return cv2.warpAffine(F(f_src), M[:2], (W, H), borderMode=cv2.BORDER_REPLICATE)
    def side(f, sgn, pred):
        """difference to the nearest DISTINCT neighbour on one side (k = 1, else 2: drawings held on twos)."""
        g = F(f).astype(np.int16); R = int(2.5*diag + 20)
        x0, y0, x1, y1 = int(max(pred[0]-R, 0)), int(max(pred[1]-R, 0)), int(min(pred[0]+R, W)), int(min(pred[1]+R, H))
        out = None
        for k in (1, 2):
            q = f + sgn*k
            if q < fa or q > fb or F(q) is None: break
            m = np.abs(g - warp_k(q, f).astype(np.int16)) > T
            if out is None: out = m
            if m[y0:y1, x0:x1].sum() >= 0.02*4*hw*hh: return m
        return out
    def dd(f, pred):
        m1 = side(f, -1, pred); m2 = side(f, 1, pred)
        if m1 is None and m2 is None: m = np.zeros((H, W), bool)
        elif m1 is None: m = m2
        elif m2 is None: m = m1
        else: m = m1 & m2
        m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, ker); return m, m1
    def blob(f, pred):
        m, m1 = dd(f, pred); R = int(2.5*diag + 20)
        x0, y0, x1, y1 = int(max(pred[0]-R, 0)), int(max(pred[1]-R, 0)), int(min(pred[0]+R, W)), int(min(pred[1]+R, H))
        if x1-x0 < 4 or y1-y0 < 4: return None, 0, None, 0.0
        sub = m[y0:y1, x0:x1]; n, lab, st, cen = cv2.connectedComponentsWithStats(sub, 8)
        keep = np.zeros_like(sub, bool)
        for k in range(1, n):
            cc = cen[k] + [x0, y0]
            if np.linalg.norm(cc - pred) <= 1.5*diag + 10: keep |= lab == k
        a_box = 4*hw*hh; area = keep.sum()
        app = float((m1[y0:y1, x0:x1].sum()) if m1 is not None else 0)
        if area < 0.02*a_box: return None, area, None, app
        ys, xs = np.nonzero(keep); cx, cy = xs.mean()+x0, ys.mean()+y0
        mu = np.cov(np.vstack([xs, ys])) if len(xs) > 2 else np.eye(2); ev, evec = np.linalg.eigh(mu)
        ang = math.degrees(math.atan2(evec[1, 1], evec[0, 1])) if ev[0] > 0 and ev[1]/max(ev[0], 1e-6) >= 2.25 else None
        return np.array([cx, cy]), area, ang, app
    res = {}
    for direction in (1, -1):
        c = c0.copy(); vp = np.zeros(2); f = kf; X = np.zeros(2); TH = 0.0; LS = 0.0; prev_ang = None; prev_area = None
        if direction == 1:
            p, ar, an, app = blob(kf, c0); res[kf] = dict(c=c0.copy(), X=np.zeros(2), LS=0.0, TH=0.0, a=app)
            if p is not None: c = p; prev_ang = an; prev_area = ar
        else:
            c = res[kf]['c'].copy(); prev_ang = None
        while True:
            g = f + direction
            if g < fa or g > fb or F(g) is None: break
            Cs = cam[g] if direction == 1 else cv2.invertAffineTransform(cam[f])
            cc = apply(Cs, c); pred = cc + vp
            p, ar, an, app = blob(g, pred)
            cn = cc if p is None else p; dth = 0.0; dls = 0.0
            r = int(min(max(hw, hh)*1.1, 120))
            if r >= 8 and app > 0.01*4*hw*hh:
                n2 = 2*r; Ma = Cs.copy(); Ma[:, 2] += np.array([r, r]) - cc     # previous frame, camera-warped, centred on the carried centre
                pa = cv2.warpAffine(F(f), Ma, (n2, n2), borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
                Mb = np.array([[1., 0, r-cn[0]], [0, 1., r-cn[1]]]); pb = cv2.warpAffine(F(g), Mb, (n2, n2), borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
                a_, resp = ori_rot(pa, pb)
                if resp > 3.0 and abs(a_) >= 1.0: dth = a_
            dp = cn - cc
            if not (0 <= cn[0] < W and 0 <= cn[1] < H): break
            X = X + dp; TH = TH + dth; vp = dp if p is not None else np.zeros(2)
            prev_ang = an if p is not None else prev_ang
            c, f = cn, g; res[g] = dict(c=c.copy(), X=X.copy(), LS=0.0, TH=TH, a=app)
    fr = sorted(res)
    return dict(frames=np.array(fr), c=np.array([res[f]['c'] for f in fr])*K, X=np.array([res[f]['X'] for f in fr])*K,
                LS=np.zeros(len(fr)), TH=np.array([res[f]['TH'] for f in fr]), a=np.array([res[f]['a'] for f in fr]),
                hw=hw*K, hh=hh*K, kf=kf, fa=fa, fb=fb, F=F, method='B', box=box, S=np.ones(len(fr)), THi=np.zeros(len(fr)))

# ---------------- shared derivation ----------------
TEMPL = {'linear': lambda u: u, 'ease-in': lambda u: u**2.2, 'ease-out': lambda u: 1-(1-u)**2.2, 'ease-in-out': lambda u: 0.5-0.5*np.cos(np.pi*u)}

def corners(T, i):
    v = np.array([[-T['hw'], -T['hh']], [T['hw'], -T['hh']], [T['hw'], T['hh']], [-T['hw'], T['hh']]])
    a = math.radians(T['TH'][i]); R = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
    return v @ R.T * math.exp(T['LS'][i]) + T['X'][i]

def Dc(T, i, j): return float(np.max(np.linalg.norm(corners(T, i)-corners(T, j), axis=1)))

def g_fit(fr, y_px, height=1920.0):
    """y in px at 1080 W (frame height 1920). returns g (frame heights / s^2), R2 of quadratic, R2 of line."""
    t = (np.asarray(fr, float) - fr[0])/30.0; y = np.asarray(y_px, float)/height
    if len(t) < 5: return None, None, None
    p2 = np.polyfit(t, y, 2); p1 = np.polyfit(t, y, 1); ss = ((y-y.mean())**2).sum() or 1e-12
    r2 = 1-((np.polyval(p2, t)-y)**2).sum()/ss; r1 = 1-((np.polyval(p1, t)-y)**2).sum()/ss
    return float(2*p2[0]), float(r2), float(r1)

def autocorr_period(sig, maxlag=60):
    """sig: (N, d). first local-max lag >= 2 with r >= 0.5 that repeats at 2x lag (+-1) with r >= 0.5."""
    s = np.asarray(sig, float);
    if s.ndim == 1: s = s[:, None]
    N = len(s)
    if N < 8: return None, None
    s = s - s.mean(0)
    if np.abs(s).max() < 1e-6: return None, None
    def r(L):
        a, b = s[:-L].ravel(), s[L:].ravel()
        d = math.sqrt((a*a).sum()*(b*b).sum()); return float((a*b).sum()/d) if d > 0 else 0.0
    ml = min(maxlag, N//2); rs = {L: r(L) for L in range(1, min(2*ml+2, N-2))}
    for L in range(2, ml+1):
        if L+1 in rs and rs[L] >= 0.5 and rs[L] >= rs.get(L-1, -1) and rs[L] >= rs[L+1]:
            if any(rs.get(2*L+d, -1) >= 0.5 for d in (-1, 0, 1)): return L, rs[L]
    return None, None

def derive(T, blur_fn=None):
    fr = T['frames']; n = len(fr); out = dict(n_tracked=int(n), f_first=int(fr[0]), f_last=int(fr[-1]))
    if n < 3: out['fail'] = 'track < 3 frames'; return out
    diag = math.hypot(T['hw'], T['hh'])
    m = np.zeros(n)
    for i in range(1, n):
        dp = np.linalg.norm(T['X'][i]-T['X'][i-1]); m[i] = math.sqrt(dp**2 + (diag*(T['LS'][i]-T['LS'][i-1]))**2 + (diag*math.radians(T['TH'][i]-T['TH'][i-1]))**2)
    path = float(m.sum()); totrot = float(T['TH'][-1]-T['TH'][0]); maxls = float(np.abs(T['LS']-T['LS'][0]).max())
    app_only = path < 4 and maxls < 0.03 and abs(totrot) < 3 and float(np.abs(T['TH']-T['TH'][0]).max()) < 3
    thr = 2.0
    if app_only:
        a = T['a'][1:]; base = np.sort(a)[:max(1, int(0.3*len(a)))].mean() if len(a) else 0
        act = np.where(a > max(3*base, 1e-9 + (1.0 if T['method'] in ('A', 'C') else 15)))[0] + 1
        if len(act): si, ei = act[0], min(act[-1]+1, n-1)
        else: si, ei = 0, n-1
        out['mode'] = 'appearance'
    else:
        out['mode'] = 'geometry'
        # amendment 3: local 4-frame displacement test with a noise-adaptive threshold (camera-compensation drift at rest)
        q = np.sort(m[1:])[:max(1, int(0.3*(n-1)))]; sig = float(np.median(q)) if len(q) else 0.0
        thr_p = max(3.0, 6*sig); out['noise_px'] = round(sig, 2)
        mov = [Dc(T, i, max(i-4, 0)) > thr_p for i in range(n)]
        idx = [i for i in range(1, n) if mov[i]]
        if not idx: si, ei = 0, n-1
        else:
            i0 = idx[0]; i0 = max(i0-4, 0)
            while i0+1 < n and m[i0+1] <= max(2*sig, 0.5): i0 += 1          # first frame that actually moved after the rest
            si = 0 if (i0 == 0 and m[1] > thr_p) else max(i0+1 if i0 > 0 or m[1] <= thr_p else 0, 0)
            if si >= n: si = n-1
            j = idx[-1]
            while j > si and m[j] <= max(2*sig, 0.5): j -= 1                   # last frame that actually moved
            ei = j
            if ei <= si: ei = n-1
    st, en = int(fr[si]), int(fr[ei]); out.update(start_f=st, end_f=en, travel_f=en-st)
    seg = slice(si, ei+1); Xs = T['X'][seg]; ms = m[si+1:ei+1]
    out['travel_px'] = round(float(np.linalg.norm(T['X'][ei]-T['X'][max(si-1, 0)])), 1)   # from the rest pose before start; out['path_px'] = round(float(ms.sum()), 1)
    # easing
    if app_only: out['easing'] = 'n/a'
    elif en - st <= 4: out['easing'] = 'snap'
    else:
        cu = np.concatenate([[0], np.cumsum(ms)]); u = cu/cu[-1] if cu[-1] > 0 else cu; t = np.linspace(0, 1, len(u))
        errs = {k: float(np.sqrt(((f(t)-u)**2).mean())) for k, f in TEMPL.items()}
        out['easing'] = min(errs, key=errs.get); out['ease_rms'] = {k: round(v, 4) for k, v in errs.items()}
    # overshoot
    out['overshoot'] = False
    if not app_only and ei > si:
        C0 = corners(T, si)[0]; d = corners(T, ei)[0]-C0; L = np.linalg.norm(d)
        if L > 3:
            q = np.array([(corners(T, i)[0]-C0) @ d/L for i in range(si, ei+1)]); qe = q[-1]; k = int(np.argmax(q))
            if q[k] - qe > max(0.02*L, 3) and k < len(q)-1: out['overshoot'] = True
        ls = T['LS'][seg]; dl = ls[-1]-ls[0]
        if abs(dl) > 0.1 and np.linalg.norm(Xs[-1]-Xs[0]) < diag*abs(dl):
            ex = (ls - ls[-1])*np.sign(dl); k = int(np.argmax(ex))
            if ex[k] > max(0.02*abs(dl), 0.02) and k < len(ls)-1: out['overshoot'] = True
    # bounces on y (down +)
    y = T['X'][:, 1].copy(); ys = y[seg]   # raw (a 3-frame median clips 1-frame contacts; amendment 2)
    drop = float(ys.max()-ys[0]); b = 0
    if drop > 8:
        # reversal sequence of y extremes (down +): peaks (contacts, local max y) and apexes (local min y)
        mn = max(4.0, 0.05*drop); ext = [(0, ys[0])]; state = 'down'; cur = ys[0]; ci = 0
        for i, v in enumerate(ys[1:], 1):
            if state == 'down':
                if v > cur: cur, ci = v, i
                elif cur - v >= mn: ext.append((ci, cur)); state = 'up'; cur, ci = v, i
            else:
                if v < cur: cur, ci = v, i
                elif v - cur >= mn: ext.append((ci, cur)); state = 'down'; cur, ci = v, i
        # ext alternates: start, contact1, apex1, contact2, apex2 ... ; a bounce = contact followed by an apex whose rebound
        # height is <= 0.8 x the preceding drop (energy loss) and contact near the floor (within 10 % of the drop)
        floor = ys.max(); prev_top = ys[0]
        for k in range(1, len(ext)-1, 2):
            ct = ext[k][1]; ap = ext[k+1][1]; dropk = ct - prev_top; reb = ct - ap
            if abs(floor - ct) <= max(4.0, 0.1*drop) and dropk > 0 and reb <= 0.8*dropk: b += 1
            prev_top = ap
    out['bounces'] = int(b)
    # rotation
    act = np.where(m > thr/2)[0]; act = act[(act > si) & (act <= ei)]
    out['rot_total_deg'] = round(totrot, 1)
    rr = np.abs(np.diff(T['TH']))[act-1] if len(act) else np.array([])
    net = float(T['TH'][ei]-T['TH'][max(si-1, 0)]); tot = float(np.abs(np.diff(T['TH'][max(si-1, 0):ei+1])).sum()) if ei > si else 0.0
    out['rot_deg_per_f'] = round(abs(net)/max(ei-si+1, 1), 2) if (abs(net) >= 15 and tot > 0 and abs(net)/tot >= 0.5) else None   # amendment 3: net, consistent rotation only
    # loop period
    vec = []
    F = T['F']
    for i, f in enumerate(fr):
        g = F(int(f));
        if g is None: vec.append(np.zeros(256)); continue
        vec.append(_patch(g, T['c'][i]/K, T['hw']/K, T['hh']/K, T.get('S', np.ones(n))[i], T.get('THi', np.zeros(n))[i]).ravel())
    Lp, rp = autocorr_period(np.array(vec)[seg]); Ly, ry = autocorr_period((ys - np.polyval(np.polyfit(np.arange(len(ys)), ys, 1), np.arange(len(ys)))) if len(ys) > 3 else ys)
    Lr = None
    if out['rot_deg_per_f'] is None and len(T['TH'][seg]) > 8 and np.ptp(T['TH'][seg]) >= 5: Lr, _ = autocorr_period(T['TH'][seg] - T['TH'][seg].mean())
    cands = [x for x in (Lp, Ly if np.ptp(ys) > 4 else None, Lr) if x]
    out['loop_f'] = int(cands[0]) if cands else None; out['loop_src'] = 'patch' if Lp else ('y' if (Ly and np.ptp(ys) > 4) else ('rot' if Lr else None))
    # fall
    out['g_Hps2'] = None; out['fall_r2'] = None
    yy = T['c'][:, 1]   # use camera-relative y: X[:,1]
    yr = T['X'][seg, 1]
    if len(yr) >= 5 and (yr.max()-yr[0]) >= 0.05*1920:
        k = int(np.argmax(yr));
        if k >= 4:
            g, r2, r1 = g_fit(fr[si:si+k+1], yr[:k+1])
            out['fall_r2'] = round(r2, 4) if r2 is not None else None
            if g is not None and g >= 0.5 and r2 >= 0.98: out['g_Hps2'] = round(g, 2)
    # on twos
    if len(ms) >= 4 and not app_only:
        med = np.median(ms[ms > 0]) if (ms > 0).any() else 0
        holds = (ms < 0.3*med).mean() if med > 0 else 0
        out['on_twos'] = bool(holds >= 0.35); out['hold_share'] = round(float(holds), 2)
    else: out['on_twos'] = False
    # blur (edge-profile anisotropy), needs 1080 frames
    out['blur'] = None
    if blur_fn is not None and not app_only and len(ms):
        out.update(blur_fn(T, si, ei, m))
    # class
    out['class'] = classify(out, T, si, ei, app_only, maxls)
    out['peak_speed_px'] = round(float(m.max()), 1)
    return out

def classify(o, T, si, ei, app_only, maxls):
    tf = o['travel_f']; th = T['TH'][si:ei+1]
    if o['bounces'] >= 1: return 'bounce'
    if o.get('g_Hps2'): return 'fall'
    if abs(th[-1]-th[0]) >= 90 and len(th) > 2 and (np.all(np.diff(th) >= -1) or np.all(np.diff(th) <= 1)):
        arc = math.radians(abs(th[-1]-th[0]))*min(T['hw'], T['hh'])
        return 'roll' if o['travel_px'] >= arc/2 else 'rigid rotate'
    d = np.diff(th); sg = np.sign(d[np.abs(d) > 0.3]); chg = int((np.diff(sg) != 0).sum()) if len(sg) > 1 else 0
    if chg >= 2 and np.ptp(th) >= 10: return 'swing'
    if o.get('loop_f'):
        X = T['X'][si:ei+1]
        return 'float/bob' if np.ptp(X[:, 1]) > 1.5*np.ptp(X[:, 0]) and np.ptp(X[:, 1]) > 4 else 'loop cycle'
    diag = math.hypot(T['hw'], T['hh'])
    if maxls >= 0.3 and diag*maxls > o['travel_px'] and tf <= 15: return 'scale pop'
    if app_only: return 'particle burst' if tf <= 30 else 'stream/flow'
    if tf >= 30 and o['travel_px'] >= 216: return 'drive/ride'
    return 'rigid translate'

# ------------- blur test --------------
def make_blur_fn(f1080):
    """f1080(frame) -> BGR/gray 1080x1920 image. anisotropy of gradient energy across vs along motion, peak vs slowest frame."""
    def aniso(T, i, d):
        f = int(T['frames'][i]); g = f1080(f)
        if g is None: return None
        c = T['c'][i]; hw, hh = T['hw']*math.exp(T['LS'][i]-T['LS'][0])*1.1, T['hh']*math.exp(T['LS'][i]-T['LS'][0])*1.1
        x0, y0, x1, y1 = int(max(c[0]-hw, 0)), int(max(c[1]-hh, 0)), int(min(c[0]+hw, 1080)), int(min(c[1]+hh, 1920))
        if x1-x0 < 8 or y1-y0 < 8: return None
        p = g[y0:y1, x0:x1].astype(np.float32)
        gx = cv2.Sobel(p, cv2.CV_32F, 1, 0, ksize=3); gy = cv2.Sobel(p, cv2.CV_32F, 0, 1, ksize=3)
        along = np.abs(gx*d[0] + gy*d[1]); across = np.abs(-gx*d[1] + gy*d[0])
        return float(np.percentile(across, 95)/(np.percentile(along, 95)+1e-6))   # p95: the object's own edges, not texture
    def fn(T, si, ei, m):
        idx = np.arange(si+1, ei+1)
        if len(idx) == 0: return dict(blur=None)
        # screen-space speed = image-centre displacement
        sp = np.array([np.linalg.norm(T['c'][i]-T['c'][i-1]) for i in idx]); ip = int(idx[int(np.argmax(sp))])
        d = T['c'][ip]-T['c'][ip-1]; L = np.linalg.norm(d)
        if L < 4: return dict(blur=False, blur_ratio=None, blur_speed=round(float(L), 1))
        d = d/L
        sp_all = np.array([np.linalg.norm(T['c'][i]-T['c'][max(i-1, 0)]) for i in range(len(T['frames']))]); isl = int(np.argmin(sp_all + (np.arange(len(sp_all)) == 0)*1e9 if len(sp_all) > 1 else sp_all))
        a1 = aniso(T, ip, d); a0 = aniso(T, isl, d)
        if a1 is None or a0 is None: return dict(blur=None)
        r = a1/max(a0, 1e-6)
        if r > 1e3 or r <= 0: return dict(blur=None, blur_ratio=None)   # degenerate (flat patch)
        return dict(blur=bool(r >= BLUR_THR), blur_ratio=round(r, 3), blur_speed=round(float(L), 1))
    return fn
BLUR_THR = 1.85   # fixed from known run 3 blur ratios (max no-blur 1.78; blur cases 1.93, 2.75; 0.33/0.49 missed) before real scoring
FM_SIGN = 1   # provisional; fixed from the known-answer set before real use (see PREREGISTERED_derivations.md)
