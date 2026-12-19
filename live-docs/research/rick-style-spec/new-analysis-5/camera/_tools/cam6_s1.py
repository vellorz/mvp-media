#!/usr/bin/env python3
"""cam6_s1.py VIDEO MOVES.json OUT.json - Solver S1 (v6): sparse Shi-Tomasi/LK feature tracks (phase-correlation initialised),
chained segments of <= 30 f, focal length by rotation self-calibration over the video, calibrated card-world model per segment
x1 ~ K (R x0n + rho_k t) (fronto-parallel cards sharing R, t; rho = inverse depth), cards named far/char/near by rho.
See new-analysis-5/camera/PREREG_camera_v6.md."""
import sys, json, time, numpy as np, cv2
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Rot
sys.path.insert(0, '/root/work/tools6'); from cam6_lib import *
SEGMAX = 30
LKP = dict(winSize=(21, 21), maxLevel=4, criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 30, 0.01))
CAPM = caption_mask()
_HW = {}
def _sp(r, x, y):
    dx, dy = float(x), float(y)
    if 0 < x < r.shape[1]-1:
        l, c, rr = r[y, x-1], r[y, x], r[y, x+1]; den = l - 2*c + rr; dx += 0.5*(l - rr)/den if abs(den) > 1e-9 else 0
    if 0 < y < r.shape[0]-1:
        l, c, rr = r[y-1, x], r[y, x], r[y+1, x]; den = l - 2*c + rr; dy += 0.5*(l - rr)/den if abs(den) > 1e-9 else 0
    return dx, dy
TPL = [(y0, y1, x0, x1) for (y0, y1) in ((0.04, 0.24), (0.24, 0.44), (0.44, 0.64), (0.76, 0.96)) for (x0, x1) in ((0.05, 0.45), (0.55, 0.95))]
def gshift(a, b):
    """S1 global shift a->b (px at 540): median of 8 normalised template matches (regions of frame a searched in frame b, 1/4 res,
    sub-pixel parabola); the median peak score is the cut test (amendment A2: replaces phase correlation, which failed on whip blur)"""
    qa = cv2.resize(a, (135, 240), interpolation=cv2.INTER_AREA).astype(np.float32); qb = cv2.resize(b, (135, 240), interpolation=cv2.INTER_AREA).astype(np.float32)
    out = []
    for y0, y1, x0, x1 in TPL:
        Y0, Y1, X0, X1 = int(y0*240), int(y1*240), int(x0*135), int(x1*135)
        r = cv2.matchTemplate(qb, qa[Y0:Y1, X0:X1], cv2.TM_CCOEFF_NORMED); _, mx, _, loc = cv2.minMaxLoc(r); dx, dy = _sp(r, *loc)
        out.append(((dx - X0)*4, (dy - Y0)*4, mx))
    o = np.array(out); good = o[:, 2] > 0.5; sc = float(np.median(o[:, 2]))
    g = np.median(o[good, :2], 0) if good.sum() >= 2 else np.median(o[:, :2], 0)
    return g, sc, sc

def lk(a, b, p, g, fb=0.5):
    p = p.astype(np.float32).reshape(-1, 1, 2); q0 = (p + g.astype(np.float32).reshape(1, 1, 2))
    q, st, _ = cv2.calcOpticalFlowPyrLK(a, b, p, q0.copy(), flags=cv2.OPTFLOW_USE_INITIAL_FLOW, **LKP)
    r, st2, _ = cv2.calcOpticalFlowPyrLK(b, a, q, p.copy(), flags=cv2.OPTFLOW_USE_INITIAL_FLOW, **LKP)
    e = np.linalg.norm((r - p).reshape(-1, 2), axis=1); q = q.reshape(-1, 2)
    ok = (st.ravel() == 1) & (st2.ravel() == 1) & (e < fb) & (q[:, 0] >= 0) & (q[:, 0] < W5) & (q[:, 1] >= 0) & (q[:, 1] < H5)
    return q, ok

def detect(img):
    c = cv2.goodFeaturesToTrack(img, 900, 0.01, 7, mask=CAPM, blockSize=5)
    return np.zeros((0, 2), np.float32) if c is None else c.reshape(-1, 2)

def track_move(fr):
    """fr: list of frames (index 0 = frame a-1). Returns pairs info and segments.
    pair kind per pair index i (frames i-1 -> i, i = 1..T-1): 'seg' (inside a tracked segment), 'cut', 'global'."""
    T = len(fr); G = [None]*T; kind = [None]*T
    for i in range(1, T): G[i] = gshift(fr[i-1], fr[i])
    segs = []; i = 0   # segment: dict s (start frame idx), e (end idx), tracks array (n_pts, e-s+1, 2)
    while i < T-1:
        p0 = detect(fr[i]); cur = [p0]; alive = np.arange(len(p0)); s = i
        while i < T-1 and (i - s) < SEGMAX:
            g, resp, ncc = G[i+1]
            q, ok = lk(fr[i], fr[i+1], cur[-1][alive] if False else cur[-1], g)
            surv = ok & np.isin(np.arange(len(q)), alive)
            if ncc < 0.4 and surv.sum() < 0.3*max(1, len(alive)):
                break   # cut (or untrackable) at pair i+1: close segment
            if surv.sum() < max(40, 0.4*len(p0)): break
            md = np.median(q[surv] - cur[-1][surv], 0)
            if np.linalg.norm(g) > 10 and np.linalg.norm(md - g) > max(3.0, 0.2*np.linalg.norm(g)): break   # LK lost in blur: whip pair
            alive = np.where(surv)[0]; cur.append(q); i += 1
        if i > s:
            tr = np.stack(cur, 1)[alive]; segs.append(dict(s=s, e=i, tr=tr))
            for k in range(s+1, i+1): kind[k] = 'seg'
            continue
        # no pair could be tracked from frame i: classify pair i+1
        g, resp, ncc = G[i+1]
        kind[i+1] = 'cut' if ncc < 0.4 else 'global'; i += 1
    return G, kind, segs

def focal_candidates(segs):
    out = []
    grid = np.exp(np.linspace(np.log(0.5*W5), np.log(3.0*W5), 70))
    for sg in segs:
        tr = sg['tr']
        if len(tr) < 50: continue
        x0, x1 = tr[:, 0].astype(np.float32), tr[:, -1].astype(np.float32)
        H, inl = cv2.findHomography(x0, x1, cv2.RANSAC, 1.0)
        if H is None or inl.sum() < 0.7*len(tr): continue
        costs = []; angs = []
        for f in grid:
            K = np.array([[f, 0, W5/2], [0, f, H5/2], [0, 0, 1.]]); M = np.linalg.inv(K) @ H @ K; M = M/np.cbrt(np.linalg.det(M))
            s = np.linalg.svd(M, compute_uv=False); costs.append((s[0]-s[2])/s[1])
            u, _, vt = np.linalg.svd(M); angs.append(np.degrees(np.linalg.norm(Rot.from_matrix(u @ vt).as_rotvec())) if np.linalg.det(u @ vt) > 0 else 0)
        j = int(np.argmin(costs))
        if 2 <= j <= len(grid)-3 and angs[j] >= 1.0 and costs[j] < 0.002 and costs[j] < 0.2*min(costs[0], costs[-1]):
            out.append(dict(f=float(grid[j]), ang=float(angs[j]), cost=float(costs[j])))
    return out

def proj(K, R, t, rho, xn):
    p = xn @ R.T + rho[:, None]*t[None, :]; p = p @ K.T; return p[:, :2]/p[:, 2:3]

def fit_segment(K, x0, x1, othr=3.0):
    """card-world fit start->end. returns R, t, rho (cards), labels per point (-1 outlier)"""
    Ki = np.linalg.inv(K); n = len(x0); xn = np.c_[x0, np.ones(n)] @ Ki.T
    rem = np.arange(n); groups = []
    while len(rem) >= max(12, 0.03*n) and len(groups) < 4:
        H, inl = cv2.findHomography(x0[rem].astype(np.float32), x1[rem].astype(np.float32), cv2.RANSAC, othr/2)
        if H is None: break
        inl = inl.ravel().astype(bool)
        if inl.sum() < max(12, 0.03*n): break
        groups.append((rem[inl], H)); rem = rem[~inl]
    if not groups: return None
    def decomp(H):
        M = Ki @ H @ K; lam = 0.5*(np.linalg.norm(M[:, 0]) + np.linalg.norm(M[:, 1])); M = M/lam
        if M[2, 2] < 0: M = -M
        u, _, vt = np.linalg.svd(M[:, :2], full_matrices=False); C = u @ vt; r3 = np.cross(C[:, 0], C[:, 1]); R = np.column_stack([C, r3])
        return R, M[:, 2] - r3
    R0, v0 = decomp(groups[0][1]); rv0 = Rot.from_matrix(R0).as_rotvec()
    def resid_pts(R, t, rho):   # residual of every point to every card (n, K)
        return np.stack([np.linalg.norm(proj(K, R, t, np.full(n, r), xn) - x1, axis=1) for r in rho], 1)
    best = None
    cand_t = [v0] + [decomp(H)[1] for _, H in groups[1:]]
    for ci, tv in enumerate(cand_t):
        tn = np.linalg.norm(tv)
        t = tv/tn if tn > 1e-9 else np.array([0, 0, 1.0])
        # rho per group by projection of each group's v on t
        rho = []
        for _, H in groups:
            R, v = decomp(H); rho.append(float(v @ t))
        rho = np.array(rho); lab = np.argmin(resid_pts(R0, t, rho), 1)
        x = np.r_[rv0, t, rho]
        for rnd in range(3):
            def fun(x):
                R = Rot.from_rotvec(x[:3]).as_matrix(); tt = x[3:6]; rr = x[6:]
                return (proj(K, R, tt, rr[lab], xn) - x1).ravel()
            try: sol = least_squares(fun, x, loss='huber', f_scale=1.0, max_nfev=60)
            except Exception: break
            x = sol.x; R = Rot.from_rotvec(x[:3]).as_matrix(); E = resid_pts(R, x[3:6], x[6:]); lab = np.argmin(E, 1)
        E = resid_pts(Rot.from_rotvec(x[:3]).as_matrix(), x[3:6], x[6:]); emin = E.min(1); cost = float(np.sum(np.minimum(emin, othr)**2))
        if best is None or cost < best[0]: best = (cost, x.copy(), np.where(emin <= othr, np.argmin(E, 1), -1))
        if len(groups) == 1: break
    cost, x, lab = best
    R = Rot.from_rotvec(x[:3]).as_matrix(); t = x[3:6]; rho = x[6:]
    if np.sum([rho[k]*(lab == k).sum() for k in range(len(rho))]) < 0: t, rho = -t, -rho   # gauge: depths positive
    # merge cards whose predictions differ by < 1 px on average, drop cards with < 12 members
    keep = [k for k in range(len(rho)) if (lab == k).sum() >= 10]
    if not keep: keep = [int(np.bincount(lab[lab >= 0], minlength=len(rho)).argmax())] if (lab >= 0).any() else [0]
    order = sorted(keep, key=lambda k: rho[k]); merged = [[order[0]]]
    for k in order[1:]:
        j = merged[-1][-1]; d = np.mean(np.linalg.norm(proj(K, R, t, np.full(n, rho[k]), xn) - proj(K, R, t, np.full(n, rho[j]), xn), axis=1))
        if d < 1.0: merged[-1].append(k)
        else: merged.append([k])
    newrho = []; newlab = np.full(n, -1)
    for gi, grp in enumerate(merged):
        mem = np.isin(lab, grp); newlab[mem] = gi
        newrho.append(float(np.average([rho[k] for k in grp], weights=[max(1, (lab == k).sum()) for k in grp])))
    return R, t, np.array(newrho), newlab

def fit_fixed(K, x0, x1, lab, R0, t0, rho0):
    """card-world fit on a short window with point labels fixed (from the long labelling window)"""
    Ki = np.linalg.inv(K); n = len(x0); xn = np.c_[x0, np.ones(n)] @ Ki.T; sel = lab >= 0
    def fun(x):
        R = Rot.from_rotvec(x[:3]).as_matrix(); return (proj(K, R, x[3:6], x[6:][lab[sel]], xn[sel]) - x1[sel]).ravel()
    sol = least_squares(fun, np.r_[Rot.from_matrix(R0).as_rotvec(), t0, rho0], loss='huber', f_scale=1.0, max_nfev=80)
    x = sol.x; return Rot.from_rotvec(x[:3]).as_matrix(), x[3:6], x[6:]

def long_track(fr, G, kind, s, p, maxlen=90):
    """track points p (at frame s) forward through 'seg' pairs up to maxlen frames while >= 30 % survive; returns end positions, alive, end idx"""
    cur = p.astype(np.float32).copy(); alive = np.ones(len(p), bool); end = s
    for i in range(s+1, min(len(fr), s+maxlen+1)):
        if kind[i] != 'seg': break
        q, ok = lk(fr[i-1], fr[i], cur, G[i][0]); nal = alive & ok
        if nal.sum() < max(30, 0.3*len(p)): break
        alive, cur, end = nal, q, i
    return cur, alive, end

def card_H(K, R, t, rho):
    return K @ (R + rho*np.outer(t, [0, 0, 1.0])) @ np.linalg.inv(K)

def solve_move(fr, K, G, kind, segs):
    T = len(fr); NP = T-1
    pairM = {nm: [None]*T for nm in ('far', 'char', 'near')}   # per-pair similarity per layer (index = pair end frame)
    segH = []   # (s, e, {name: H}, R)
    first = None
    for sg in segs:
        tr = sg['tr']; x0, x1 = tr[:, 0].astype(float), tr[:, -1].astype(float)
        fit = None
        if len(tr) >= 20:
            xl, al, endl = long_track(fr, G, kind, sg['s'], tr[:, 0])
            fitL = fit_segment(K, x0[al], xl[al].astype(float), othr=3.0 + 0.04*(endl - sg['s'])) if (endl > sg['e'] and al.sum() >= 20) else None
            if fitL is not None and len(fitL[2]) >= 2:
                labL = np.full(len(tr), -1); labL[np.where(al)[0]] = fitL[3]; nL = endl - sg['s']; ns = sg['e'] - sg['s']
                R0 = fit_segment(K, x0, x1); R0 = R0[0] if R0 is not None else np.eye(3)
                try:
                    R, t, rho = fit_fixed(K, x0, x1, labL, R0, fitL[1]*ns/nL, fitL[2])
                    fit = (R, t, rho, labL)
                except Exception: fit = None
            if fit is None: fit = fit_segment(K, x0, x1)
        if fit is None:
            # too few points: similarity of all tracks, rotation unknown
            M = sim_irls(x0, x1) if len(tr) >= 3 else from_params([*G[sg['e']][0], 0, 0])
            Hs = {nm: M for nm in pairM}; R = np.eye(3); names = None; lab = np.zeros(len(tr), int); idmap = {nm: 0 for nm in pairM}
        else:
            R, t, rho, lab = fit
            ids = list(range(len(rho)))   # already far->near by rho
            midc = {k: int(sum(1 for p, l in zip(x0, lab) if l == k and band_of(p[1]) == 'M')) for k in ids}
            idmap = assign_names(ids, midc); Hs = {nm: card_H(K, R, t, rho[k]) for nm, k in idmap.items()}
        segH.append((sg['s'], sg['e'], Hs, R))
        # per-pair similarities of each layer's members
        for nm, k in idmap.items():
            mem = lab == k
            for i in range(sg['s']+1, sg['e']+1):
                j = i - sg['s']
                pairM[nm][i] = sim_irls(tr[mem, j-1], tr[mem, j]) if mem.sum() >= 6 else sim_irls(tr[:, j-1], tr[:, j])
        if first is None and sg['s'] == 0:
            first = (x0, lab, idmap)
    # labelling track (frame a-1 members): one long track from frame 0 (up to 90 f, while >= 30 % survive) so that slow starts still show parallax
    p0 = detect(fr[0]); cur = p0.copy(); alive = np.ones(len(p0), bool); end = 0
    for i in range(1, min(T, 91)):
        if kind[i] != 'seg': break
        q, ok = lk(fr[i-1], fr[i], cur, G[i][0]); nal = alive & ok
        if nal.sum() < max(30, 0.3*len(p0)): break
        alive, cur, end = nal, q, i
    if end >= 1 and alive.sum() >= 20:
        fit = fit_segment(K, p0[alive].astype(float), cur[alive].astype(float))
        if fit is not None and len(fit[2]) >= 2:
            x0l = p0[alive].astype(float); labl = fit[3]; ids = list(range(len(fit[2])))
            midc = {k: int(sum(1 for p, l in zip(x0l, labl) if l == k and band_of(p[1]) == 'M')) for k in ids}
            first = (x0l, labl, assign_names(ids, midc))
    # bridge pairs
    for i in range(1, T):
        if kind[i] == 'seg': continue
        for nm in pairM:
            if kind[i] == 'global':
                pairM[nm][i] = from_params([G[i][0][0], G[i][0][1], 0.0, 0.0])
            else:   # cut: mean of neighbouring pairs
                nb = [pairM[nm][j] for j in (i-1, i+1) if 1 <= j < T and kind[j] == 'seg' and pairM[nm][j] is not None]
                pairM[nm][i] = from_params(np.mean([params(M) for M in nb], 0)) if nb else np.eye(3)
    # chain: start->end per layer = segments' card homographies and bridge-pair similarities in time order
    lay = {}; Rtot = np.eye(3); f = K[0, 0]
    events = sorted([(s, e, 'seg', Hs, R) for s, e, Hs, R in segH] + [(i-1, i, kind[i], None, None) for i in range(1, T) if kind[i] != 'seg'])
    for nm in pairM:
        Mt = np.eye(3)
        for s, e, kd, Hs, R in events:
            Mt = (Hs[nm] if kd == 'seg' else pairM[nm][e]) @ Mt
        g = summ(Mt); g['path'] = float(sum(speed(summ(pairM[nm][i])) for i in range(1, T) if pairM[nm][i] is not None)); lay[nm] = g
    for s, e, kd, Hs, R in events:
        if kd == 'seg': Rtot = R @ Rtot
        elif kd == 'global':
            dx, dy = G[e][0]; Rtot = Rot.from_euler('xy', [-np.arctan2(dy, f), np.arctan2(dx, f)]).as_matrix() @ Rtot   # rotation-only whip
        else:
            nbs = [(Rs, ee-ss) for ss, ee, kk, hh, Rs in events if kk == 'seg' and (ee == s or ss == e)]
            if nbs: Rtot = Rot.from_rotvec(np.mean([Rot.from_matrix(Rs).as_rotvec()/max(1, ln) for Rs, ln in nbs], 0)).as_matrix() @ Rtot
    prof = [speed(summ(pairM['far'][i])) for i in range(1, T)]
    blab = {k: 'far' for k in BANDS}; members = {nm: dict(frame_offset=0, pts=[]) for nm in pairM}
    if first is not None:
        x0, lab, idmap = first; inv = {}
        for nm, k in idmap.items(): inv.setdefault(k, nm)
        pts, labs = [], []
        for p, l in zip(x0, lab):
            if l >= 0 and l in inv: pts.append(p); labs.append({v: kk for kk, v in idmap.items()}.get(l, inv[l]))
        if len(set(idmap.values())) > 1: blab = band_labels(pts, labs)
        for nm, k in idmap.items(): members[nm] = dict(frame_offset=0, pts=[[float(a), float(b)] for a, b in x0[lab == k][:400]])
    return dict(status='ok', layers=lay, scale_ratio=lay['char']['scale'], pan=lay['far']['dx'], tilt=lay['far']['dy'], roll=rot_roll(Rtot),
                parallax_screen=lay['near']['path']/lay['far']['path'] if lay['far']['path'] > 1e-9 else None,
                nlayers=int(len(set(first[2].values()))) if first else 1, band_labels=blab, members=members, far_profile=[round(x, 4) for x in prof],
                ease=ease_class(prof), n_segments=len(segs), n_cut=int(sum(1 for k in kind if k == 'cut')), n_global=int(sum(1 for k in kind if k == 'global')))

if __name__ == '__main__':
    video, mv, outp = sys.argv[1:4]; moves = json.load(open(mv))
    need = set()
    for a, b in moves: need |= set(range(max(1, a-1), b+1))
    frames = load_frames(video, need); t0 = time.time()
    tracked = []
    for a, b in moves:
        fr = [frames[n] for n in range(max(1, a-1), b+1) if n in frames]
        try: tracked.append(track_move(fr))
        except Exception as e: tracked.append(e)
    cands = sum([focal_candidates(tk[2]) for tk in tracked if not isinstance(tk, Exception)], [])
    if len(cands) >= 3: f = float(np.median([c['f'] for c in cands])); fsrc = 'self-calibration'
    else: f = 1.3*W5; fsrc = 'default 1.3 W (fewer than 3 qualifying segments)'
    K = np.array([[f, 0, W5/2], [0, f, H5/2], [0, 0, 1.]])
    print('focal', f, 'px at 540 =', f/W5, 'W;', fsrc, len(cands), 'candidates', round(time.time()-t0), 's', flush=True)
    res = []
    for (a, b), tk in zip(moves, tracked):
        t1 = time.time(); fr = [frames[n] for n in range(max(1, a-1), b+1) if n in frames]
        try:
            if isinstance(tk, Exception): raise tk
            r = solve_move(fr, K, *tk)
        except Exception as e: r = dict(status='cannot', error=repr(e)[:200])
        r.update(a=a, b=b, sec=round(time.time()-t1, 1), focal_W=round(f/W5, 4), focal_src=fsrc, focal_n=len(cands)); res.append(r)
        print(a, b, r['status'], {k: (round(r[k], 3) if isinstance(r.get(k), float) else r.get(k)) for k in ('scale_ratio', 'pan', 'tilt', 'roll', 'parallax_screen', 'nlayers', 'ease', 'n_segments', 'n_cut', 'n_global')}, r['sec'], flush=True)
    json.dump(res, open(outp, 'w'))
