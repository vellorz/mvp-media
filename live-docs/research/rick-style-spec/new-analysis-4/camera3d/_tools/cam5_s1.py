#!/usr/bin/env python3
"""cam5_s1.py VIDEO MOVES.json OUT.json - Method S1: LK feature tracks -> essential-matrix / homography decomposition chain
-> card-world bundle adjustment (3 fronto-parallel cards, scipy least_squares). See PREREG_camera3d.md."""
import sys, json, time, numpy as np, cv2
from scipy.optimize import least_squares
from scipy.sparse import lil_matrix
sys.path.insert(0, '/root/work/tools5'); from cam5_lib import *
NFEV, ROUNDS, DEBUG = 60, 3, False
K = np.array([[FOCAL, 0, W5/2], [0, FOCAL, H5/2], [0, 0, 1.]]); Ki = np.linalg.inv(K)

def track(fr):
    T = len(fr); mask0 = caption_mask(); P = []   # list of tracks: dict start, pts list
    def detect(img, alive_pts):
        m = mask0.copy()
        for x, y in alive_pts: cv2.circle(m, (int(x), int(y)), 7, 0, -1)
        c = cv2.goodFeaturesToTrack(img, 1000, 0.01, 7, mask=m, blockSize=5)
        return [] if c is None else c.reshape(-1, 2)
    for p in detect(fr[0], []): P.append(dict(s=0, p=[p]))
    for t in range(1, T):
        alive = [tr for tr in P if tr['s'] + len(tr['p']) == t]
        if alive:
            q, ok = lk(fr[t-1], fr[t], np.array([tr['p'][-1] for tr in alive]))
            for tr, qq, o in zip(alive, q, ok):
                if o: tr['p'].append(qq)
        alive = [tr for tr in P if tr['s'] + len(tr['p']) == t+1]
        if len(alive) < 600:
            for p in detect(fr[t], [tr['p'][-1] for tr in alive]): P.append(dict(s=t, p=[p]))
    return P

def obs_at(P, t):
    idx, pts = [], []
    for j, tr in enumerate(P):
        k = t - tr['s']
        if 0 <= k < len(tr['p']): idx.append(j); pts.append(tr['p'][k])
    return np.array(idx, int), np.array(pts, float).reshape(-1, 2)

def keyframes(P, T):
    kf = [0]
    for t in range(1, T):
        i0, p0 = obs_at(P, kf[-1]); i1, p1 = obs_at(P, t)
        com, a, b = np.intersect1d(i0, i1, return_indices=True)
        med = np.median(np.linalg.norm(p1[b] - p0[a], axis=1)) if len(com) >= 20 else 99
        if med >= 8 or t - kf[-1] >= 10 or len(com) < 60: kf.append(t)
    if kf[-1] != T-1: kf.append(T-1)
    return kf

def rot_ypr(R):
    pitch = np.degrees(np.arcsin(np.clip(R[2, 1], -1, 1))); yaw = np.degrees(np.arctan2(-R[2, 0], R[2, 2])); roll = np.degrees(np.arctan2(-R[0, 1], R[1, 1]))
    return float(yaw), float(pitch), float(roll)

def plane_H(R, t, Z):   # world = camera 0; plane z = Z (n = e3): x_cam = R X + t
    return K @ (R + np.outer(t, [0, 0, 1.0/Z])) @ Ki

def solve_move(fr):
    T = len(fr); P = track(fr); kf = keyframes(P, T); m = len(kf)
    O = [obs_at(P, t) for t in kf]
    Rw = [np.eye(3)]; tw = [np.zeros(3)]; Xw = {}; modes = []; prev = None   # prev = (scale, median flow) of the last E pair
    for i in range(m-1):
        (i0, p0), (i1, p1) = O[i], O[i+1]; com, a, b = np.intersect1d(i0, i1, return_indices=True)
        R, t, mode = np.eye(3), np.zeros(3), 'none'
        if len(com) >= 15:
            x1, x2 = p0[a], p1[b]; med = float(np.median(np.linalg.norm(x2-x1, axis=1)))
            E, mE = cv2.findEssentialMat(x1, x2, K, cv2.RANSAC, 0.999, 1.0)
            Hh, mH = cv2.findHomography(x1, x2, cv2.RANSAC, 1.0)
            inE = int(mE.sum()) if (E is not None and E.shape == (3, 3)) else 0; inH = int(mH.sum()) if Hh is not None else 0
            useE = inE > 1.1*inH and med > 1.0
            if useE:
                _, R, tt, mP = cv2.recoverPose(E, x1, x2, K, mask=mE.copy()); tt = tt.ravel()
                if np.degrees(np.linalg.norm(cv2.Rodrigues(R)[0])) > 20: useE = False; R = np.eye(3)   # implausible jump: fall back to H
            if useE:
                mode = 'E'
                if prev is not None and len(prev) > 2 and float(np.dot(tt, prev[2])) < -0.5: tt = -tt   # direction continuity (sign flip of a weak E)
                good = mP.ravel() > 0
                if good.sum() < 8: good = mE.ravel() > 0
                Pm1 = K @ np.hstack([np.eye(3), np.zeros((3, 1))]); Pm2 = K @ np.hstack([R, tt[:, None]])
                X4 = cv2.triangulatePoints(Pm1, Pm2, x1[good].T, x2[good].T); X1 = (X4[:3]/X4[3]).T
                ids = com[good]; z1 = X1[:, 2]; ok = z1 > 1e-6
                known = [(k, j) for k, j in enumerate(ids) if j in Xw and ok[k]]
                if len(known) >= 10:
                    zk = np.array([(Rw[i] @ Xw[j] + tw[i])[2] for k, j in known]); s = float(np.median(zk/z1[[k for k, _ in known]]))
                elif prev is not None:
                    s = prev[0]*med/prev[1]
                else:
                    s = 1.0/float(np.median(z1[ok])) if ok.any() else 1.0
                if not np.isfinite(s) or s <= 0: s = prev[0]*med/prev[1] if prev else 1.0
                if prev is not None: s = float(np.clip(s, prev[0]*med/prev[1]/3, prev[0]*med/prev[1]*3))
                prev = (s, med, tt.copy())
                t = s*tt
                if DEBUG: print("pair", i, "inE", inE, "inH", inH, "med", round(med,2), "s", round(s,4), "t", np.round(tt,3), "rotdeg", np.round(np.degrees(cv2.Rodrigues(R)[0].ravel()),2), "known", len(known))
                for k, j in enumerate(ids):
                    if ok[k] and j not in Xw and 0.01 < s*z1[k] < 1e4: Xw[j] = Rw[i].T @ (s*X1[k] - tw[i])
            elif Hh is not None:
                n, Rs, ts, ns = cv2.decomposeHomographyMat(Hh, K)
                kbest = int(np.argmax([abs(v.ravel()[2]) for v in ns])); R = Rs[kbest]; t = np.zeros(3); mode = "H"   # translation left to the BA (scale of t/d unknown)
        modes.append(mode)
        Rw.append(R @ Rw[i]); tw.append(R @ tw[i] + t)
    # ---- layer init
    tracks_used = sorted(set(np.concatenate([o[0] for o in O]).tolist()))
    nobs = {j: 0 for j in tracks_used}
    for o in O:
        for j in o[0]: nobs[j] += 1
    tracks_used = [j for j in tracks_used if nobs[j] >= 2]
    if len(tracks_used) > 1200:
        rs = np.random.default_rng(0); tracks_used = sorted(rs.choice(tracks_used, 1200, replace=False).tolist())
    nE = modes.count('E'); Zw = {j: Xw[j][2] for j in tracks_used if j in Xw and Xw[j][2] > 0}
    first = {}
    for i, (ids, pts) in enumerate(O):
        for j, p in zip(ids, pts):
            if j not in first: first[j] = (i, p)
    if nE == 0 or len(Zw) < 30:
        L = 1; Zc = np.array([1.0]); lab = {j: 0 for j in tracks_used}
    else:
        # per-track depth sweep with the chained poses (plane-sweep of a fronto-parallel card through each track)
        zmed = float(np.median(list(Zw.values()))); cand = zmed*np.logspace(-1.3, 1.3, 48)
        per = {j: [] for j in tracks_used}
        for i, (ids, pts) in enumerate(O):
            for j, p in zip(ids, pts):
                if j in per: per[j].append((i, p))
        bestz = {}
        for j in tracks_used:
            i0, p0 = first[j]; d = Rw[i0].T @ (Ki @ np.array([p0[0], p0[1], 1.0])); C = -Rw[i0].T @ tw[i0]
            if abs(d[2]) < 1e-9: continue
            lam = (cand - C[2])/d[2]; X = C[None] + lam[:, None]*d[None]          # (48, 3)
            err = np.zeros(len(cand))
            for i, p in per[j]:
                xc = X @ Rw[i].T + tw[i]; z = np.where(xc[:, 2] > 1e-6, xc[:, 2], np.nan)
                err += (FOCAL*xc[:, 0]/z + W5/2 - p[0])**2 + (FOCAL*xc[:, 1]/z + H5/2 - p[1])**2
            if np.all(np.isnan(err)): continue
            k = int(np.nanargmin(err)); bestz[j] = cand[k]
        lz = (zmed/np.array(list(bestz.values()))).astype(np.float32).reshape(-1, 1)   # inverse depth (uniform uncertainty)
        _, lb, cen = cv2.kmeans(lz, 3, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 50, 1e-4), 5, cv2.KMEANS_PP_CENTERS)
        cen = np.log(zmed/np.maximum(cen.ravel(), 1e-3)); order = np.argsort(-cen); Zc = np.exp(cen[order]); remap = {int(o): r for r, o in enumerate(order)}
        L = 3; lab = {}
        for j, l in zip(bestz.keys(), lb.ravel()): lab[j] = remap[int(l)]
        for j in tracks_used:
            if j not in lab: lab[j] = 1
        sc = Zc[1]; Zc = Zc/sc; tw = [t/sc for t in tw]
        if DEBUG: print("init Zc", Zc, "counts", np.bincount(list(lab.values()), minlength=3), "modes", modes)
    # ---- bundle adjustment
    def xy_on(j, l, Rl, tl, Zl):   # back-project the first observation onto card l
        i, p = first[j]; d = Rl[i].T @ (Ki @ np.array([p[0], p[1], 1.0])); C = -Rl[i].T @ tl[i]
        lam = (Zl[l] - C[2])/d[2] if abs(d[2]) > 1e-9 else 1.0
        return (C + lam*d)[:2]
    obs = [(i, j, p) for i, (ids, pts) in enumerate(O) for j, p in zip(ids, pts) if j in lab]
    tid = {j: k for k, j in enumerate(sorted(lab))}; nT = len(tid)
    def run_ba(Rl, tl, Zl, lab):
        rv = [cv2.Rodrigues(R)[0].ravel() for R in Rl[1:]]
        x0 = np.concatenate([np.concatenate([np.r_[r, t] for r, t in zip(rv, tl[1:])]) if m > 1 else np.zeros(0),
                             np.log(Zl[[0, 2]]) if L == 3 else np.zeros(0),
                             np.concatenate([xy_on(j, lab[j], Rl, tl, Zl) for j in sorted(lab)])])
        npose = 6*(m-1); nz = 2 if L == 3 else 0
        oi = np.array([o[0] for o in obs]); oj = np.array([tid[o[1]] for o in obs]); op = np.array([o[2] for o in obs]); ol = np.array([lab[o[1]] for o in obs])
        logZ0 = np.log(Zl[[0, 2]]) if L == 3 else None
        def fun(x):
            Zx = np.array([np.exp(x[npose]), 1.0, np.exp(x[npose+1])]) if L == 3 else np.array([1.0])
            Rs = [np.eye(3)] + [cv2.Rodrigues(x[6*k:6*k+3])[0] for k in range(m-1)]; ts = [np.zeros(3)] + [x[6*k+3:6*k+6] for k in range(m-1)]
            XY = x[npose+nz:].reshape(-1, 2); Xp = np.column_stack([XY[oj], Zx[ol]])
            RR = np.stack(Rs)[oi]; TT = np.stack(ts)[oi]; Xc = np.einsum('nij,nj->ni', RR, Xp) + TT
            z = np.where(np.abs(Xc[:, 2]) < 1e-6, 1e-6, Xc[:, 2]); u = FOCAL*Xc[:, 0]/z + W5/2; v = FOCAL*Xc[:, 1]/z + H5/2
            res = np.column_stack([u - op[:, 0], v - op[:, 1]]).ravel()
            if L == 3: res = np.r_[res, 0.5*(x[npose:npose+2] - logZ0)]
            return res
        nres = 2*len(obs) + (2 if L == 3 else 0); S = lil_matrix((nres, len(x0)), dtype=int)
        for k in range(len(obs)):
            i = oi[k]
            if i > 0: S[2*k:2*k+2, 6*(i-1):6*i] = 1
            if L == 3 and ol[k] != 1: S[2*k:2*k+2, npose + (0 if ol[k] == 0 else 1)] = 1
            S[2*k:2*k+2, npose+nz+2*oj[k]:npose+nz+2*oj[k]+2] = 1
        if L == 3: S[2*len(obs), npose] = 1; S[2*len(obs)+1, npose+1] = 1
        r = least_squares(fun, x0, jac_sparsity=S, loss='huber', f_scale=1.0, method='trf', x_scale='jac', max_nfev=NFEV)
        x = r.x; Zx = np.array([np.exp(x[npose]), 1.0, np.exp(x[npose+1])]) if L == 3 else np.array([1.0])
        Rs = [np.eye(3)] + [cv2.Rodrigues(x[6*k:6*k+3])[0] for k in range(m-1)]; ts = [np.zeros(3)] + [x[6*k+3:6*k+6].copy() for k in range(m-1)]
        return Rs, ts, Zx, float(np.sqrt(np.mean(r.fun[:2*len(obs)]**2)))
    Zl = Zc.copy(); rms = None
    for rnd in range(ROUNDS):
        Rw, tw, Zl, rms = run_ba(Rw, tw, Zl, lab)
        if DEBUG: print("round", rnd, "Z", Zl, "rms", rms, "counts", np.bincount(list(lab.values()), minlength=3))
        if L == 1 or rnd == ROUNDS-1: break
        # re-assign each track to the card with the lowest reprojection error
        per = {j: [] for j in lab}
        for i, j, p in obs: per[j].append((i, p))
        for j in lab:
            best = None
            for l in range(3):
                XY = xy_on(j, l, Rw, tw, Zl); X = np.array([XY[0], XY[1], Zl[l]]); e = 0
                for i, p in per[j]:
                    xc = Rw[i] @ X + tw[i]; e += (FOCAL*xc[0]/xc[2] + W5/2 - p[0])**2 + (FOCAL*xc[1]/xc[2] + H5/2 - p[1])**2
                if best is None or e < best[0]: best = (e, l)
            lab[j] = best[1]
    # ---- outputs
    if L == 3:   # re-sort cards by depth (BA may swap) and rename
        order = list(np.argsort(-Zl)); Zs = Zl[order]; inv = {int(o): r for r, o in enumerate(order)}; lab = {j: inv[l] for j, l in lab.items()}
        Zs = Zs/Zs[1]; tw = [t/ (Zl[order[1]]) for t in tw]; Zl = Zs
    ids0, pts0 = O[0]; mem = [(p, lab[j]) for j, p in zip(ids0, pts0) if j in lab]
    present = sorted(set(l for _, l in mem)) if L == 3 else [0]
    names = assign_names(present, {l: sum(1 for p, ll in mem if ll == l and band_of(p[1]) == 'M') for l in present}) if L == 3 else dict(far=0, char=0, near=0)
    lay = {}
    for nm, l in names.items():
        Hm = plane_H(Rw[-1], tw[-1], Zl[l]); g = summ(Hm); pth = 0.0
        for i in range(1, m):
            Ha = plane_H(Rw[i-1], tw[i-1], Zl[l]); Hb = plane_H(Rw[i], tw[i], Zl[l]); pth += speed(summ(Hb @ np.linalg.inv(Ha)))
        g['path'] = pth; lay[nm] = g
    yaw, pitch, roll = rot_ypr(Rw[-1])
    lname = {v: k for k, v in names.items()}   # id -> one name (for members); several names may share an id
    members = {nm: [[float(p[0]), float(p[1])] for p, l in mem if l == names[nm]][:400] for nm in names}
    blab = band_labels([p for p, _ in mem], [lname.get(l, 'far') for _, l in mem]) if L == 3 else {k: 'far' for k in BANDS}
    return dict(status='ok', nlayers=len(present) if L == 3 else 1, layers=lay, scale_ratio=lay['char']['scale'], pan=lay['far']['dx'], tilt=lay['far']['dy'],
                roll=roll, yaw=yaw, pitch=pitch, parallax_screen=lay['near']['path']/lay['far']['path'] if lay['far']['path'] > 1e-9 else None,
                depth_ratio=float(Zl[names['far']]/Zl[names['near']]) if L == 3 else None, Z=[float(z) for z in Zl], members=members, members_frame=0,
                band_labels=blab, n_kf=m, modes=dict(E=modes.count('E'), H=modes.count('H'), none=modes.count('none')), rms_px=rms, n_tracks=len(lab))

if __name__ == '__main__':
    video, mv, outp = sys.argv[1:4]; moves = json.load(open(mv))
    need = set()
    for a, b in moves: need |= set(range(a-1, b+1))
    frames = load_frames(video, need); res = []
    for a, b in moves:
        t0 = time.time()
        try:
            fr = [frames[n] for n in range(a-1, b+1)]; r = solve_move(fr)
        except Exception as e:
            r = dict(status='cannot', error=repr(e)[:200])
        r.update(a=a, b=b, sec=round(time.time()-t0, 1)); res.append(r)
        print(a, b, r['status'], {k: (round(r[k], 3) if isinstance(r.get(k), float) else r.get(k)) for k in ('scale_ratio', 'pan', 'tilt', 'roll', 'parallax_screen', 'nlayers')}, r['sec'], flush=True)
        json.dump(res, open(outp, 'w'))
