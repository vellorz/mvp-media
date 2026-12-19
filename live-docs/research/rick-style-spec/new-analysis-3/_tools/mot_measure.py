#!/usr/bin/env python3
"""mot_measure.py JOBS.json OUT.json [A|B|AB] - motion track (definitions v4 s1), two methods with different detection principles.
JOBS: list of {key, frames (raw grey 540x960 file), nfr, box [x0,y0,x1,y1] px at 1080 W on frame box_f, box_f, shot [s,e],
               logged [start_f,end_f]}  (frames 1-based).  Window = logged +-12 f clipped to the shot.  The box follows the camera
               (chain of ring-camera transforms).
Camera/torso compensation (both methods): ring camera = transform of the background ring around the box (A: LK + RANSAC
  similarity; B: ECC affine at 135x240); box alignment = the box's own dominant motion (A: ECC affine + affine RANSAC on the tracked
  points, two layers; B: ECC affine).  Whole-body motion: box-vs-camera displacement regressed on camera motion (parallax), residual
  > 3 px@1080 marks a moving frame.
Method A (sparse point tracking): persistent LK corner tracks in the box (forward-backward checked); a track is anomalous in a frame
  when its displacement fits none of the alignments within 1.5 px@1080 (or it is lost); tracks anomalous in more than half of their
  frames are discounted (layer boundaries); moving frame = >= 6 anomalous tracks within 25 px (540 W) of each other.
Method B (dense difference): per pixel, |aligned previous - current| > 30 grey under BOTH alignments; mapped to box reference
  coordinates, pixels changing in > 60 % of frames discounted; 3x3 opening; moving frame = largest connected blob share of the box
  > max(0.001, 3 x 20th percentile over the window).
Both: moving runs bridged over gaps <= 2 still frames; runs overlapping the logged window +-3 f merged; start_f = first moving frame,
  end_f = last moving frame (= first frame showing the final pose), travel_f = end - start; class v4 from travel (0..4 snap, 5..21
  tween, 22+ slow), cycle from periodicity (A: track trajectory / evidence count over >= 3 periods; B: image self-similarity over
  lags).  A also gives overshoot/settle/anticipation from the chained tracks (projection on the rest->final vector) and a v3 motion
  type (snap/tween/redraw/cycle).  Hold share = moving frames / logged frames (hold confirmed if < 0.2).
Settings (VA, cluster size, thresholds, gap) were fixed on the synthetic known-answer clips (known/s11..s14) BEFORE any real video
  was measured."""
import sys, json, numpy as np, cv2
W, H = 540, 960; S = 2.0                   # analysis px -> px at 1080 W
VAF = 3.0; VA = 1.5; GAP = 2; DT = 30; EB = 0.001; ONEPX = 1.0
CAP = (int(.655 * H), int(.745 * H))
_mm = {}
def frames(path, nfr):
    if path not in _mm: _mm[path] = np.memmap(path, np.uint8, 'r', shape=(nfr, H, W))
    return _mm[path]
def F(job, t): return np.asarray(frames(job['frames'], job['nfr'])[t - 1])
def clipbox(b):
    x0, y0, x1, y1 = b; return [max(0, x0), max(0, y0), min(W - 1, x1), min(H - 1, y1)]
def ringmask(b, grow=0.6):
    x0, y0, x1, y1 = b; w, h = x1 - x0, y1 - y0
    m = np.zeros((H, W), np.uint8)
    X0, Y0, X1, Y1 = clipbox([int(x0 - grow * w), int(y0 - grow * h), int(x1 + grow * w), int(y1 + grow * h)])
    m[Y0:Y1, X0:X1] = 255
    a = clipbox([int(x0 - .05 * w), int(y0 - .05 * h), int(x1 + .05 * w), int(y1 + .05 * h)]); m[a[1]:a[3], a[0]:a[2]] = 0
    m[CAP[0]:CAP[1]] = 0; return m
def fullmask(b):
    m = np.full((H, W), 255, np.uint8); x0, y0, x1, y1 = clipbox([int(v) for v in b])
    w, h = x1 - x0, y1 - y0; a = clipbox([int(x0 - .05 * w), int(y0 - .05 * h), int(x1 + .05 * w), int(y1 + .05 * h)])
    m[a[1]:a[3], a[0]:a[2]] = 0; m[CAP[0]:CAP[1]] = 0; return m
def boxmask(b):
    m = np.zeros((H, W), np.uint8); x0, y0, x1, y1 = clipbox([int(v) for v in b]); m[y0:y1, x0:x1] = 255; return m
def apply(M, b):
    p = np.array([[b[0], b[1]], [b[2], b[1]], [b[0], b[3]], [b[2], b[3]]], np.float32); q = p @ M[:, :2].T + M[:, 2]
    return [float(q[:, 0].min()), float(q[:, 1].min()), float(q[:, 0].max()), float(q[:, 1].max())]
def inv(M): return cv2.invertAffineTransform(M)
I2 = np.array([[1, 0, 0], [0, 1, 0]], np.float64)
# ---------------- cameras ----------------
def camLK(a, b, box):
    for mk in (ringmask(box), fullmask(box)):
        p = cv2.goodFeaturesToTrack(a, 400, 0.01, 6, mask=mk)
        if p is None or len(p) < 15: continue
        q, st, _ = cv2.calcOpticalFlowPyrLK(a, b, p, None, winSize=(21, 21), maxLevel=3)
        ok = st.ravel() == 1
        if ok.sum() < 15: continue
        M, inl = cv2.estimateAffinePartial2D(p[ok], q[ok], method=cv2.RANSAC, ransacReprojThreshold=1.0, maxIters=2000, confidence=0.995)
        if M is not None and inl.sum() >= 12: return M
    return I2.copy()
def camECC(a, b, box, inside=False):
    q = 4                                            # ECC at quarter analysis resolution (135x240) for speed
    a2 = cv2.resize(a, (W // q, H // q), interpolation=cv2.INTER_AREA).astype(np.float32); b2 = cv2.resize(b, (W // q, H // q), interpolation=cv2.INTER_AREA).astype(np.float32)
    mk = cv2.resize(boxmask(box) if inside else ringmask(box, 0.8), (W // q, H // q), interpolation=cv2.INTER_NEAREST)
    if (mk > 0).sum() < 500 and not inside: mk = cv2.resize(fullmask(box), (W // q, H // q), interpolation=cv2.INTER_NEAREST)
    M = np.eye(2, 3, dtype=np.float32)
    try:
        # ECC estimates warp mapping template (b) coords -> input (a) coords
        _, M = cv2.findTransformECC(b2, a2, M, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 50, 1e-5), mk, 3)
    except cv2.error:
        return I2.copy()
    M = M.astype(np.float64); M[:, 2] *= q          # b->a at full analysis res
    return inv(M)                                    # a->b
def cams(job, w0, w1, fn):
    """per-frame M[t] mapping frame t-1 -> t, and box[t]"""
    bf = min(max(job['box_f'], w0), w1); b0 = [v / S for v in job['box']]
    Ms = {}; boxes = {bf: b0}
    for t in range(bf + 1, w1 + 1):
        Ms[t] = fn(F(job, t - 1), F(job, t), boxes[t - 1]); boxes[t] = apply(Ms[t], boxes[t - 1])
    for t in range(bf, w0, -1):
        Ms[t] = fn(F(job, t - 1), F(job, t), boxes[t]); boxes[t - 1] = apply(inv(Ms[t]), boxes[t])
    return Ms, boxes
# ---------------- segmentation ----------------
def segments(mov, w0):
    idx = [w0 + i for i, m in enumerate(mov) if m]
    if not idx: return []
    segs = [[idx[0], idx[0]]]
    for t in idx[1:]:
        if t - segs[-1][1] <= GAP + 1: segs[-1][1] = t
        else: segs.append([t, t])
    return segs
def pick(segs, ls, le):
    hit = [s for s in segs if s[1] >= ls - 3 and s[0] <= le + 3]
    if not hit: return None
    return [min(s[0] for s in hit), max(s[1] for s in hit)]
def cls4(tr, cyc):
    if cyc: return 'cycle'
    return 'snap' if tr <= 4 else ('tween' if tr <= 21 else 'slow')   # travel 0 (1-frame swap) = snap, decided before real data
def period_of(x, minp=3):
    x = np.asarray(x, float); n = len(x)
    if n < 2 * minp + 2: return None
    x = x - x.mean()
    if x.std() < 1e-6: return None
    ac = np.correlate(x, x, 'full')[n - 1:] / (x.var() * np.arange(n, 0, -1))
    for p in range(minp, n // 2 + 1):
        if p + 1 < len(ac) and ac[p] > 0.5 and ac[p] >= ac[p - 1] and ac[p] >= ac[p + 1]:
            # need >= 2 repeats: the segment holds at least 2 full periods
            return p if n >= 2 * p else None
    return None
# ---------------- method A ----------------
def methodA(job):
    s0, e0 = job['shot']; ls, le = job['logged']
    w0, w1 = max(s0, ls - 12), min(e0, le + 12)
    if w1 - w0 < 3: return dict(found=False, why='window<3')
    Ms, boxes = cams(job, w0, w1, camLK)
    v = [0.0]; fail = [0.0]; Mcs = {}; body = []; events = {}
    # persistent point tracks (identity kept frame to frame, re-seeded each frame up to 300 in the box)
    pts = np.zeros((0, 2), np.float32); ids = np.zeros(0, int); nid = 0
    def seed(img, box, pts, ids, nid):
        mk = boxmask(box)
        for x_, y_ in pts: cv2.circle(mk, (int(x_), int(y_)), 4, 0, -1)
        need = 300 - len(pts)
        if need > 0:
            p_ = cv2.goodFeaturesToTrack(img, need, 0.01, 3, mask=mk)
            if p_ is not None:
                p_ = p_.reshape(-1, 2); pts = np.vstack([pts, p_]).astype(np.float32); ids = np.concatenate([ids, np.arange(nid, nid + len(p_))]); nid += len(p_)
        return pts, ids, nid
    pts, ids, nid = seed(F(job, w0), boxes[w0], pts, ids, nid)
    for t in range(w0 + 1, w1 + 1):
        a, b = F(job, t - 1), F(job, t)
        if len(pts) < 5:
            v.append(0.0); fail.append(0.0); events[t] = []; pts, ids, nid = seed(b, boxes[t], np.zeros((0, 2), np.float32), np.zeros(0, int), nid); continue
        p = pts.reshape(-1, 1, 2)
        q, st, _ = cv2.calcOpticalFlowPyrLK(a, b, p, None, winSize=(15, 15), maxLevel=3)
        r, st2, _ = cv2.calcOpticalFlowPyrLK(b, a, q, None, winSize=(15, 15), maxLevel=3)
        fb = np.linalg.norm((r - p).reshape(-1, 2), axis=1); ok = (st.ravel() == 1) & (st2.ravel() == 1) & (fb < 0.5)
        fail.append(1 - ok.mean())
        P = p[ok].reshape(-1, 2); Q = q[ok].reshape(-1, 2)
        models = []; inl = np.zeros((len(P), 1))
        if len(P) >= 6:
            Pc = P @ Ms[t][:, :2].T + Ms[t][:, 2]; u = np.linalg.norm(Q - Pc, axis=1) * S
            # two rigid layers inside the box (e.g. character card and background at another depth), affine RANSAC 0.5 px@540
            rem = np.ones(len(P), bool)
            for k in range(2):
                if rem.sum() < 6 or (k == 1 and rem.sum() < max(8, 0.25 * len(P))): break
                M_, in_ = cv2.estimateAffine2D(P[rem], Q[rem], method=cv2.RANSAC, ransacReprojThreshold=0.5, maxIters=2000, confidence=0.995)
                if M_ is None: break
                if k == 1 and in_.sum() < 0.25 * len(P): break
                idx = np.where(rem)[0]
                if k == 0: inl[idx[in_.ravel() == 1]] = 1
                models.append(M_); rem[idx[in_.ravel() == 1]] = False
            umin = u.copy()
            for M_ in models: umin = np.minimum(umin, np.linalg.norm(Q - (P @ M_[:, :2].T + M_[:, 2]), axis=1) * S)
        else:
            umin = np.full(len(P), 99.0)
        Mc = models[0] if models else Ms[t]; Mcs[t] = Mc
        Mbe = camECC(a, b, boxes[t - 1], inside=True)            # box alignment by intensity (ECC), extra model
        if len(P): umin = np.minimum(umin, np.linalg.norm(Q - (P @ Mbe[:, :2].T + Mbe[:, 2]), axis=1) * S)
        # per-track status this frame: lost (FB) or non-static (fits none of ring / layer 1 / layer 2) or static
        ns = ~ok.copy(); ns[np.where(ok)[0]] = umin > VA
        events[t] = list(zip(ids.tolist(), ns.tolist(), p.reshape(-1, 2)[:, 0].tolist(), p.reshape(-1, 2)[:, 1].tolist()))
        pts = Q.astype(np.float32); ids = ids[ok]
        pts, ids, nid = seed(b, boxes[t], pts, ids, nid)
        v.append(0.0)
        # whole-body signal: displacement of the box centre under Mc relative to the camera, later regressed on camera motion
        c = np.array([(boxes[t - 1][0] + boxes[t - 1][2]) / 2, (boxes[t - 1][1] + boxes[t - 1][3]) / 2])
        cr = Ms[t][:, :2] @ c + Ms[t][:, 2]; cc = Mc[:, :2] @ c + Mc[:, 2]
        body.append((t, *(cc - cr), *(cr - c), float(np.hypot(Ms[t][0, 0], Ms[t][1, 0]) - 1) * 100, float(inl.mean()) if len(inl) else 0.0))
    # track-wise temporal normalisation: a track that is non-static in more than half of its frames (layer boundary,
    # occlusion edge, born-and-lost at once) is discounted; part motion shows as tracks that were static before
    nsc, obs = {}, {}
    for t, evs in events.items():
        for i_, n_, _, _ in evs:
            obs[i_] = obs.get(i_, 0) + 1; nsc[i_] = nsc.get(i_, 0) + int(n_)
    for t, evs in events.items():
        an = np.array([(x_, y_) for i_, n_, x_, y_ in evs if n_ and nsc[i_] / obs[i_] <= 0.5])
        # spatial coherence: a moving part gives a cluster of anomalous tracks; evidence = largest number of anomalous
        # tracks within 25 px (at 540 W) of one of them
        ev = int(max((np.linalg.norm(an - z, axis=1) <= 25).sum() for z in an)) if len(an) else 0
        v[t - w0] = ev / 6.0                                     # moving when >= 6 clustered anomalous tracks (set on known answers)
    # body residual: relative motion minus its linear dependence on camera motion (parallax), robust (IRLS Huber)
    bres = {}
    if len(body) >= 8:
        Bm = np.array(body); X = np.column_stack([Bm[:, 3], Bm[:, 4], Bm[:, 5], np.ones(len(Bm))])
        for ax in (1, 2):
            y = Bm[:, ax]; w_ = np.ones(len(y))
            for _ in range(10):
                coef = np.linalg.lstsq(X * w_[:, None], y * w_, rcond=None)[0]; r = y - X @ coef
                sc = max(1.4826 * np.median(np.abs(r)), 0.05); w_ = np.clip(1.345 * sc / np.maximum(np.abs(r), 1e-9), 0, 1)
            for tt, rr_ in zip(Bm[:, 0].astype(int), r): bres[tt] = bres.get(tt, 0) + rr_ ** 2
        for k in range(len(Bm)):
            tt = int(Bm[k, 0]); bres[tt] = np.sqrt(bres[tt]) * S if Bm[k, 6] >= 0.3 else 0.0
    vb = [0.0] + [bres.get(t, 0.0) for t in range(w0 + 1, w1 + 1)]
    mov = [(x >= 1) or (y_ > 2 * VA) for x, y_ in zip(v, vb)]; mov[0] = False
    seg = pick(segments(mov, w0), ls, le)
    res = dict(window=[w0, w1], speed=[round(x, 2) for x in v], body=[round(x, 2) for x in vb])
    lw = [mov[t - w0] for t in range(max(ls, w0 + 1), min(le, w1) + 1)]
    res['mov_share_logged'] = round(float(np.mean(lw)), 3) if lw else None   # hold test: < 0.2 = hold confirmed (fixed before real data)
    if seg is None: res.update(found=False); return res
    s, e = seg; e = e                                       # e = last moving frame = first frame at the new pose (v4 end)
    # refine with chained tracks: rest = frame r0 = max(w0, s-4); final = frame r1 = min(w1, e+4)
    r0, r1 = max(w0, s - 4), min(w1, e + 4)
    bm = boxmask(boxes[r0]); p0 = cv2.goodFeaturesToTrack(F(job, r0), 300, 0.01, 3, mask=bm)
    traj = None
    if p0 is not None and len(p0) >= 5:
        pts = p0.reshape(-1, 2).astype(np.float32); alive = np.ones(len(pts), bool); camacc = I2.copy()
        rel = [np.zeros((len(pts), 2))]; base = pts.copy()
        cur = pts.copy()
        for t in range(r0 + 1, r1 + 1):
            q, st, _ = cv2.calcOpticalFlowPyrLK(F(job, t - 1), F(job, t), cur.reshape(-1, 1, 2), None, winSize=(15, 15), maxLevel=3)
            rr, st2, _ = cv2.calcOpticalFlowPyrLK(F(job, t), F(job, t - 1), q, None, winSize=(15, 15), maxLevel=3)
            fb = np.linalg.norm((rr.reshape(-1, 2) - cur), axis=1)
            alive &= (st.ravel() == 1) & (st2.ravel() == 1) & (fb < 0.7)
            M = Mcs.get(t, Ms[t]); camacc = np.vstack([M, [0, 0, 1]]) @ np.vstack([camacc, [0, 0, 1]]); camacc = camacc[:2]
            cur = q.reshape(-1, 2)
            exp = base @ camacc[:, :2].T + camacc[:, 2]
            rel.append((cur - exp) * S)
        rel = np.array(rel)                                   # (frames, pts, 2) residual displacement from rest, px@1080
        if alive.sum() >= 3:
            R = rel[:, alive]; fin = R[-1]
            tot = np.linalg.norm(fin, axis=1) + np.max(np.linalg.norm(R, axis=2), axis=0)
            top = tot >= max(np.percentile(tot, 80), 3.0)
        if alive.sum() >= 3 and top.sum() >= 3:
            Rt = R[:, top]
            d_rest = np.percentile(np.linalg.norm(Rt, axis=2), 75, axis=1)
            d_fin = np.percentile(np.linalg.norm(Rt - Rt[-1], axis=2), 75, axis=1)
            ts = list(range(r0, r1 + 1))
            st_ = next((ts[i] for i in range(len(ts)) if d_rest[i] > ONEPX and (i + 1 >= len(ts) or d_rest[i + 1] > ONEPX)), None)
            en_ = None
            for i in range(len(ts) - 1, -1, -1):
                if d_fin[i] > ONEPX: en_ = ts[i] + 1; break
            # the 1-px refinement may only extend the segment outward (slow ease tails), and only for segments of >= 4 f
            # (an outward 1-px refinement was tested on the known answers and made start/end worse: not applied)
            res['refine_candidate'] = [st_, en_]
            med = np.median(Rt, axis=1); Df = med[-1]; L = np.linalg.norm(Df); Lmax = float(np.max(np.linalg.norm(med, axis=1)))
            traj = dict(ts=ts, med=med, L=L, Lmax=Lmax)
            res['d_rest'] = [round(float(x), 2) for x in d_rest]
    tr = e - s
    # overshoot / settle / anticipation
    ov = None; sett = None; anti = None
    if traj is not None and traj['L'] <= max(3, 0.3 * traj['Lmax']):
        ov, sett, anti = False, 0, 0                                     # there-and-back (final ~ rest): no overshoot by definition
    if traj is not None and traj['L'] > max(3, 0.3 * traj['Lmax']):
        u = traj['med'] @ traj['med'][-1] / traj['L'] ** 2; ts = traj['ts']
        ii = [i for i, t in enumerate(ts) if s <= t <= e]
        if ii:
            pk = max(ii, key=lambda i: u[i])
            ov = bool(u[pk] > 1.02 and (u[pk] - 1) * traj['L'] > ONEPX)
            sett = (e - ts[pk]) if ov else 0
            mn = min(ii, key=lambda i: u[i])
            anti = 0
            if u[mn] < -0.02 and -u[mn] * traj['L'] > ONEPX and mn < pk:
                cross = next((ts[i] for i in ii if i > mn and u[i] >= 0), ts[mn]); anti = cross - s
    # cycle: autocorrelation of movers' trajectory components within the segment
    per = None
    if traj is not None:
        ts = traj['ts']; ii = [i for i, t in enumerate(ts) if s <= t <= e]
        if len(ii) >= 8:
            m = traj['med'][ii]
            for c in range(2):
                p_ = period_of(m[:, c])
                if p_: per = p_; break
    if per is None and e - s >= 8:
        p_ = period_of(v[s - w0:e - w0 + 1])          # periodic moving-evidence count (drawn cycles lose their points)
        if p_ and (e - s + 1) >= 3 * p_: per = p_     # speed doubles the frequency of back-and-forth moves: need 3 periods
    fseg = np.mean(fail[s - w0:e - w0 + 1]) if e >= s else 0
    mt3 = 'cycle' if per else ('snap' if tr <= 3 else ('redraw' if fseg > 0.35 else 'tween'))
    res.update(found=True, start_f=s, end_f=e, travel_f=tr, cls_v4=cls4(tr, per), period=per, overshoot=ov, settle_f=sett,
               anticipation_f=anti, motion_type_v3=mt3, lk_fail=round(float(fseg), 3))
    return res
# ---------------- method B ----------------
def methodB(job):
    s0, e0 = job['shot']; ls, le = job['logged']
    w0, w1 = max(s0, ls - 12), min(e0, le + 12)
    if w1 - w0 < 3: return dict(found=False, why='window<3')
    Ms, boxes = cams(job, w0, w1, camECC)
    e_ = [0.0]; body = []
    # per-pixel temporal normalisation in the box's reference coordinates (frame w0): frames are warped by the chain of the
    # box's own ECC motion (layer 1) and by the chain of the ring ECC motion (layer 2); a pixel 'changes' at t when both
    # aligned differences exceed DT; pixels that change in most frames (layer boundaries) are discounted
    x0, y0, x1, y1 = clipbox([int(round(v)) for v in boxes[w0]]); bw, bh = max(1, x1 - x0), max(1, y1 - y0)
    T0 = np.array([[1, 0, -x0], [0, 1, -y0], [0, 0, 1]], float)
    Cb = np.eye(3); bins = []; Mbs = {}
    for t in range(w0 + 1, w1 + 1):
        a, b = F(job, t - 1), F(job, t)
        Mb = camECC(a, b, boxes[t - 1], inside=True)          # the box's own dominant motion (character plane / torso), affine
        Mbs[t] = Mb; d = None
        for M in (Ms[t], Mb):                                  # change at t = differs under BOTH alignments (frame-t coords)
            aw = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            dd = cv2.absdiff(aw, b); d = dd if d is None else np.minimum(d, dd)
        bm_ = ((d > DT) & (boxmask(boxes[t]) > 0)).astype(np.uint8)
        Cb = np.vstack([Mb, [0, 0, 1]]) @ Cb
        bins.append(cv2.warpAffine(bm_, (T0 @ np.linalg.inv(Cb))[:2], (bw, bh), flags=cv2.INTER_NEAREST) > 0)   # to reference coords
        c = np.array([(boxes[t - 1][0] + boxes[t - 1][2]) / 2, (boxes[t - 1][1] + boxes[t - 1][3]) / 2])
        cr = Ms[t][:, :2] @ c + Ms[t][:, 2]; cb = Mb[:, :2] @ c + Mb[:, 2]
        body.append((t, *(cb - cr), *(cr - c), float(np.sqrt(abs(np.linalg.det(Ms[t][:, :2]))) - 1) * 100))
    if bins:
        rate = np.mean(bins, axis=0); keep = rate <= 0.6; k3 = np.ones((3, 3), np.uint8)
        for bb in bins:
            # spatial coherence: largest connected blob of anomalous changed pixels after a 3x3 opening, as share of the box
            m_ = cv2.morphologyEx((bb & keep).astype(np.uint8), cv2.MORPH_OPEN, k3)
            n_, lab_, st_, _ = cv2.connectedComponentsWithStats(m_)
            e_.append(float(st_[1:, cv2.CC_STAT_AREA].max()) / m_.size if n_ > 1 else 0.0)
    # whole-body residual: box motion relative to camera minus its linear dependence on camera motion (least absolute deviations)
    vb = {}
    if len(body) >= 8:
        Bm = np.array(body); X = np.column_stack([Bm[:, 3], Bm[:, 4], Bm[:, 5], np.ones(len(Bm))]); r2 = np.zeros(len(Bm))
        for ax in (1, 2):
            y = Bm[:, ax]; coef = np.linalg.lstsq(X, y, rcond=None)[0]
            for _ in range(20):                                   # IRLS for L1
                w_ = 1 / np.maximum(np.abs(y - X @ coef), 0.02); coef = np.linalg.lstsq(X * w_[:, None] ** .5, y * w_ ** .5, rcond=None)[0]
            r2 += (y - X @ coef) ** 2
        vb = {int(t): float(np.sqrt(x)) * S for t, x in zip(Bm[:, 0], r2)}
    ee = np.array(e_[1:]); thr = max(EB, 3 * np.percentile(ee, 20)) if len(ee) else EB
    mov = [x > thr for x in e_]; mov[0] = False
    for t in range(w0 + 1, w1 + 1):
        if vb.get(t, 0) > 2 * VA: mov[t - w0] = True
    seg = pick(segments(mov, w0), ls, le)
    res = dict(window=[w0, w1], energy=[round(x, 4) for x in e_], thr=round(float(thr), 4))
    lw = [mov[t - w0] for t in range(max(ls, w0 + 1), min(le, w1) + 1)]
    res['mov_share_logged'] = round(float(np.mean(lw)), 3) if lw else None
    if seg is None: res.update(found=False); return res
    s, e = seg
    # (a cumulative-difference refinement of start/end was tested on the known answers and made them worse: removed)
    tr = e - s
    # cycle by image self-similarity: d(p) = mean share of changed pixels between frame t and frame t-p (compensated)
    per = None
    if tr >= 8:
        x0, y0, x1, y1 = clipbox([int(round(v)) for v in boxes[s]])
        cum = {s: I2.copy()}
        for t in range(s + 1, e + 1):
            cum[t] = (np.vstack([Ms[t], [0, 0, 1]]) @ np.vstack([cum[t - 1], [0, 0, 1]]))[:2]
        D = {}
        for p in range(2, tr // 2 + 1):
            vals = []
            for t in range(s + p, e + 1):
                M = (np.vstack([cum[t], [0, 0, 1]]) @ np.linalg.inv(np.vstack([cum[t - p], [0, 0, 1]])))[:2]
                aw = cv2.warpAffine(F(job, t - p), M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
                bx = clipbox([int(round(v)) for v in boxes[t]])
                vals.append(float((cv2.absdiff(aw[bx[1]:bx[3], bx[0]:bx[2]], F(job, t)[bx[1]:bx[3], bx[0]:bx[2]]) > DT).mean()))
            D[p] = np.mean(vals)
        if len(D) >= 3:
            ps = sorted(D); arr = np.array([D[p] for p in ps]); med = np.median(arr)
            for i, p in enumerate(ps):
                if 3 <= p and 0 < i < len(ps) - 1 and arr[i] <= arr[i - 1] and arr[i] <= arr[i + 1] and arr[i] < 0.5 * med and tr >= 2 * p:
                    per = p; break
        res['selfsim'] = {int(k): round(float(v), 4) for k, v in D.items()}
    res.update(found=True, start_f=s, end_f=e, travel_f=tr, cls_v4=cls4(tr, per), period=per)
    return res
if __name__ == '__main__':
    jobs = json.load(open(sys.argv[1])); out = {}
    only = sys.argv[3] if len(sys.argv) > 3 else 'AB'
    for j in jobs:
        r = dict(key=j['key'])
        try:
            if 'A' in only: r['A'] = methodA(j)
        except Exception as ex: r['A'] = dict(found=False, why='error ' + repr(ex)[:200])
        try:
            if 'B' in only: r['B'] = methodB(j)
        except Exception as ex: r['B'] = dict(found=False, why='error ' + repr(ex)[:200])
        out[j['key']] = r
        print(j['key'], {m: (r[m].get('start_f'), r[m].get('end_f'), r[m].get('cls_v4')) for m in ('A', 'B') if m in r}, flush=True)
    json.dump(out, open(sys.argv[2], 'w'))
