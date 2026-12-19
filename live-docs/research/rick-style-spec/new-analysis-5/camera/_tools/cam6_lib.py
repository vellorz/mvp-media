"""cam6_lib.py - shared I/O and summary helpers for the v6 camera solvers (no motion estimation in here)."""
import numpy as np, cv2
cv2.setNumThreads(1)
W5, H5 = 540, 960
CAP0, CAP1 = 0.655*H5, 0.745*H5
BANDS = {'T': (0.0, 0.30), 'M': (0.30, 0.655), 'B': (0.745, 1.0)}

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

def sim_irls(src, dst, it=5, c=1.0):
    w = np.ones(len(src)); sol = np.array([1., 0, 0, 0])
    for _ in range(it):
        x, y = src[:, 0], src[:, 1]; n = len(src)
        Am = np.zeros((2*n, 4)); Am[0::2] = np.stack([x, -y, np.ones(n), np.zeros(n)], 1); Am[1::2] = np.stack([y, x, np.zeros(n), np.ones(n)], 1)
        bv = dst.reshape(-1); ww = np.repeat(np.sqrt(w), 2)
        sol = np.linalg.lstsq(Am*ww[:, None], bv*ww, rcond=None)[0]
        r = np.linalg.norm((Am @ sol - bv).reshape(-1, 2), axis=1); w = np.where(r < c, 1.0, c/np.maximum(r, 1e-9))
    a, b, tx, ty = sol
    return np.array([[a, -b, tx], [b, a, ty], [0, 0, 1.]])

def params(M):   # centre-referenced (dx px, dy px, ln s, rot rad) of a similarity
    c = np.array([W5/2, H5/2, 1.]); q = M @ c; s = np.hypot(M[0, 0], M[1, 0])
    return np.array([q[0]-c[0], q[1]-c[1], np.log(max(s, 1e-9)), np.arctan2(M[1, 0], M[0, 0])])

def from_params(v):
    dx, dy, ls, r = v; s = np.exp(ls); A = s*np.array([[np.cos(r), -np.sin(r)], [np.sin(r), np.cos(r)]]); c = np.array([W5/2, H5/2])
    t = c + np.array([dx, dy]) - A @ c; return np.array([[A[0, 0], A[0, 1], t[0]], [A[1, 0], A[1, 1], t[1]], [0, 0, 1.]])

_gy, _gx = np.mgrid[int(H5*.25):int(H5*.75):8, int(W5*.25):int(W5*.75):8]
_G = np.stack([_gx.ravel(), _gy.ravel(), np.ones(_gx.size)]).astype(np.float64)
def summ(M):
    """3x3 similarity or homography -> centre summary dx %W, dy %H, scale, rot deg (homography: LMedS similarity on the central grid)"""
    c = np.array([W5/2, H5/2, 1.])
    if abs(M[2, 0]) + abs(M[2, 1]) > 1e-12:
        Q = M @ _G; Q = Q[:2]/Q[2]; A, _ = cv2.estimateAffinePartial2D(_G[:2].T.astype(np.float32), Q.T.astype(np.float32), method=cv2.LMEDS)
        q = A[:, :2] @ c[:2] + A[:, 2]; s = float(np.hypot(A[0, 0], A[1, 0])); r = float(np.degrees(np.arctan2(A[1, 0], A[0, 0])))
    else:
        q = (M @ c)[:2]; s = float(np.hypot(M[0, 0], M[1, 0])); r = float(np.degrees(np.arctan2(M[1, 0], M[0, 0])))
    return dict(dx=float((q[0]-c[0])/W5*100), dy=float((q[1]-c[1])/H5*100), scale=s, rot=r)

def speed(g): return float(np.sqrt(g['dx']**2 + (g['dy']*H5/W5)**2 + (50*np.log(max(g['scale'], 1e-6)))**2))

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
    """order_ids far->near; loop-3 rule"""
    if len(order_ids) >= 3:   # middle layers: the one holding most M-band points is char (v6)
        mids = order_ids[1:-1]; return dict(far=order_ids[0], char=max(mids, key=lambda k: mid_counts.get(k, 0)), near=order_ids[-1])
    if len(order_ids) == 2:
        f, n = order_ids; c = f if mid_counts.get(f, 0) >= mid_counts.get(n, 0) else n
        return dict(far=f, char=c, near=n)
    return dict(far=order_ids[0], char=order_ids[0], near=order_ids[0])

TEMPL = {'linear': lambda u: u, 'ease-in': lambda u: u**2.2, 'ease-out': lambda u: 1-(1-u)**2.2, 'ease-in-out': lambda u: 0.5-0.5*np.cos(np.pi*u)}
def ease_class(profile, min_path=0.3):
    """profile: per-pair screen speeds (% W). returns class or 'still'"""
    p = np.asarray(profile, float); tot = p.sum()
    if len(p) < 3 or tot < min_path: return 'still'
    c = np.r_[0, np.cumsum(p)]/tot; u = np.linspace(0, 1, len(c))
    return min(TEMPL, key=lambda k: float(np.sqrt(np.mean((c - TEMPL[k](u))**2))))

def rot_roll(R):   # R = Rz(roll) Rx(pitch) Ry(yaw)
    return float(np.degrees(np.arctan2(-R[0, 1], R[1, 1])))
