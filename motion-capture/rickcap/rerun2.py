"""rickcap.rerun2 - re-analyse a finished span folder from its saved frames + SAM masks with track2 (no SAM, cheap).
python3 rerun2.py SPAN_DIR [SPAN_DIR ...]      (or 'all' = every /home/user/cap/b/*/ that has clip.json)
writes SPAN_DIR/track2.json (per-frame analyse output), clip2.json (HW units, camera removed, per shot), qa2.jpg (overlays)

Per span:
  * shots: a cut = big global change between consecutive frames (grey-histogram correlation drop or a spike in the
    downscaled frame difference) or a jump in the character (mask IoU after centring + head-size ratio).  Dissolves:
    frames that are a blend of their neighbours (residual of the best a*prev+(1-a)*next fit << difference to either).
    Every row carries shot_id; transition frames are flagged and their confidences scaled down.  Camera chain restarts per shot.
  * arm / leg identity: frame-to-frame assignment inside a shot on (shoulder, hand) in torso-local HW coordinates, so an arm
    keeps its id when it crosses the torso; screen side (sL/sR) is still reported per frame; near/far by ink darkness.
  * spikes: a keypoint that jumps > .25 HW and comes back next frame gets its confidence cut (no smoothing anywhere).
  * held: the character's pixels identical to the previous frame (ones/twos/holds) -> held=True.
"""
import sys, os, glob, json, itertools, cv2, numpy as np
sys.path.insert(0, '/home/user/rickcap')
import track2
from export import cam_chain, tf

B = '/home/user/cap/b/'


def frames_of(d):
    fs = sorted(int(os.path.basename(p)[2:6]) for p in glob.glob(d + 'f_*.jpg'))
    return [f for f in fs if os.path.exists(d + 'mask_%05d.png' % f)]


def small(im): return cv2.resize(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), (90, 160), interpolation=cv2.INTER_AREA).astype(np.float32)


def hist(im):
    h = cv2.calcHist([cv2.cvtColor(im, cv2.COLOR_BGR2HSV)], [0, 1, 2], None, [12, 6, 6], [0, 180, 0, 256, 0, 256])
    return cv2.normalize(h, h).flatten()


def detect_shots(ims, masks):
    n = len(ims); S = [small(i) for i in ims]; Hs = [hist(i) for i in ims]
    d = np.zeros(n); hc = np.ones(n); iou = np.ones(n); area = np.array([float((m > 0).sum()) for m in masks])
    for i in range(1, n):
        d[i] = float(np.mean(np.abs(S[i] - S[i - 1])))
        hc[i] = float(cv2.compareHist(Hs[i - 1], Hs[i], cv2.HISTCMP_CORREL))
        a, b = masks[i - 1] > 0, masks[i] > 0
        if a.any() and b.any():   # shape IoU after aligning centroids (camera moves shift the mask, cuts change it)
            ya, xa = np.nonzero(a); yb, xb = np.nonzero(b)
            M = np.float32([[1, 0, xa.mean() - xb.mean()], [0, 1, ya.mean() - yb.mean()]])
            bb = cv2.warpAffine(b.astype(np.uint8), M, (b.shape[1], b.shape[0]), flags=cv2.INTER_NEAREST) > 0
            iou[i] = (a & bb).sum() / max(1, (a | bb).sum())
        else: iou[i] = 0
    med = np.median(d[1:]) if n > 2 else 0
    cut = np.zeros(n, bool); trans = np.zeros(n, bool); why = [''] * n
    for i in range(1, n):
        ar = area[i] / max(1, area[i - 1])
        if hc[i] < 0.55 and d[i] > max(10, 2.5 * med): cut[i] = True; why[i] = 'hist %.2f diff %.1f' % (hc[i], d[i])
        elif d[i] > max(18, 4 * med): cut[i] = True; why[i] = 'diff %.1f' % d[i]
        elif iou[i] < 0.35 and (ar > 1.6 or ar < 0.62): cut[i] = True; why[i] = 'mask iou %.2f area x%.2f' % (iou[i], ar)
    # dissolve / blend frames: I_t ~ a I_{t-1} + (1-a) I_{t+1} with both differences large
    for i in range(1, n - 1):
        A, Bm, C = S[i - 1], S[i], S[i + 1]
        dd = (A - C).ravel(); den = float(dd @ dd)
        if den < 1e-3: continue
        a = float(np.clip(((Bm - C).ravel() @ dd) / den, 0, 1))
        res = float(np.mean(np.abs(Bm - (a * A + (1 - a) * C))))
        e1, e2 = float(np.mean(np.abs(Bm - A))), float(np.mean(np.abs(Bm - C)))
        if 0.15 < a < 0.85 and min(e1, e2) > max(8, 3 * med) and res < 0.45 * min(e1, e2):
            trans[i] = True; why[i] = (why[i] + ' blend a=%.2f' % a).strip()
    shot = np.cumsum(cut).astype(int)
    return shot, trans, dict(diff=d.round(2).tolist(), hist=hc.round(3).tolist(), iou=iou.round(3).tolist(), why=why)


def local(p, R):
    """image point -> torso-local HW coords (origin neck, x screen-right, y down along the torso axis is not used: keep screen axes)"""
    return (np.asarray(p, float) - np.asarray(R['neck'])) / R['hw']


def assign_ids(R_list, shot, kind):
    """stable ids for arms ('arm1','arm2') / legs inside each shot. Returns per frame list of (id, limb dict)."""
    key = 'arms' if kind == 'arm' else 'legs'
    root = 'shoulder' if kind == 'arm' else 'hip'; end = 'hand' if kind == 'arm' else 'toe'
    ids = [f'{kind}1', f'{kind}2']; out = []; last = {}; age = {}; prev_shot = None
    for t, R in enumerate(R_list):
        if shot[t] != prev_shot: last = {}; age = {}; prev_shot = shot[t]
        cur = R.get(key, []) if R.get('ok') else []
        res = {}
        if cur:
            if not last:
                # first sighting in a shot: id1 = screen-left
                cs = sorted(cur[:2], key=lambda l: np.asarray(l[root])[0])
                if len(cs) == 1: res[ids[0] if cs[0]['side'] == 'sL' else ids[1]] = cs[0]
                else:
                    for i, l in enumerate(cs): res[ids[i]] = l
            else:
                best = None
                for perm in itertools.permutations(ids, len(cur[:2])):
                    c = 0.0
                    for l, i in zip(cur[:2], perm):
                        if i in last:
                            p = last[i]
                            c += np.hypot(*(local(l[root], R) - p[0])) + 0.6 * np.hypot(*(local(l[end], R) - p[1]))
                            c += 0.4 * (l['side'] != p[2])          # screen side of the shoulder rarely flips
                        else: c += 2.0                              # opening a new id is expensive
                    if best is None or c < best[0]: best = (c, perm)
                for l, i in zip(cur[:2], best[1]): res[i] = l
        for i, l in res.items(): last[i] = (local(l[root], R), local(l[end], R), l['side']); age[i] = 0
        for i in list(last):
            if i not in res:
                age[i] = age.get(i, 0) + 1
                if age[i] > 15: del last[i]
        out.append(res)
    return out


def ink_of(im, poly):
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); P = np.array(poly)[3:-3].astype(int)
    if len(P) == 0: return 255.0
    P[:, 0] = P[:, 0].clip(0, g.shape[1] - 1); P[:, 1] = P[:, 1].clip(0, g.shape[0] - 1)
    return float(np.median(g[P[:, 1], P[:, 0]]))


def held_flags(ims, masks):
    out = [False]
    for i in range(1, len(ims)):
        m = cv2.dilate(((masks[i] > 0) | (masks[i - 1] > 0)).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
        if m.sum() < 50: out.append(False); continue
        d = np.abs(ims[i].astype(np.int16) - ims[i - 1].astype(np.int16)).max(2)[m]
        out.append(bool(np.mean(d) < 4.0 and np.percentile(d, 99) < 40))
    return out


def run(d):
    d = d.rstrip('/') + '/'
    job = json.load(open(d + 'job.json')) if os.path.exists(d + 'job.json') else {}
    fr = frames_of(d)
    if not fr: print('no frames', d); return
    ims = [cv2.imread(d + 'f_%04d.jpg' % f) for f in fr]; ms = [cv2.imread(d + 'mask_%05d.png' % f, 0) for f in fr]
    shot, trans, sdbg = detect_shots(ims, ms)
    hw = float(job.get('hw_px', 200)); R = []; hws = []
    for t, f in enumerate(fr):
        if t and shot[t] != shot[t - 1]: hws = []        # new shot: forget the size prior history
        prior = float(np.median(hws[-6:])) if hws else hw
        try: r = track2.analyse(ims[t], ms[t], prior)
        except Exception as e: r = dict(ok=False, why='err ' + repr(e)[:200])
        if not r.get('ok') and hws == [] and prior == hw:
            pass
        if r.get('ok') and r['conf'].get('head', 0) > 0.3: hws.append(r['hw'])
        r['f'] = f; r['shot_id'] = int(shot[t]); r['transition'] = bool(trans[t])
        R.append(r)
    # second pass with the span's own head size as prior (the catalogue hw_px is often off for wide shots)
    for s in sorted(set(shot)):
        idx = [t for t in range(len(fr)) if shot[t] == s]
        good = [R[t]['hw'] for t in idx if R[t].get('ok') and R[t]['conf'].get('head', 0) > 0.3]
        if not good: continue
        hmed = float(np.median(good))
        for t in idx:
            r = R[t]
            if (not r.get('ok')) or abs(r['hw'] / hmed - 1) > 0.12 or r['conf'].get('head', 0) < 0.3:
                try: r2 = track2.analyse(ims[t], ms[t], hmed)
                except Exception as e: r2 = dict(ok=False, why='err ' + repr(e)[:200])
                if r2.get('ok') and (not r.get('ok') or abs(r2['hw'] / hmed - 1) < abs(r['hw'] / hmed - 1)):
                    r2.update(f=r['f'], shot_id=r['shot_id'], transition=r['transition']); R[t] = r2
        for t in idx:   # head size far from the shot median: low confidence (head fit grabbed the hat / torso)
            r = R[t]
            if r.get('ok') and abs(r['hw'] / hmed - 1) > 0.15:
                for k in r['conf']: r['conf'][k] *= 0.4
                r['size_jump'] = round(r['hw'] / hmed, 3)
    held = held_flags(ims, ms)
    arm_ids = assign_ids(R, shot, 'arm'); leg_ids = assign_ids(R, shot, 'leg')
    for t, r in enumerate(R):
        r['held'] = held[t]
        if trans[t] and r.get('ok'):
            for k in r['conf']: r['conf'][k] *= 0.3
        if r.get('ok'):
            for l in r['limbs']:
                for i, x in list(arm_ids[t].items()) + list(leg_ids[t].items()):
                    if x['poly'] == l['poly']: l['id'] = i
    # spikes: per id keypoint jumps that return next frame
    def kp(t, name, pt):
        r = R[t]
        if not r.get('ok'): return None
        if name in ('head', 'neck', 'hip'):
            p = (r['head']['cx'], r['head']['cy']) if name == 'head' else r[name]
            return np.asarray(p, float) / r['hw']
        grp = arm_ids if name.startswith('arm') else leg_ids
        l = grp[t].get(name)
        return None if l is None else np.asarray(l[pt], float) / r['hw']
    names = [('head', None), ('neck', None), ('hip', None), ('arm1', 'hand'), ('arm2', 'hand'), ('arm1', 'shoulder'), ('arm2', 'shoulder'),
             ('leg1', 'toe'), ('leg2', 'toe')]
    for t in range(1, len(R) - 1):
        if shot[t - 1] != shot[t] or shot[t + 1] != shot[t] or held[t]: continue
        for nm, pt in names:
            a, b, c = kp(t - 1, nm, pt), kp(t, nm, pt), kp(t + 1, nm, pt)
            if a is None or b is None or c is None: continue
            if np.hypot(*(b - a)) > 0.25 and np.hypot(*(b - c)) > 0.25 and np.hypot(*(a - c)) < 0.12:
                R[t].setdefault('spikes', []).append(f'{nm}.{pt}' if pt else nm)
                ck = {'head': 'head', 'neck': 'neck', 'hip': 'hip'}.get(nm)
                if ck: R[t]['conf'][ck] *= 0.3
                else:
                    grp = arm_ids if nm.startswith('arm') else leg_ids
                    grp[t][nm]['conf'] = grp[t][nm]['conf'] * 0.3
    json.dump({str(r['f']): {k: v for k, v in r.items() if not k.startswith('_')} for r in R}, open(d + 'track2.json', 'w'))
    # ---- clip2: HW units, origin hip (or neck when the hip is hidden), y up; camera per shot
    rows = []
    near = {}
    for grp, nm in ((arm_ids, 'arm'), (leg_ids, 'leg')):
        for i in (nm + '1', nm + '2'):
            v = [ink_of(ims[t], grp[t][i]['poly']) for t in range(len(R)) if i in grp[t]]
            near[i] = float(np.median(v)) if v else 255.0
    is_near = {}
    for nm in ('arm', 'leg'):
        a, b = near[nm + '1'], near[nm + '2']
        if abs(a - b) > 15: is_near[nm + '1'], is_near[nm + '2'] = ('near', 'far') if a < b else ('far', 'near')
        else: is_near[nm + '1'] = is_near[nm + '2'] = 'unknown'
    for s in sorted(set(shot)):
        idx = [t for t in range(len(fr)) if shot[t] == s]
        M = cam_chain([ims[t] for t in idx], [ms[t] for t in idx])
        for j, t in enumerate(idx):
            r = R[t]; f = fr[t]
            if not r.get('ok'): rows.append(dict(f=f, ok=False, shot_id=int(s), why=r.get('why', ''))); continue
            hw_ = r['hw']; vis = r['vis']
            org = np.asarray(r['hip'] if vis.get('hip') else r['neck'], float)
            def loc(p): q = (np.asarray(p, float) - org) / hw_; return [round(float(q[0]), 4), round(float(-q[1]), 4)]
            scale = float(np.sqrt(abs(np.linalg.det(M[j][:2, :2]))))
            row = dict(f=f, ok=True, shot_id=int(s), transition=r['transition'], held=r['held'], origin='hip' if vis.get('hip') else 'neck',
                       hw_px=round(hw_, 2), hw_stage=round(hw_ * scale, 2), cam_scale=round(scale, 4),
                       origin_stage=[round(float(x), 2) for x in tf(M[j], org)],
                       head=loc((r['head']['cx'], r['head']['cy'])), neck=loc(r['neck']), hip=loc(r['hip']) if vis.get('hip') else None,
                       torso_roll_deg=round(-r['tilt'], 2), torso_len=round(r['torso_len'] / hw_, 4) if vis.get('hip') else None,
                       torso_wid=round(r['torso_wid'] / hw_, 4), conf={k: round(v, 3) for k, v in r['conf'].items()}, vis=vis,
                       spikes=r.get('spikes', []), size_jump=r.get('size_jump'))
            for grp, nm, pts in ((arm_ids, 'arm', ('shoulder', 'elbow', 'hand')), (leg_ids, 'leg', ('hip', 'knee', 'ankle', 'toe'))):
                for i in (nm + '1', nm + '2'):
                    l = grp[t].get(i)
                    if l is None: row[i] = None; continue
                    row[i] = dict(side=l['side'], depth=is_near[i], conf=round(l['conf'], 3), src=l['src'],
                                  **{p: loc(l[p]) for p in pts}, poly=[loc(p) for p in l['poly'][::3]] + [loc(l['poly'][-1])],
                                  end_stage=[round(float(x), 2) for x in tf(M[j], l[pts[-1]])])
            rows.append(row)
    rows.sort(key=lambda x: x['f'])
    json.dump(dict(label=job.get('label', ''), id=job.get('id', os.path.basename(d.rstrip('/'))), frames=[fr[0], fr[-1]], fps=30,
                   units='HW (head width of the frame); origin hip (or neck when the hip is hidden); x screen-right, y up',
                   shots=int(shot.max()) + 1, shot_dbg=sdbg, depth=is_near, tracker='track2', rows=rows), open(d + 'clip2.json', 'w'))
    qa_sheet(R, ims, fr, d + 'qa2.jpg', arm_ids, leg_ids)
    nok = sum(1 for r in R if r.get('ok'))
    mc = lambda k: np.mean([r['conf'].get(k, 0) for r in R if r.get('ok')] or [0])
    print('%s: %d/%d ok, shots %d, transitions %d, held %d | conf head %.2f hip %.2f armL %.2f armR %.2f legL %.2f legR %.2f' % (
        os.path.basename(d.rstrip('/')), nok, len(R), shot.max() + 1, int(trans.sum()), sum(held), mc('head'), mc('hip'), mc('armL'), mc('armR'), mc('legL'), mc('legR')), flush=True)


IDCOL = {'arm1': (255, 140, 0), 'arm2': (255, 0, 220), 'leg1': (0, 0, 255), 'leg2': (0, 210, 0)}


def draw2(im, r, arms, legs, s=1.0):
    o = im.copy()
    if not r.get('ok'): return o
    th = max(1, int(round(1.5 / s)))
    h = r['head']; cv2.circle(o, (int(round(h['cx'])), int(round(h['cy']))), int(round(h['r'])), (0, 255, 255), th)
    cv2.drawMarker(o, (int(h['cx']), int(h['cy'])), (0, 255, 255), cv2.MARKER_CROSS, int(14 / s), th)
    hipv = r['vis'].get('hip')
    cv2.line(o, tuple(map(int, r['neck'])), tuple(map(int, r['hip'])), (255, 0, 255) if hipv else (140, 140, 140), th)
    cv2.circle(o, tuple(map(int, r['neck'])), int(5 / s), (255, 255, 0), -1)
    if hipv: cv2.circle(o, tuple(map(int, r['hip'])), int(5 / s), (255, 0, 255), -1)
    for grp in (arms, legs):
        for i, l in grp.items():
            c = IDCOL[i]; cv2.polylines(o, [np.array(l['poly'], np.int32)], False, c, th)
            for k in ('shoulder', 'elbow', 'hand', 'hip', 'knee', 'ankle', 'toe'):
                if k in l:
                    cv2.circle(o, tuple(map(int, l[k])), int(5 / s), c, -1); cv2.circle(o, tuple(map(int, l[k])), int(5 / s), (0, 0, 0), 1)
    return o


def qa_sheet(R, ims, fr, out, arm_ids, leg_ids, per=6, maxn=24):
    good = [r['hw'] for r in R if r.get('ok')]
    hwm = float(np.median(good)) if good else 200
    idx = list(range(len(fr)))
    if len(idx) > maxn: idx = [idx[int(round(i))] for i in np.linspace(0, len(idx) - 1, maxn)]
    TW, TH = 330, 480; s = 110.0 / hwm      # head ~110 px in a tile: 1 px error of the sheet ~ hwm/110 source px
    tiles = []
    for t in idx:
        r = R[t]; im = ims[t]
        o = draw2(im, r, arm_ids[t], leg_ids[t], s)
        if r.get('ok'): cx, cy = r['head']['cx'], r['head']['cy']
        else: cx, cy = im.shape[1] / 2, im.shape[0] / 3
        W_, H_ = TW / s, TH / s; x0, y0 = int(cx - W_ / 2), int(cy - 0.22 * H_)
        c = np.zeros((int(H_), int(W_), 3), np.uint8); xs, ys = max(0, x0), max(0, y0)
        sub = o[ys:y0 + int(H_), xs:x0 + int(W_)]; c[ys - y0:ys - y0 + sub.shape[0], xs - x0:xs - x0 + sub.shape[1]] = sub
        c = cv2.resize(c, (TW, TH))
        lab = '%d s%d%s%s' % (fr[t], r.get('shot_id', 0), ' TR' if r.get('transition') else '', ' H' if r.get('held') else '')
        cv2.rectangle(c, (0, 0), (TW, 34), (0, 0, 0), -1)
        cv2.putText(c, lab, (3, 14), 0, 0.45, (0, 255, 0), 1)
        if r.get('ok'):
            cf = r['conf']
            cv2.putText(c, 'hd%.1f hp%.1f aL%.1f aR%.1f lL%.1f lR%.1f' % (cf.get('head', 0), cf.get('hip', 0), cf.get('armL', 0), cf.get('armR', 0), cf.get('legL', 0), cf.get('legR', 0)),
                        (3, 29), 0, 0.4, (0, 255, 255), 1)
        else: cv2.putText(c, 'FAIL ' + r.get('why', '')[:30], (3, 29), 0, 0.4, (0, 0, 255), 1)
        tiles.append(c)
    rows = [np.hstack(tiles[i:i + per] + [np.zeros_like(tiles[0])] * (per - len(tiles[i:i + per]))) for i in range(0, len(tiles), per)]
    cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 88])


if __name__ == '__main__':
    args = sys.argv[1:]
    if args == ['all']: args = sorted(os.path.dirname(p) + '/' for p in glob.glob(B + '*/clip.json'))
    for d in args: run(d)
