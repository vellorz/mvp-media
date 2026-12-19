#!/usr/bin/env python3
"""cam5_s2.py VIDEO MOVES.json OUT.json - Method S2: per-layer similarity fits to tracked grid points (sequential RANSAC on a
5-frame baseline, layers linked over time), composed per layer; depth order and dolly from the parallax of the layers
(per pair: layer params = common rotation part + w_k * T_n, alternating least squares). See PREREG_camera3d.md."""
import sys, json, time, numpy as np, cv2
sys.path.insert(0, '/root/work/tools5'); from cam5_lib import *
GX = np.linspace(4.5, W5-4.5, 60); GY = np.linspace(4.5, H5-4.5, 107)
GRID = np.array([(x, y) for y in GY for x in GX], np.float32); GID = np.arange(len(GRID))
GRID_OK = ~((GRID[:, 1] >= CAP0) & (GRID[:, 1] < CAP1))
FS = FOCAL   # only used to put shifts and ln-scale on comparable units

def textured(img):
    sm = cv2.resize(img, (W5//2, H5//2), interpolation=cv2.INTER_AREA).astype(np.float32)
    g = np.hypot(cv2.Sobel(sm, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(sm, cv2.CV_32F, 0, 1, ksize=3)); g = cv2.dilate(g, np.ones((3, 3)))
    return g[(GRID[:, 1]/2).astype(int).clip(0, H5//2-1), (GRID[:, 0]/2).astype(int).clip(0, W5//2-1)] > 20

def flow(a, b, p):
    q, ok = lk(a, b, p, 0.5)
    if ok.sum() < 300: q, ok = lk(a, b, p, 1.5)
    return q, ok

def seq_ransac(src, dst, thr, minfrac=0.08, maxl=4):
    rem = np.arange(len(src)); groups = []; n0 = len(src)
    while len(rem) >= max(20, minfrac*n0) and len(groups) < maxl:
        M, inl = cv2.estimateAffinePartial2D(src[rem], dst[rem], method=cv2.RANSAC, ransacReprojThreshold=thr, maxIters=600, confidence=0.995)
        if M is None: break
        inl = inl.ravel().astype(bool)
        if inl.sum() < max(20, minfrac*n0): break
        groups.append(rem[inl]); rem = rem[~inl]
    return groups

def pair_layers(frames, n, base):
    """layers for pair (n-1 -> n); grouping on (n-1 -> base) baseline. returns list of (grid ids, 3x3 pair similarity)"""
    a, b = frames[n-1], frames[n]; sel = GID[GRID_OK & textured(a)]; p = GRID[sel]
    q, ok = flow(a, b, p); sel, p, q = sel[ok], p[ok], q[ok]
    groups = None
    if base < n-1:
        r, ok2 = flow(a, frames[base], p)
        if ok2.sum() >= 50:
            gl = seq_ransac(p[ok2], r[ok2], 1.5); idx = np.where(ok2)[0]
            if gl and len(gl[0]) >= 0.3*ok2.sum(): groups = [idx[g] for g in gl]
    if groups is None: groups = seq_ransac(p, q, 1.0)
    out = []
    for g in groups:
        M = sim_irls(p[g], q[g]); out.append((sel[g], M, p[g]))
    return out

def compose(Ms):
    T = np.eye(3)
    for M in Ms: T = M @ T
    return T

def params(M):   # centre-referenced (dx px, dy px, ln s, rot rad)
    c = np.array([W5/2, H5/2, 1.]); q = M @ c; s = np.hypot(M[0, 0], M[1, 0])
    return np.array([q[0]-c[0], q[1]-c[1], np.log(s), np.arctan2(M[1, 0], M[0, 0])])

def from_params(v):
    dx, dy, ls, r = v; s = np.exp(ls); A = s*np.array([[np.cos(r), -np.sin(r)], [np.sin(r), np.cos(r)]]); c = np.array([W5/2, H5/2])
    t = c + np.array([dx, dy]) - A @ c; return np.array([[A[0, 0], A[0, 1], t[0]], [A[1, 0], A[1, 1], t[1]], [0, 0, 1.]])

def solve_move(frames, a, b):
    pairs = list(range(a, b+1)); NP = len(pairs)
    layers = []   # dict cells(set), per{pi: (M, pts)}, last params, last pi
    for pi, n in enumerate(pairs):
        L = pair_layers(frames, n, max(n-6, a-1))
        used = set()
        for ids, M, pts in L:
            cs = set(ids.tolist()); pv = params(M); best, bs = None, 0.0
            for li, ly in enumerate(layers):
                if li in used: continue
                if ly['lastpi'] == pi-1:
                    j = len(cs & ly['cells'])/max(1, len(cs | ly['cells']))
                    if j >= 0.2 and j > bs: best, bs = li, j
            if best is None:   # motion continuity fallback for a layer absent in the previous pair
                for li, ly in enumerate(layers):
                    if li in used or ly['lastpi'] >= pi-1: continue
                    d = abs(pv[0]-ly['lastp'][0]) + abs(pv[1]-ly['lastp'][1]) + 50*abs(pv[2]-ly['lastp'][2])
                    if d < 1.0 and (best is None or d < bs): best, bs = li, d
            if best is None: layers.append(dict(cells=cs, per={}, lastp=pv, lastpi=pi, sup=0)); best = len(layers)-1
            ly = layers[best]; ly['cells'] = cs; ly['per'][pi] = (M, pts); ly['lastp'] = pv; ly['lastpi'] = pi; ly['sup'] += len(ids); used.add(best)
    layers = [ly for ly in layers if len(ly['per']) >= max(1, 0.3*NP)]
    if not layers: return dict(status='cannot', error='no persistent layer')
    layers = sorted(layers, key=lambda ly: -ly['sup'])[:3]; KL = len(layers)
    # ---- parallax fit: p_kn = r_n + w_k T_n  (normalised units)
    Pm = np.full((KL, NP, 3), np.nan)
    for k, ly in enumerate(layers):
        for pi, (M, _) in ly['per'].items(): v = params(M); Pm[k, pi] = [v[0]/FS, v[1]/FS, v[2]]
    path = np.array([np.nansum(np.linalg.norm(Pm[k], axis=1)) for k in range(KL)]); w = path/max(path.max(), 1e-12)
    r = np.zeros((NP, 2)); Tn = np.zeros((NP, 3))
    for it in range(40):
        for pi in range(NP):
            ks = [k for k in range(KL) if not np.isnan(Pm[k, pi, 0])]
            if not ks: continue
            A = []; y = []
            for k in ks:
                A.append([1, 0, w[k], 0, 0]); y.append(Pm[k, pi, 0]); A.append([0, 1, 0, w[k], 0]); y.append(Pm[k, pi, 1]); A.append([0, 0, 0, 0, w[k]]); y.append(Pm[k, pi, 2])
            s = np.linalg.lstsq(np.array(A), np.array(y), rcond=None)[0]; r[pi] = s[:2]; Tn[pi] = s[2:]
        for k in range(KL):
            ok = ~np.isnan(Pm[k, :, 0]); num = np.sum(Tn[ok]*(Pm[k, ok] - np.column_stack([r[ok], np.zeros(ok.sum())]))); den = np.sum(Tn[ok]**2)
            w[k] = num/den if den > 1e-15 else w[k]
        if w.max() > 1e-12: sc = np.abs(w).max(); w = w/sc; Tn = Tn*sc
    dolly = float(np.sum(np.abs(Tn[:, 2]))); lat = float(np.sum(np.hypot(Tn[:, 0], Tn[:, 1])))
    strong = dolly >= 0.1*lat and dolly > 0
    order = list(np.argsort(w))   # far (small w) -> near (large w)
    if not strong and KL >= 2:
        ends = (order[0], order[-1])
        if layers[ends[1]]['sup'] > layers[ends[0]]['sup']: order = order[::-1]
    # fill pairs where a layer is missing with the parallax-model prediction
    full = []
    for k, ly in enumerate(layers):
        Ms = []
        rots = [params(M)[3] for M, _ in ly['per'].values()]; rot_med = float(np.median(rots)) if rots else 0.0
        for pi in range(NP):
            if pi in ly['per']: Ms.append(ly['per'][pi][0])
            else:
                v = np.r_[r[pi] + w[k]*Tn[pi, :2], w[k]*Tn[pi, 2]]; Ms.append(from_params([v[0]*FS, v[1]*FS, v[2], 0.0]))
        full.append(Ms)
    # members at frame a-1 (first pair where the layer exists; frame index of that pair's start)
    p0mem = []
    for k, ly in enumerate(layers):
        pi0 = min(ly['per']); p0mem.append((pi0, ly['per'][pi0][1]))
    midc = {k: int(sum(1 for p in p0mem[k][1] if band_of(p[1]) == 'M')) for k in range(KL)}
    names = assign_names([int(o) for o in order], midc)
    lay = {}
    for nm, k in names.items():
        g = summ(compose(full[k])); g['path'] = float(sum(speed(summ(M)) for M in full[k])); lay[nm] = g
    lname = {v: kk for kk, v in names.items()}
    pts0, labs0 = [], []
    for k in range(KL):
        if p0mem[k][0] == 0:
            for p in p0mem[k][1]: pts0.append(p); labs0.append(lname.get(k, 'far'))
    blab = band_labels(pts0, labs0) if KL > 1 else {kk: 'far' for kk in BANDS}
    members = {nm: dict(frame_offset=int(p0mem[k][0]), pts=[[float(x), float(y)] for x, y in p0mem[k][1][:400]]) for nm, k in names.items()}
    wf, wn = w[names['far']], w[names['near']]
    dr = float(wn/wf) if (strong and KL >= 2 and wf > 1e-3 and names['far'] != names['near']) else None
    return dict(status='ok', nlayers=KL, layers=lay, scale_ratio=lay['char']['scale'], pan=lay['far']['dx'], tilt=lay['far']['dy'], roll=lay['far']['rot'],
                parallax_screen=lay['near']['path']/lay['far']['path'] if lay['far']['path'] > 1e-9 else None, depth_ratio=dr, w=[float(x) for x in w],
                dolly_strong=bool(strong), members=members, band_labels=blab, coverage=[round(len(ly['per'])/NP, 3) for ly in layers])

if __name__ == '__main__':
    video, mv, outp = sys.argv[1:4]; moves = json.load(open(mv))
    need = set()
    for a, b in moves: need |= set(range(max(1, a-7), b+1))
    frames = load_frames(video, need); res = []
    for a, b in moves:
        t0 = time.time()
        try: r = solve_move(frames, a, b)
        except Exception as e: r = dict(status='cannot', error=repr(e)[:200])
        r.update(a=a, b=b, sec=round(time.time()-t0, 1)); res.append(r)
        print(a, b, r['status'], {k: (round(r[k], 3) if isinstance(r.get(k), float) else r.get(k)) for k in ('scale_ratio', 'pan', 'tilt', 'roll', 'parallax_screen', 'nlayers')}, r['sec'], flush=True)
        json.dump(res, open(outp, 'w'))
