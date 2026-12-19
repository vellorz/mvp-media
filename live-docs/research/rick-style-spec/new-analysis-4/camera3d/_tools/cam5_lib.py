"""cam5_lib.py - shared helpers for the Track 1 (v5) 3D camera solve tools S1/S2/S3."""
import numpy as np, cv2
W5, H5 = 540, 960                 # working resolution
CAP0, CAP1 = 0.655*H5, 0.745*H5   # caption band (excluded from sampling)
BANDS = {'T': (0.0, 0.30), 'M': (0.30, 0.655), 'B': (0.745, 1.0)}
FOCAL = 1.3*W5                    # S1 assumed focal (pre-registered)

def load_frames(path, need):
    """need: set of 1-based frame numbers -> dict n -> gray 540x960 uint8"""
    cap = cv2.VideoCapture(path); out = {}; n = 0; last = max(need)
    while n < last:
        ok, fr = cap.read(); n += 1
        if not ok: break
        if n in need: out[n] = cv2.cvtColor(cv2.resize(fr, (W5, H5), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
    cap.release(); return out

def caption_mask():
    m = np.full((H5, W5), 255, np.uint8); m[int(CAP0):int(CAP1)] = 0; return m

def lk(a, b, p, fb=0.5):
    """forward-backward checked pyramidal LK; returns new points and boolean ok"""
    if len(p) == 0: return p, np.zeros(0, bool)
    p = p.astype(np.float32).reshape(-1, 1, 2); prm = dict(winSize=(21, 21), maxLevel=4, criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 30, 0.01))
    q, st, _ = cv2.calcOpticalFlowPyrLK(a, b, p, None, **prm); r, st2, _ = cv2.calcOpticalFlowPyrLK(b, a, q, None, **prm)
    e = np.linalg.norm((r - p).reshape(-1, 2), axis=1); q = q.reshape(-1, 2)
    ok = (st.ravel() == 1) & (st2.ravel() == 1) & (e < fb) & (q[:, 0] >= 0) & (q[:, 0] < W5) & (q[:, 1] >= 0) & (q[:, 1] < H5)
    return q, ok

def sim_irls(src, dst, it=4, c=1.0):
    """robust similarity dst = A src + t (A = [[a,-b],[b,a]]); returns 3x3 matrix"""
    w = np.ones(len(src))
    for _ in range(it):
        x, y = src[:, 0], src[:, 1]; n = len(src)
        Am = np.zeros((2*n, 4)); Am[0::2] = np.stack([x, -y, np.ones(n), np.zeros(n)], 1); Am[1::2] = np.stack([y, x, np.zeros(n), np.ones(n)], 1)
        bv = dst.reshape(-1); ww = np.repeat(np.sqrt(w), 2)
        sol = np.linalg.lstsq(Am*ww[:, None], bv*ww, rcond=None)[0]
        r = np.linalg.norm((Am @ sol - bv).reshape(-1, 2), axis=1); w = np.where(r < c, 1.0, c/np.maximum(r, 1e-9))
    a, b, tx, ty = sol
    return np.array([[a, -b, tx], [b, a, ty], [0, 0, 1.]])

def summ(M, cen=(W5/2, H5/2)):
    """3x3 similarity/homography -> centre summary dx %W, dy %H, scale, rot deg"""
    c = np.array([cen[0], cen[1], 1.]); q = M @ c; q = q[:2]/q[2]
    if abs(M[2, 0]) + abs(M[2, 1]) > 0:   # homography: LMedS similarity over the central grid
        gy, gx = np.mgrid[int(H5*.25):int(H5*.75):4, int(W5*.25):int(W5*.75):4]; G = np.stack([gx.ravel(), gy.ravel(), np.ones(gx.size)])
        Q = M @ G; Q = Q[:2]/Q[2]; A, _ = cv2.estimateAffinePartial2D(G[:2].T.astype(np.float32), Q.T.astype(np.float32), method=cv2.LMEDS)
        q = A[:, :2] @ c[:2] + A[:, 2]; s = float(np.hypot(A[0, 0], A[1, 0])); r = float(np.degrees(np.arctan2(A[1, 0], A[0, 0])))
    else:
        s = float(np.hypot(M[0, 0], M[1, 0])); r = float(np.degrees(np.arctan2(M[1, 0], M[0, 0])))
    return dict(dx=float((q[0]-c[0])/W5*100), dy=float((q[1]-c[1])/H5*100), scale=s, rot=r)

def speed(g):  # v3 speed of a centre summary, % W
    return float(np.sqrt(g['dx']**2 + (g['dy']*H5/W5)**2 + (50*np.log(max(g['scale'], 1e-6)))**2))

def band_of(y):
    for k, (a, b) in BANDS.items():
        if a*H5 <= y < b*H5: return k
    return None

def band_labels(pts, labs):
    out = {}
    for k in BANDS:
        sel = [l for (x, y), l in zip(pts, labs) if band_of(y) == k]
        out[k] = max(set(sel), key=sel.count) if sel else None
    return out

def assign_names(order_ids, mid_counts):
    """order_ids: layer ids sorted far->near; mid_counts: id -> number of M-band points. returns name -> id"""
    if len(order_ids) >= 3: return dict(far=order_ids[0], char=order_ids[len(order_ids)//2] if len(order_ids) == 3 else order_ids[1], near=order_ids[-1])
    if len(order_ids) == 2:
        f, n = order_ids; c = f if mid_counts.get(f, 0) >= mid_counts.get(n, 0) else n
        return dict(far=f, char=c, near=n) if c == f else dict(far=f, char=n, near=n)
    return dict(far=order_ids[0], char=order_ids[0], near=order_ids[0])
