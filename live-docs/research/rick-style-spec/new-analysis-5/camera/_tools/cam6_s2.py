#!/usr/bin/env python3
"""cam6_s2.py VIDEO MOVES.json OUT.json - Solver S2 (v6): dense DIS optical flow (pre-aligned by a coarse DIS pass); dense grid
trajectories by flow concatenation inside segments of <= 30 f (forward-backward checked); per segment 2D similarity motion
layers by sequential RANSAC on the segment's start->end trajectories + label re-assignment with a spatial median filter;
layers linked across segments by label overlap; depth order from the parallax line fit (segment level) with the sign fixed by
occlusion (forward-backward inconsistency along layer boundaries). Whip vs cut for photometric outlier pairs by ECC translation.
No 3D model, no focal length. See new-analysis-5/camera/PREREG_camera_v6.md (+ amendments)."""
import sys, json, time, numpy as np, cv2
sys.path.insert(0, '/root/work/tools6'); from cam6_lib import *
SEGMAX = 30; WS, HS = 270, 480; STEP = 6
DIS_M = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); DIS_U = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_ULTRAFAST)
GYc, GXc = np.mgrid[STEP//2:HS:STEP, STEP//2:WS:STEP]; GH, GW = GYc.shape
GP = np.stack([GXc.ravel(), GYc.ravel()], 1).astype(np.float32)          # grid at 270x480
GOK = ~((GP[:, 1]*2 >= CAP0) & (GP[:, 1]*2 < CAP1))

def small(img): return cv2.resize(img, (WS, HS), interpolation=cv2.INTER_AREA)
def coarse(a, b):
    qa = cv2.resize(a, (WS//2, HS//2), interpolation=cv2.INTER_AREA); qb = cv2.resize(b, (WS//2, HS//2), interpolation=cv2.INTER_AREA)
    return 2*np.median(DIS_U.calc(qa, qb, None).reshape(-1, 2), 0)
def flow(a, b, g):
    M = np.float32([[1, 0, g[0]], [0, 1, g[1]]]); bs = cv2.warpAffine(b, M, (WS, HS), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    return DIS_M.calc(a, bs, None) + g.astype(np.float32)
def at(F, p):   # bilinear sample of flow F at float positions p (n,2)
    m = cv2.remap(F, p[:, 0].reshape(-1, 1).astype(np.float32), p[:, 1].reshape(-1, 1).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return m.reshape(-1, 2)
def texture(a):
    g = np.hypot(cv2.Sobel(a, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(a, cv2.CV_32F, 0, 1, ksize=3)); g = cv2.dilate(g, np.ones((5, 5)))
    return g[GYc.ravel(), GXc.ravel()] > 25
def ecc_shift(a, b, g):
    qa = cv2.resize(a, (WS//2, HS//2), interpolation=cv2.INTER_AREA).astype(np.float32); qb = cv2.resize(b, (WS//2, HS//2), interpolation=cv2.INTER_AREA).astype(np.float32)
    qa = cv2.GaussianBlur(qa, (0, 0), 2); qb = cv2.GaussianBlur(qb, (0, 0), 2)
    M = np.float32([[1, 0, g[0]/2], [0, 1, g[1]/2]])
    try:
        cc, M = cv2.findTransformECC(qa, qb, M, cv2.MOTION_TRANSLATION, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 100, 1e-4), None, 5)
    except cv2.error: return None, 0.0
    return np.array([M[0, 2], M[1, 2]])*2*2, float(cc)   # px at 540 (x2 for 270, x2 for 540)

def seq_layers(src, dst, thr=1.5, minfrac=0.06, maxl=4):
    rem = np.arange(len(src)); models = []; n0 = len(src)
    while len(rem) >= max(30, minfrac*n0) and len(models) < maxl:
        M, inl = cv2.estimateAffinePartial2D(src[rem], dst[rem], method=cv2.RANSAC, ransacReprojThreshold=thr, maxIters=500, confidence=0.995)
        if M is None: break
        inl = inl.ravel().astype(bool)
        if inl.sum() < max(30, minfrac*n0): break
        models.append(np.vstack([M, [0, 0, 1]])); rem = rem[~inl]
    return models

def solve_move(frs):
    T = len(frs); sm = [small(x) for x in frs]
    F = [None]*T; OC = [None]*T; res = np.zeros(T); G = [None]*T
    mapx, mapy = np.meshgrid(np.arange(WS, dtype=np.float32), np.arange(HS, dtype=np.float32))
    for i in range(1, T):
        g = coarse(sm[i-1], sm[i]); G[i] = g; Fi = flow(sm[i-1], sm[i], g); Bi = flow(sm[i], sm[i-1], -g)
        wb = cv2.remap(sm[i], mapx + Fi[..., 0], mapy + Fi[..., 1], cv2.INTER_LINEAR)
        res[i] = float(np.mean(np.abs(sm[i-1].astype(np.float32) - wb.astype(np.float32))[int(HS*.05):int(HS*.95), int(WS*.05):int(WS*.95)]))
        # forward-backward inconsistency map (bool, 270x480)
        bb = cv2.remap(Bi, mapx + Fi[..., 0], mapy + Fi[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        OC[i] = np.linalg.norm(Fi + bb, axis=2) > 1.0; F[i] = Fi
    medr = float(np.median(res[1:])) if T > 1 else 0.0
    kind = [None] + ['pair']*(T-1); gl = [None]*T
    for i in range(1, T):
        fast = False
        if np.linalg.norm(G[i]) > 8:   # fast pair: ECC translation vs DIS median flow (amendment A3)
            sh, cc = ecc_shift(sm[i-1], sm[i], G[i]); md = 2*np.median(F[i].reshape(-1, 2), 0)
            if sh is not None and cc >= 0.6 and np.linalg.norm(md - sh) > max(3.0, 0.2*np.linalg.norm(sh)): kind[i] = 'whip'; gl[i] = sh; fast = True
        if not fast and res[i] > 3*medr and res[i] > 12:
            sh, cc = ecc_shift(sm[i-1], sm[i], G[i])
            if sh is not None and cc >= 0.6: kind[i] = 'whip'; gl[i] = sh
            else: kind[i] = 'cut'
    # segments
    segs = []; s = 0
    for i in range(1, T):
        if kind[i] != 'pair':
            if i-1 > s: segs.append((s, i-1))
            s = i
        elif i - s >= SEGMAX: segs.append((s, i)); s = i
    if T-1 > s: segs.append((s, T-1))
    SG = []; LINK = []; gid = 0; prev = None
    for s, e in segs:
        tex = texture(sm[s]); p = GP.copy(); ok = GOK & tex; ok0 = ok.copy(); traj = [p.copy()]; okL = None; jL = e - s
        i = s
        while i < T-1 and kind[i+1] == 'pair' and i - s < 90:   # long labelling window (<= 90 f, while >= 60 % survive)
            i += 1; q = p + at(F[i], p); oc = OC[i][np.clip(p[:, 1].round().astype(int), 0, HS-1), np.clip(p[:, 0].round().astype(int), 0, WS-1)]
            nok = ok & ~oc & (q[:, 0] >= 0) & (q[:, 0] < WS) & (q[:, 1] >= 0) & (q[:, 1] < HS)
            if i > e and nok.sum() < 0.6*ok0.sum(): break
            ok = nok; p = q; traj.append(p.copy())
            if i == e: okS = ok.copy()
        if e - s >= len(traj): okS = ok.copy()
        traj = np.stack(traj)*2.0; jL = len(traj) - 1; okL = ok   # 540 units
        trajS = traj[:e-s+1]
        P0 = np.c_[traj[0], np.ones(len(GP))]
        # initial labels: layer tracking from the previous segment (advected end positions; whips shifted), else none
        init = np.full(len(GP), -1, int)
        if prev is not None:
            br = [kind[i] for i in range(prev['e']+1, s+1)]
            if all(b in ('pair', 'whip') for b in br):
                pos = prev['end_pos'].copy()
                for i in range(prev['e']+1, s+1):
                    if kind[i] == 'whip': pos = pos + gl[i]/2.0
                grid = np.full((GH, GW), -1, int); sel = prev['glab'] >= 0
                gi = np.round((pos[sel, 1] - STEP//2)/STEP).astype(int); gj = np.round((pos[sel, 0] - STEP//2)/STEP).astype(int)
                inside = (gi >= 0) & (gi < GH) & (gj >= 0) & (gj < GW); grid[gi[inside], gj[inside]] = prev['glab'][sel][inside]
                init = grid.ravel()
        models = {}
        if okL.sum() >= 60:
            for g in np.unique(init[ok & (init >= 0)]):
                mk = okL & (init == g)
                if mk.sum() >= 15: models[int(g)] = sim_irls(traj[0][mk], traj[-1][mk])
            E = np.stack([np.linalg.norm((P0 @ M.T)[:, :2] - traj[-1], axis=1) for M in models.values()], 1) if models else np.full((len(GP), 0), 99.0)
            thrL = 1.5 + 0.05*jL
            outl = okL & ((E.min(1) if E.shape[1] else np.full(len(GP), 99.0)) > 2*thrL)
            cut_new = prev is None or init.max() < 0
            if outl.sum() >= max(30, 0.06*okL.sum()):
                for M in seq_layers(traj[0][outl], traj[-1][outl], thr=thrL, minfrac=0.06*okL.sum()/max(1, outl.sum())):
                    if cut_new and prev is not None and prev.get('rank_ids'):   # after a cut: reuse ids by support rank
                        g = prev['rank_ids'].pop(0) if prev['rank_ids'] else None
                        if g is None or g in models: g = gid; gid += 1
                    else: g = gid; gid += 1
                    models[int(g)] = M
            if models:
                ids = list(models)
                for rnd in range(2):
                    E = np.stack([np.linalg.norm((P0 @ models[g].T)[:, :2] - traj[-1], axis=1) for g in ids], 1)
                    l = np.argmin(E, 1); good = okL & (E.min(1) < 3*thrL); lab = np.full(len(GP), 255, np.uint8); lab[good] = l[good]
                    lg = cv2.medianBlur(lab.reshape(GH, GW), 5).ravel(); lab = np.where(good, lg, 255).astype(np.uint8)
                    for j, g in enumerate(ids):
                        mk = lab == j
                        if mk.sum() >= 15: models[g] = sim_irls(traj[0][mk], traj[-1][mk])
                glab = np.where(lab == 255, -1, np.array(ids + [-1]*(256-len(ids)))[np.minimum(lab, 255)]).astype(int)
                models = {g: M for g, M in models.items() if (glab == g).sum() >= 15}
            else: glab = np.full(len(GP), -1, int)
        else: glab = np.full(len(GP), -1, int)
        trajL = traj; traj = trajS
        models = {g: sim_irls(traj[0][(glab == g) & okS], traj[-1][(glab == g) & okS]) for g in models if ((glab == g) & okS).sum() >= 12}
        pairs = {g: [sim_irls(traj[j-1][(glab == g) & okS], traj[j][(glab == g) & okS]) for j in range(1, e-s+1)] for g in models}
        lg = np.where(glab >= 0, glab + 1, 0).reshape(GH, GW); edge = np.zeros_like(lg, bool)
        for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            sh = np.roll(lg, (dy, dx), (0, 1)); edge |= (sh != lg) & (sh != 0) & (lg != 0)
        edge = edge.ravel(); occ = {}
        for g in models:
            m = edge & (glab == g); n_oc = 0
            for i in range(s+1, e+1):
                pp = traj[i-s-1][m]/2.0; n_oc += int(OC[i][np.clip(pp[:, 1].round().astype(int), 0, HS-1), np.clip(pp[:, 0].round().astype(int), 0, WS-1)].sum())
            occ[g] = (n_oc, int(m.sum())*(e-s))
        sup = {g: int((glab == g).sum()) for g in models}
        cur = dict(s=s, e=e, glab=glab, models=models, pairs=pairs, occ=occ, sup=sup, end_pos=trajS[-1]/2.0, rank_ids=sorted(sup, key=lambda g: -sup[g]))
        SG.append(cur); LINK.append({g: g for g in models}); prev = cur
    if gid == 0: return dict(status='cannot', error='no layer')
    NS = len(SG); sup = np.zeros(gid); cov = np.zeros(gid)
    for sg, mp in zip(SG, LINK):
        for kn, g in mp.items(): sup[g] += sg['sup'][kn]; cov[g] += sg['e'] - sg['s']
    keep = [g for g in np.argsort(-sup*cov) if cov[g] >= 0.3*(T-1)][:3]
    if not keep: keep = [int(np.argmax(sup*cov))]
    KL = len(keep)
    # segment-level parallax line fit
    Pm = np.full((KL, NS, 3), np.nan)
    for si, (sg, mp) in enumerate(zip(SG, LINK)):
        inv = {g: kn for kn, g in mp.items()}
        for k, g in enumerate(keep):
            if g in inv: v = params(sg['models'][inv[g]]); Pm[k, si] = [v[0]/W5, v[1]/W5, v[2]]
    path = np.array([np.nansum(np.linalg.norm(Pm[k], axis=1)) for k in range(KL)]); w = path/max(path.max(), 1e-12)
    r = np.zeros((NS, 2)); Tn = np.zeros((NS, 3))
    for it in range(30):
        for si in range(NS):
            ks = [k for k in range(KL) if not np.isnan(Pm[k, si, 0])]
            if not ks: continue
            A_ = []; y = []
            for k in ks:
                A_.append([1, 0, w[k], 0, 0]); y.append(Pm[k, si, 0]); A_.append([0, 1, 0, w[k], 0]); y.append(Pm[k, si, 1]); A_.append([0, 0, 0, 0, w[k]]); y.append(Pm[k, si, 2])
            sol = np.linalg.lstsq(np.array(A_), np.array(y), rcond=None)[0]; r[si] = sol[:2]; Tn[si] = sol[2:]
        for k in range(KL):
            ok = ~np.isnan(Pm[k, :, 0]); num = np.sum(Tn[ok]*(Pm[k, ok] - np.column_stack([r[ok], np.zeros(ok.sum())]))); den = np.sum(Tn[ok]**2)
            w[k] = num/den if den > 1e-15 else w[k]
        if np.abs(w).max() > 1e-12: sc = np.abs(w).max(); w = w/sc; Tn = Tn*sc
    order = list(np.argsort(w))
    occn = np.zeros(KL); occd = np.zeros(KL)
    for sg, mp in zip(SG, LINK):
        for kn, g in mp.items():
            if g in keep: k = keep.index(g); occn[k] += sg['occ'][kn][0]; occd[k] += sg['occ'][kn][1]
    occ_rate = occn/np.maximum(occd, 1)
    how = 'one layer'
    if KL >= 2:
        f_end, n_end = order[0], order[-1]
        if occd[f_end] >= 200 and occd[n_end] >= 200 and abs(occ_rate[f_end] - occ_rate[n_end]) > 0.01:
            how = 'occlusion'
            if occ_rate[n_end] > occ_rate[f_end]: order = order[::-1]
        else:
            how = 'support'
            if sup[keep[n_end]] > sup[keep[f_end]]: order = order[::-1]
    # per-layer segment transforms (missing -> parallax prediction), pair similarities, bridge pairs
    total = []; pairM = []
    for k, g in enumerate(keep):
        Mt = np.eye(3); Ms = [None]*T; si = 0
        for si, (sg, mp) in enumerate(zip(SG, LINK)):
            inv = {gg: kn for kn, gg in mp.items()}; n = sg['e'] - sg['s']
            if g in inv:
                C = sg['models'][inv[g]]
                for j, M in enumerate(sg['pairs'][inv[g]]): Ms[sg['s']+1+j] = M
            else:
                v = np.r_[r[si] + w[k]*Tn[si, :2], w[k]*Tn[si, 2]]; C = from_params([v[0]*W5, v[1]*W5, v[2], 0.0])
                for j in range(n): Ms[sg['s']+1+j] = from_params([v[0]*W5/n, v[1]*W5/n, v[2]/n, 0.0])
            sg.setdefault('C', {})[k] = C
        for i in range(1, T):
            if kind[i] == 'whip': Ms[i] = from_params([gl[i][0], gl[i][1], 0.0, 0.0])
            elif kind[i] == 'cut':
                nb = [Ms[j] for j in (i-1, i+1) if 1 <= j < T and Ms[j] is not None and kind[j] == 'pair']
                Ms[i] = from_params(np.mean([params(M) for M in nb], 0)) if nb else np.eye(3)
        ev = sorted([(sg['s'], 'seg', si) for si, sg in enumerate(SG)] + [(i-1, 'br', i) for i in range(1, T) if kind[i] != 'pair'])
        for _, kd, x in ev: Mt = (SG[x]['C'][k] if kd == 'seg' else Ms[x]) @ Mt
        total.append(Mt); pairM.append(Ms)
    midc = {}
    sg0, mp0 = SG[0], LINK[0]; inv0 = {g: kn for kn, g in mp0.items()}
    for k, g in enumerate(keep):
        midc[k] = int(np.sum((sg0['glab'] == inv0[g]) & (GP[:, 1]*2 >= 0.30*H5) & (GP[:, 1]*2 < 0.655*H5))) if g in inv0 else 0
    names = assign_names([int(o) for o in order], midc)
    lay = {}
    for nm, k in names.items():
        gg = summ(total[k]); gg['path'] = float(sum(speed(summ(M)) for M in pairM[k][1:] if M is not None)); lay[nm] = gg
    prof = [speed(summ(M)) if M is not None else 0.0 for M in pairM[names['far']][1:]]
    blab = {kk: 'far' for kk in BANDS}; members = {nm: dict(frame_offset=0, pts=[]) for nm in names}
    if sg0['s'] == 0 and KL > 1:
        kname = {}
        for nm in ('near', 'far', 'char'): kname[names[nm]] = nm
        pts, labs = [], []
        for k, g in enumerate(keep):
            if g not in inv0: continue
            sel = GP[sg0['glab'] == inv0[g]]*2.0; pts += [tuple(p) for p in sel]; labs += [kname.get(k, 'far')]*len(sel)
            for nm, kk in names.items():
                if kk == k: members[nm] = dict(frame_offset=0, pts=[[float(x), float(y)] for x, y in sel[:400]])
        if pts: blab = band_labels(pts, labs)
    return dict(status='ok', nlayers=KL, layers=lay, scale_ratio=lay['char']['scale'], pan=lay['far']['dx'], tilt=lay['far']['dy'], roll=lay['far']['rot'],
                parallax_screen=lay['near']['path']/lay['far']['path'] if lay['far']['path'] > 1e-9 else None, w=[float(x) for x in w], order_by=how,
                occ_rate=[round(float(x), 4) for x in occ_rate], band_labels=blab, members=members, far_profile=[round(x, 4) for x in prof], ease=ease_class(prof),
                n_cut=int(sum(1 for k in kind if k == 'cut')), n_whip=int(sum(1 for k in kind if k == 'whip')), n_segments=NS)

if __name__ == '__main__':
    video, mv, outp = sys.argv[1:4]; moves = json.load(open(mv))
    need = set()
    for a, b in moves: need |= set(range(max(1, a-1), b+1))
    frames = load_frames(video, need); res = []
    for a, b in moves:
        t0 = time.time()
        try: r = solve_move([frames[n] for n in range(max(1, a-1), b+1) if n in frames])
        except Exception as e:
            import traceback; traceback.print_exc(); r = dict(status='cannot', error=repr(e)[:200])
        r.update(a=a, b=b, sec=round(time.time()-t0, 1)); res.append(r)
        print(a, b, r['status'], {k: (round(r[k], 3) if isinstance(r.get(k), float) else r.get(k)) for k in ('scale_ratio', 'pan', 'tilt', 'roll', 'parallax_screen', 'nlayers', 'order_by', 'ease', 'n_cut', 'n_whip', 'n_segments')}, r['sec'], flush=True)
        json.dump(res, open(outp, 'w'))
