"""rickcap.export - turn per-frame track results into a Rick motion clip (JSON + CSV) for retargeting.
python3 export.py TRACK.json FRAMEPATH(%04d) MASKPATH(%05d) F0 F1 OUT_PREFIX [label] [facing]
Camera: background ORB matches (character mask excluded) -> partial-affine per frame, chained to F0 ("stage" coords = F0 image px).
Units: HW (head width) of each frame; character space = origin at hip, x screen-right, y UP.
Limb identity: continuity of the end point in stage coords (Hungarian on 2x2); near/far by ink darkness (Rick: far limbs lighter grey)."""
import cv2, numpy as np, json, sys, itertools

def cam_chain(frames, masks):
    orb = cv2.ORB_create(3000); M = [np.eye(3)]; prev = None
    for im, m in zip(frames, masks):
        g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
        bg = (cv2.dilate(m, np.ones((41, 41), np.uint8)) == 0).astype(np.uint8) * 255
        bg[:int(0.03 * g.shape[0])] = 0
        kp, de = orb.detectAndCompute(g, bg)
        if prev is not None:
            kp0, de0 = prev; A = None
            if de is not None and de0 is not None and len(kp) > 8 and len(kp0) > 8:
                mt = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(de0, de)
                if len(mt) >= 8:
                    p0 = np.float32([kp0[x.queryIdx].pt for x in mt]); p1 = np.float32([kp[x.trainIdx].pt for x in mt])
                    A, inl = cv2.estimateAffinePartial2D(p1, p0, method=cv2.RANSAC, ransacReprojThreshold=2.5)
            A3 = np.eye(3) if A is None else np.vstack([A, [0, 0, 1]])
            M.append(M[-1] @ A3)   # maps current px -> F0 px
        prev = (kp, de)
    return M

def tf(M, p): v = M @ np.array([p[0], p[1], 1.0]); return v[:2]

def ink(im, poly):
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); P = np.array(poly)[2:-2].astype(int)
    P[:, 0] = P[:, 0].clip(0, g.shape[1] - 1); P[:, 1] = P[:, 1].clip(0, g.shape[0] - 1)
    return float(np.median(g[P[:, 1], P[:, 0]]))

def assign(prev, cur, key, M):
    """order cur (list of limbs) to best match prev (list, may hold None) by end-point distance in stage coords"""
    if not prev or all(p is None for p in prev): return cur + [None] * (2 - len(cur))
    best = None
    for perm in itertools.permutations(range(2)):
        c = 0
        for i, j in enumerate(perm):
            if prev[i] is None or j >= len(cur): continue
            c += np.hypot(*(tf(M, cur[j]['kp'][key]) - prev[i]['_st']))
        if best is None or c < best[0]: best = (c, perm)
    return [cur[j] if j < len(cur) else None for j in best[1]]

def main():
    T = {int(k): v for k, v in json.load(open(sys.argv[1])).items()}
    FP, MP, F0, F1, OUT = sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
    label = sys.argv[7] if len(sys.argv) > 7 else 'action'; facing = sys.argv[8] if len(sys.argv) > 8 else ''
    fr = list(range(F0, F1 + 1)); ims = [cv2.imread(FP % f) for f in fr]; ms = [cv2.imread(MP % f, 0) for f in fr]
    M = cam_chain(ims, ms)
    rows = []; pl = [None, None]; pa = [None, None]; prevrow = None
    for i, f in enumerate(fr):
        r = T.get(f, {}); im = ims[i]
        if not r.get('ok'): rows.append(dict(f=f, ok=False)); continue
        hw = r['hw']; hip = np.array(r['hip']); Mi = M[i]
        scale = float(np.sqrt(abs(np.linalg.det(Mi[:2, :2]))))   # current px -> F0 px
        def loc(p): d = (np.array(p) - hip) / hw; return [round(float(d[0]), 4), round(float(-d[1]), 4)]
        legs = [l for l in r['limbs'] if l['kind'] == 'leg']; arms = [l for l in r['limbs'] if l['kind'] == 'arm']
        for l in legs + arms: l['_ink'] = ink(im, l['poly'])
        if len(legs) == 2 and abs(legs[0]['_ink'] - legs[1]['_ink']) > 18:
            legs = sorted(legs, key=lambda l: l['_ink'])          # [near (dark), far (grey)]
        else: legs = assign(pl, legs, 'end', Mi)
        arms = assign(pa, arms, 'end', Mi)
        for l in legs + arms:
            if l: l['_st'] = tf(Mi, l['kp']['end'])
        row = dict(f=f, ok=True, hw_px=round(hw, 2), hw_stage=round(hw * scale, 2), cam_scale=round(scale, 4),
                   hip_stage=[round(float(x), 2) for x in tf(Mi, hip)], head=loc((r['head']['cx'], r['head']['cy'])),
                   neck=loc(r['neck']), torso_roll_deg=round(-r['tilt'], 2), torso_len=round(r['torso_len'] / hw, 4),
                   torso_wid=round(r['torso_wid'] / hw, 4), facing=facing)
        for nm, L in (('legA', legs[0]), ('legB', legs[1]), ('armA', arms[0]), ('armB', arms[1])):
            if L is None: row[nm] = None; continue
            k = L['kp']; d = dict(root=loc(k['root']), mid=loc(k['mid']), end=loc(k['end']), poly=[loc(p) for p in L['poly'][::3]] + [loc(L['poly'][-1])],
                                  ink=round(L['_ink'], 1), end_stage=[round(float(x), 2) for x in L['_st']])
            if 'ankle' in k: d['ankle'] = loc(k['ankle'])
            row[nm] = d
        pl = [l if l else p for l, p in zip(legs, pl)]; pa = [a if a else p for a, p in zip(arms, pa)]
        rows.append(row)
    ok = [x for x in rows if x['ok']]
    # near/far by ink: darker = near
    for a, b in (('legA', 'legB'), ('armA', 'armB')):
        ia = np.median([x[a]['ink'] for x in ok if x.get(a)] or [0]); ib = np.median([x[b]['ink'] for x in ok if x.get(b)] or [0])
        for x in ok: x[a + '_is'] = 'near' if ia <= ib else 'far'; x[b + '_is'] = 'far' if ia <= ib else 'near'
    # per-frame derived: planted (end speed in stage HW/f), held drawings
    for i in range(1, len(rows)):
        x, p = rows[i], rows[i - 1]
        if not (x['ok'] and p['ok']): continue
        for nm in ('legA', 'legB', 'armA', 'armB'):
            if x.get(nm) and p.get(nm):
                v = np.hypot(*(np.array(x[nm]['end_stage']) - p[nm]['end_stage'])) / x['hw_stage']
                x[nm]['end_speed'] = round(float(v), 4)
                dp = np.max(np.hypot(*(np.array(x[nm]['poly']) - np.array(p[nm]['poly'])).T))
                x[nm]['held'] = bool(dp < 0.015)
        x['head_held'] = bool(np.hypot(*(np.array(x['head']) - p['head'])) < 0.01)
    json.dump(dict(label=label, frames=[F0, F1], fps=30, units='HW, hip origin, y up', rows=rows), open(OUT + '.json', 'w'), indent=0)
    # CSV in the motion thread's format
    cols = ['f', 'head_x', 'head_y', 'neck_x', 'neck_y', 'torso_roll', 'hip_stage_x', 'hip_stage_y', 'hw_stage']
    for s in ('near', 'far'): cols += [f'{s}_{p}_{c}' for p in ('shoulder', 'elbow', 'hand') for c in 'xy']
    for s in ('near', 'far'): cols += [f'{s}_{p}_{c}' for p in ('hip', 'knee', 'ankle', 'toe') for c in 'xy'] + [f'{s}_foot_speed']
    with open(OUT + '.csv', 'w') as fh:
        fh.write(','.join(cols) + '\n')
        for x in rows:
            if not x['ok']: fh.write(f"{x['f']}" + ',' * (len(cols) - 1) + '\n'); continue
            v = [x['f'], *x['head'], *x['neck'], x['torso_roll_deg'], *x['hip_stage'], x['hw_stage']]
            for s in ('near', 'far'):
                nm = next((n for n in ('armA', 'armB') if x.get(n + '_is') == s), None); L = x.get(nm) if nm else None
                v += (L['root'] + L['mid'] + L['end']) if L else [''] * 6
            for s in ('near', 'far'):
                nm = next((n for n in ('legA', 'legB') if x.get(n + '_is') == s), None); L = x.get(nm) if nm else None
                v += (L['root'] + L['mid'] + L.get('ankle', L['end']) + L['end'] + [L.get('end_speed', '')]) if L else [''] * 9
            fh.write(','.join(str(a) for a in v) + '\n')
    print('wrote', OUT, len(ok), 'ok of', len(rows))

if __name__ == '__main__': main()
