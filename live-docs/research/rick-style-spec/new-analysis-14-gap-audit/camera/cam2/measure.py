#!/usr/bin/env python3
"""Two independent per-frame camera measurers for vertical shorts.
A = ORB features on the frame EDGES (centre + caption band masked), RANSAC similarity.
B = Farneback DENSE flow on a grid over the whole frame (caption band masked), robust
    affine fit (IRLS), plus a separate translation fit on the top third (far) and
    bottom third (near) for a parallax ratio (pan/tilt vs truck/crane/orbit).
Output npz: per pair i (frame i -> i+1): A[s, rot, tx, ty, inl, n], B[s, rot, tx, ty, inl, txTop, tyTop, txBot, tyBot, resid]
plus histogram distance d (cut proxy). Units: px at 270x480; s = scale-1.
usage: measure.py in.mp4 out.npz [start_s end_s]
"""
import sys, cv2, numpy as np
W, H = 270, 480
src, out = sys.argv[1], sys.argv[2]
t0 = float(sys.argv[3]) if len(sys.argv) > 3 else 0
t1 = float(sys.argv[4]) if len(sys.argv) > 4 else 1e9
cap = cv2.VideoCapture(src)
fps = cap.get(cv2.CAP_PROP_FPS) or 30
cap.set(cv2.CAP_PROP_POS_MSEC, t0 * 1000)
capband = (int(0.62 * H), int(0.80 * H))
maskA = np.full((H, W), 255, np.uint8)
maskA[int(.22 * H):, int(.25 * W):int(.75 * W)] = 0  # centre (chars) below top 22 %
maskA[capband[0]:capband[1]] = 0
orb = cv2.ORB_create(800, fastThreshold=10)
bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
gy, gx = np.mgrid[8:H:12, 8:W:12]
keep = ~((gy >= capband[0]) & (gy < capband[1]))
gx, gy = gx[keep].astype(np.float32), gy[keep].astype(np.float32)
top = gy < H / 3; bot = gy > 2 * H / 3

def sim_params(M):
    a, b = M[0, 0], M[1, 0]
    s = np.hypot(a, b); r = np.degrees(np.arctan2(b, a))
    # translation of the frame centre
    cx, cy = W / 2, H / 2
    tx = M[0, 0] * cx + M[0, 1] * cy + M[0, 2] - cx
    ty = M[1, 0] * cx + M[1, 1] * cy + M[1, 2] - cy
    return s - 1, r, tx, ty

def fitB(fl):
    u = fl[gy.astype(int), gx.astype(int), 0]; v = fl[gy.astype(int), gx.astype(int), 1]
    X = np.stack([gx - W / 2, gy - H / 2, np.ones_like(gx)], 1)
    w = np.ones_like(gx)
    for _ in range(4):
        Wt = w[:, None]
        pu = np.linalg.lstsq(X * Wt, u * w, rcond=None)[0]
        pv = np.linalg.lstsq(X * Wt, v * w, rcond=None)[0]
        r = np.hypot(X @ pu - u, X @ pv - v)
        c = max(np.median(r) * 2.5, 0.5)
        w = (r < c).astype(np.float32)
    inl = w.mean()
    # similarity from affine: s ~ mean of diag, rot ~ antisym
    s = 0.5 * (pu[0] + pv[1]); rot = np.degrees(0.5 * (pv[0] - pu[1]))
    tx, ty = pu[2], pv[2]
    # parallax: residual translation of top vs bottom after removing the zoom/rot part
    lin_u = X[:, :2] @ pu[:2]; lin_v = X[:, :2] @ pv[:2]
    ru, rv = u - lin_u, v - lin_v
    m = w > 0
    def med(sel):
        k = sel & m
        return (np.median(ru[k]), np.median(rv[k])) if k.sum() > 20 else (np.nan, np.nan)
    tT = med(top); tB = med(bot)
    return [s, rot, tx, ty, inl, tT[0], tT[1], tB[0], tB[1], float(np.median(r[m])) if m.any() else np.nan]

prev = None; A = []; B = []; D = []; n = 0
hprev = None
while True:
    ok, fr = cap.read()
    if not ok or cap.get(cv2.CAP_PROP_POS_MSEC) / 1000 > t1: break
    g = cv2.cvtColor(cv2.resize(fr, (W, H), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
    h = cv2.calcHist([g], [0], None, [32], [0, 256]); cv2.normalize(h, h)
    if prev is not None:
        D.append(cv2.compareHist(hprev, h, cv2.HISTCMP_BHATTACHARYYA))
        # A
        k1, d1 = orb.detectAndCompute(prev, maskA); k2, d2 = orb.detectAndCompute(g, maskA)
        a = [np.nan] * 4 + [0, 0]
        if d1 is not None and d2 is not None and len(k1) > 8 and len(k2) > 8:
            mt = bf.match(d1, d2)
            if len(mt) >= 8:
                p1 = np.float32([k1[x.queryIdx].pt for x in mt]); p2 = np.float32([k2[x.trainIdx].pt for x in mt])
                M, inl = cv2.estimateAffinePartial2D(p1, p2, method=cv2.RANSAC, ransacReprojThreshold=2.0)
                if M is not None:
                    a = list(sim_params(M)) + [float(inl.mean()), len(mt)]
        A.append(a)
        fl = cv2.calcOpticalFlowFarneback(prev, g, None, 0.5, 4, 21, 3, 5, 1.1, 0)
        B.append(fitB(fl))
    prev, hprev = g, h; n += 1
np.savez_compressed(out, A=np.array(A, float), B=np.array(B, float), D=np.array(D), fps=fps, t0=t0)
print(out, n)
