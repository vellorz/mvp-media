#!/usr/bin/env python3
"""cam4_track.py MODE VIDEO OUT.csv   MODE = L (sparse LK + sequential RANSAC layers, 540x960)
                                           D (dense DIS flow + mode-seeking IRLS layers, 360x640)
Per frame pair (row at the later frame, 1-based): screen speed, BG layer (slowest qualified), FG layer (fastest),
each tx, ty (% W centre displacement), ln scale, rot (deg), speed (% W mean displacement), support share;
BG/FG homography-variant scale (L only), number of layers, band mean speeds (top/mid/bot). Caption band masked."""
import sys, subprocess, numpy as np, cv2
MODE, v, out = sys.argv[1], sys.argv[2], sys.argv[3]
W, H = (540, 960) if MODE == 'L' else (360, 640)
cap0, cap1 = .655*H, .745*H
def sim_from_M(M, cen=None):
    s = float(np.hypot(M[0, 0], M[1, 0])); r = float(np.degrees(np.arctan2(M[1, 0], M[0, 0]))); c = np.array([W/2, H/2] if cen is None else cen, float); c2 = M[:, :2] @ c + M[:, 2]
    return [(c2[0]-c[0])/W*100, (c2[1]-c[1])/W*100, np.log(max(s, 1e-6)), r]
def ls_sim(a, b, w=None):
    # u' = A x - B y + tx ; v' = B x + A y + ty  (weighted least squares)
    if w is None: w = np.ones(len(a))
    x, y = a[:, 0], a[:, 1]; o, z = np.ones_like(x), np.zeros_like(x)
    r1 = np.stack([x, -y, o, z], 1); r2 = np.stack([y, x, z, o], 1)
    Aa = (r1*w[:, None]).T @ r1 + (r2*w[:, None]).T @ r2; Bb = (r1*w[:, None]).T @ b[:, 0] + (r2*w[:, None]).T @ b[:, 1]
    p = np.linalg.solve(Aa + 1e-9*np.eye(4), Bb); M = np.array([[p[0], -p[1], p[2]], [p[1], p[0], p[3]]])
    res = np.hypot(*(b - (a @ M[:, :2].T + M[:, 2])).T); return M, res
def hom_scale(a, b):
    if len(a) < 12: return None
    Hh, _ = cv2.findHomography(a.astype(np.float32), b.astype(np.float32), cv2.RANSAC, 1.0)
    if Hh is None: return None
    c = np.array([W/2, H/2, 1.]); q = Hh @ c; e = 1e-2; J = np.zeros((2, 2))
    for k in range(2):
        d = c.copy(); d[k] += e; qd = Hh @ d; J[:, k] = (qd[:2]/qd[2] - q[:2]/q[2])/e
    return 0.5*np.log(max(abs(np.linalg.det(J)), 1e-9))
def layers_L(a, b):
    n = len(a); rem = np.arange(n); L = []
    while len(L) < 4 and len(rem) >= max(12, .05*n):
        M, inl = cv2.estimateAffinePartial2D(a[rem], b[rem], method=cv2.RANSAC, ransacReprojThreshold=1.0, maxIters=2000, confidence=0.995)
        if M is None: break
        idx = rem[inl.ravel() == 1]
        if len(idx) < max(10, .05*n): break
        M, res = ls_sim(a[idx], b[idx])
        res_all = np.hypot(*(b[rem] - (a[rem] @ M[:, :2].T + M[:, 2])).T); idx = rem[res_all < 1.0]
        if len(idx) < max(10, .05*n): break
        M, _ = ls_sim(a[idx], b[idx]); L.append((M, idx)); rem = np.setdiff1d(rem, idx)
    return L
def layers_D(a, b):
    n = len(a); rem = np.arange(n); L = []; d = b - a
    while len(L) < 4 and len(rem) >= max(40, .05*n):
        dd = d[rem]; lo = np.floor(dd.min(0)); bins = [np.arange(lo[k], dd[:, k].max()+1.01, 0.5) for k in range(2)]
        hst, ex, ey = np.histogram2d(dd[:, 0], dd[:, 1], bins=bins); hst = cv2.GaussianBlur(hst.astype(np.float32), (3, 3), 0) if min(hst.shape) >= 3 else hst
        i, j = np.unravel_index(np.argmax(hst), hst.shape); mode = np.array([ex[i]+.25, ey[j]+.25])
        seed = rem[np.hypot(*(dd - mode).T) < 1.0]
        if len(seed) < 20: break
        M, _ = ls_sim(a[seed], b[seed]); w = None
        for it in range(10):   # grow over all remaining points with Tukey weights
            res = np.hypot(*(b[rem] - (a[rem] @ M[:, :2].T + M[:, 2])).T); c = 1.5
            w = np.where(res < c, (1-(res/c)**2)**2, 0.0)
            if w.sum() < 10: break
            M, _ = ls_sim(a[rem], b[rem], w)
        res = np.hypot(*(b[rem] - (a[rem] @ M[:, :2].T + M[:, 2])).T); idx = rem[res < 0.7]   # 0.7 px at 360 W ~ 1.0 px at 540 W
        if len(idx) < max(30, .05*n): break
        L.append((M, idx)); rem = np.setdiff1d(rem, idx)
    return L
def ffmpeg():
    return subprocess.Popen(['ffmpeg', '-v', 'error', '-i', v, '-vf', f'scale={W}:{H}:flags=area', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], stdout=subprocess.PIPE)
mask = np.full((H, W), 255, np.uint8); mask[int(cap0):int(cap1), :] = 0
if MODE == 'D':
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    gy, gx = np.mgrid[2:H:4, 2:W:4]; gvalid = ~((gy > cap0) & (gy < cap1))
cols = ['frame', 'scr', 'nlay']
for L_ in ('BG', 'FG'): cols += [f'{L_}_{k}' for k in ('tx', 'ty', 'ls', 'rot', 'sp', 'sup', 'hls')]
cols += ['b_top', 'b_mid', 'b_bot', 'npts']
BANDS = (('T', 0, .30*H), ('M', .30*H, cap0), ('B', cap1, H))   # method 2: band layers (dominant layer inside each band)
for L_ in ('T', 'M', 'B'): cols += [f'{L_}_{k}' for k in ('tx', 'ty', 'ls', 'rot', 'sp', 'sup')]
# method 3: the SAME sampling in both trackers (60 x 107 grid in normalised frame coordinates, texture test on a 270x480
# area-downscale, Sobel magnitude > 20) and temporal continuity of the chosen layer inside each band
for L_ in ('T3', 'M3', 'B3'): cols += [f'{L_}_{k}' for k in ('tx', 'ty', 'ls', 'rot', 'sp', 'sup')]
G3x, G3y = np.meshgrid((np.arange(60)+0.5)/60, (np.arange(107)+0.5)/107); G3x, G3y = G3x.ravel(), G3y.ravel()
G3ok = ~((G3y*H > cap0) & (G3y*H < cap1)); prevsel = {}
KB = 5   # long baseline (frames) used only to SEPARATE layers (amendment 1); sizes are fitted per frame pair
def irls(a, b, M=None):
    if M is None: M, _ = ls_sim(a, b)
    for it in range(6):
        res = np.hypot(*(b - (a @ M[:, :2].T + M[:, 2])).T); c = 1.5*W/540
        w = np.where(res < c, (1-(res/c)**2)**2, 0.0)
        if w.sum() < 6: break
        M, _ = ls_sim(a, b, w)
    return M
def vspeed(M):
    tx, ty, ls, r = sim_from_M(M); return float(np.sqrt(tx**2 + ty**2 + (50*ls)**2))
def track_pts(src, dst, a):
    if MODE == 'D' and dst is not None and id(dst) in DCACHE: fw = DCACHE[id(dst)]; u = fw[np.clip(np.rint(a[:, 1]).astype(int), 0, H-1), np.clip(np.rint(a[:, 0]).astype(int), 0, W-1)]; return a + u, np.ones(len(a), bool)
    if MODE == 'L':
        b, st, _ = cv2.calcOpticalFlowPyrLK(src, dst, a.astype(np.float32), None, winSize=(21, 21), maxLevel=4)
        a2, st2, _ = cv2.calcOpticalFlowPyrLK(dst, src, b, None, winSize=(21, 21), maxLevel=4)
        ok = (st.ravel() == 1) & (st2.ravel() == 1) & (np.hypot(*(a2-a).T) < 0.7)
        return b.astype(np.float64), ok
    fw = dis.calc(src, dst, None); DCACHE[id(dst)] = fw; u = fw[np.clip(np.rint(a[:, 1]).astype(int), 0, H-1), np.clip(np.rint(a[:, 0]).astype(int), 0, W-1)]
    return a + u, np.ones(len(a), bool)
p = ffmpeg(); buf_frames = []; rows = []; i = 0; DCACHE = {}
def empty(i):
    prevsel.clear(); return [i, 0, 0] + ['']*7*2 + ['', '', '', 0] + ['']*18 + ['']*18
while True:
    buf = p.stdout.read(W*H)
    if len(buf) < W*H: break
    i += 1; g = np.frombuffer(buf, np.uint8).reshape(H, W); buf_frames.append(g); buf_frames = buf_frames[-(KB+2):]
    if len(buf_frames) < 2: rows.append(empty(i)); continue
    prev = buf_frames[-2]; back = buf_frames[-2-KB] if len(buf_frames) >= KB+2 else None; DCACHE.clear()
    if MODE == 'L':
        pts = []
        for y0 in range(0, H, H//6):
            for x0 in range(0, W, W//4):
                sub = mask[y0:y0+H//6, x0:x0+W//4]
                q = cv2.goodFeaturesToTrack(prev[y0:y0+H//6, x0:x0+W//4], 60, 0.005, 6, mask=sub.copy())
                if q is not None: pts.append(q.reshape(-1, 2) + [x0, y0])
        a = np.concatenate(pts).astype(np.float64) if pts else np.zeros((0, 2))
        if len(a) < 20: rows.append(empty(i)); continue
        b, ok = track_pts(prev, g, a)
    else:
        fw = dis.calc(prev, g, None); bw = dis.calc(g, prev, None)
        u = fw[gy, gx]; bx = np.clip(np.rint(gx + u[..., 0]).astype(int), 0, W-1); by = np.clip(np.rint(gy + u[..., 1]).astype(int), 0, H-1)
        cons = np.hypot(*(u + bw[by, bx]).transpose(2, 0, 1)) < 0.5
        gxs = cv2.Sobel(prev, cv2.CV_32F, 1, 0); gys = cv2.Sobel(prev, cv2.CV_32F, 0, 1); tex = np.hypot(gxs, gys)[gy, gx] > 20
        sel = gvalid & tex
        if (cons & sel).sum() < 300:   # heavy blur / fast motion: relax the forward-backward check (D fix 1)
            cons = np.hypot(*(u + bw[by, bx]).transpose(2, 0, 1)) < 1.5
        a = np.stack([gx[sel], gy[sel]], 1).astype(np.float64); b = a + u[sel].astype(np.float64); ok = cons[sel]
    ok &= ~((b[:, 1] > cap0) & (b[:, 1] < cap1)); a, b = a[ok], b[ok]; n = len(a)
    if n < 20: rows.append(empty(i)); continue
    LYF = layers_L if MODE == 'L' else layers_D
    LY = []
    if back is not None:
        c, okc = track_pts(prev, back, a); ia = np.where(okc)[0]
        LK = LYF(a[ia], c[ia]) if len(ia) >= 20 else []
        if LK and len(LK[0][1]) >= .30*len(ia):
            for M, idx in LK:
                mem = ia[idx]; Mp = irls(a[mem], b[mem]); LY.append((Mp, mem, vspeed(M)))
    if not LY:
        LY = [(M, idx, vspeed(M)) for M, idx in LYF(a, b)]
    if not LY and n >= 20:   # no layer passes the support test: one robust fit over all points (fix 1)
        M = irls(a, b); LY = [(M, np.arange(n), vspeed(M))]
    if not LY: rows.append(empty(i)); continue
    disp = np.hypot(*(b-a).T)/W*100
    info = [(rk, len(idx)/n, M, idx) for M, idx, rk in LY]
    q = [x for x in info if x[1] >= .10] or [max(info, key=lambda x: x[1])]
    bgL = min(q, key=lambda x: x[0]); fgq = [x for x in info if x[1] >= .05] or q; fgL = max(fgq, key=lambda x: x[0])
    row = [i, round(float(np.median(disp)), 5), len(LY)]
    for rk, sup, M, idx in (bgL, fgL):
        hl = hom_scale(a[idx], b[idx]) if MODE == 'L' else None
        row += [round(float(x), 6) for x in sim_from_M(M)] + [round(vspeed(M), 5), round(sup, 3), round(float(hl), 6) if hl is not None else '']
    for y0, y1 in ((0, .30*H), (.30*H, cap0), (cap1, H)):
        s = (a[:, 1] >= y0) & (a[:, 1] < y1); row.append(round(float(disp[s].mean()), 5) if s.sum() >= 5 else '')
    row.append(n)
    for nm, y0, y1 in BANDS:
        ib = np.where((a[:, 1] >= y0) & (a[:, 1] < y1))[0]; got = None
        if len(ib) >= 20:
            if back is not None:
                okb = okc[ib]; ibk = ib[okb]
                LKb = LYF(a[ibk], c[ibk]) if len(ibk) >= 20 else []
                if LKb and len(LKb[0][1]) >= .30*len(ibk): got = ibk[max(LKb, key=lambda x: len(x[1]))[1]]
            if got is None:
                LPb = LYF(a[ib], b[ib])
                if LPb: got = ib[max(LPb, key=lambda x: len(x[1]))[1]]
        if got is None or len(got) < 8: row += ['']*6; continue
        Mb = irls(a[got], b[got]); cen = (W/2, (y0+y1)/2)
        row += [round(float(x), 6) for x in sim_from_M(Mb, cen)] + [round(vspeed(Mb), 5), round(len(got)/len(ib), 3)]
    # ---- method 3
    sm = cv2.resize(prev, (270, 480), interpolation=cv2.INTER_AREA); tx3 = np.hypot(cv2.Sobel(sm, cv2.CV_32F, 1, 0), cv2.Sobel(sm, cv2.CV_32F, 0, 1))
    t3 = tx3[np.minimum((G3y*480).astype(int), 479), np.minimum((G3x*270).astype(int), 269)] > 20
    a3 = np.stack([G3x*W, G3y*H], 1)[G3ok & t3]
    if MODE == 'L': b3, ok3 = track_pts(prev, g, a3)
    else:
        u3 = fw[np.clip(np.rint(a3[:, 1]).astype(int), 0, H-1), np.clip(np.rint(a3[:, 0]).astype(int), 0, W-1)]; b3 = a3 + u3
        ok3 = cons[np.clip(np.rint((a3[:, 1]-2)/4).astype(int), 0, cons.shape[0]-1), np.clip(np.rint((a3[:, 0]-2)/4).astype(int), 0, cons.shape[1]-1)]
    ok3 &= ~((b3[:, 1] > cap0) & (b3[:, 1] < cap1)); a3, b3 = a3[ok3], b3[ok3]
    if back is not None and len(a3): c3, okc3 = track_pts(prev, back, a3)
    for nm, y0, y1 in BANDS:
        ib = np.where((a3[:, 1] >= y0) & (a3[:, 1] < y1))[0]; cands = []
        if len(ib) >= 20:
            if back is not None:
                ibk = ib[okc3[ib]]; LKb = LYF(a3[ibk], c3[ibk]) if len(ibk) >= 20 else []
                if LKb and len(LKb[0][1]) >= .30*len(ibk): cands = [ibk[x[1]] for x in LKb]
            if not cands: cands = [ib[x[1]] for x in LYF(a3[ib], b3[ib])]
        cands = [x for x in cands if len(x) >= 8]
        if not cands: row += ['']*6; prevsel.pop(nm, None); continue
        cen = (W/2, (y0+y1)/2); fits = [(x, irls(a3[x], b3[x])) for x in cands]; big = max(len(x) for x in cands)
        if nm in prevsel:
            pv = prevsel[nm]; ok_ = [(x, M) for x, M in fits if len(x) >= .5*big]
            dist = lambda M: sum(abs(q - r)*w for q, r, w in zip(sim_from_M(M, cen)[:3], pv, (1, 1, 50)))
            got, Mb = min(ok_, key=lambda z: dist(z[1]))
        else: got, Mb = max(fits, key=lambda z: len(z[0]))
        pr = sim_from_M(Mb, cen); prevsel[nm] = pr[:3]
        row += [round(float(x), 6) for x in pr] + [round(vspeed(Mb), 5), round(len(got)/len(ib), 3)]
    rows.append(row)
open(out, 'w').write(','.join(cols) + '\n' + '\n'.join(','.join(map(str, r)) for r in rows) + '\n'); print(MODE, v, i)
