#!/usr/bin/env python3
"""cam6_locked.py VIDEO SHOTS.json OUT.json - what stays locked inside a shot: 6 x 10 cell grid, two methods.
L1: Shi-Tomasi corners + LK per frame pair, per-cell median displacement vector. L2: DIS dense flow (270x480), per-cell median flow
over textured pixels. A per-pair cell motion under 0.15 px (540 scale) counts as 0 (noise dead zone). Cell locked when the summed
motion over the shot <= 1 % W and no pair > 0.2 % W; unknown when fewer than half the pairs give a measurement."""
import sys, json, numpy as np, cv2
sys.path.insert(0, '/root/work/tools6'); from cam6_lib import *
NC, NR = 6, 10; DZ = 0.15
DIS = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
LKP = dict(winSize=(21, 21), maxLevel=4, criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 30, 0.01))
def cell_of(x, y): return np.clip((y*NR/H5).astype(int), 0, NR-1)*NC + np.clip((x*NC/W5).astype(int), 0, NC-1)
YY, XX = np.mgrid[0:480, 0:270]; CELL2 = cell_of(XX.ravel()*2.0, YY.ravel()*2.0)
def shot(frs):
    n = len(frs) - 1; tot = {m: np.zeros(NC*NR) for m in ('L1', 'L2')}; mx = {m: np.zeros(NC*NR) for m in ('L1', 'L2')}; cnt = {m: np.zeros(NC*NR) for m in ('L1', 'L2')}
    for i in range(1, len(frs)):
        a, b = frs[i-1], frs[i]
        c = cv2.goodFeaturesToTrack(a, 1500, 0.01, 5, blockSize=5)
        if c is not None:
            p = c.reshape(-1, 1, 2); q, st, _ = cv2.calcOpticalFlowPyrLK(a, b, p, None, **LKP); r, st2, _ = cv2.calcOpticalFlowPyrLK(b, a, q, None, **LKP)
            ok = (st.ravel() == 1) & (st2.ravel() == 1) & (np.linalg.norm((r-p).reshape(-1, 2), axis=1) < 0.5)
            p, d = p.reshape(-1, 2)[ok], (q-p).reshape(-1, 2)[ok]; cl = cell_of(p[:, 0], p[:, 1])
            for k in np.unique(cl):
                s = cl == k
                if s.sum() >= 3:
                    v = float(np.linalg.norm(np.median(d[s], 0))); v = 0.0 if v < DZ else v
                    tot['L1'][k] += v; mx['L1'][k] = max(mx['L1'][k], v); cnt['L1'][k] += 1
        sa, sb = cv2.resize(a, (270, 480), interpolation=cv2.INTER_AREA), cv2.resize(b, (270, 480), interpolation=cv2.INTER_AREA)
        F = DIS.calc(sa, sb, None).reshape(-1, 2)*2
        g = np.hypot(cv2.Sobel(sa, cv2.CV_32F, 1, 0), cv2.Sobel(sa, cv2.CV_32F, 0, 1)).ravel() > 25
        for k in range(NC*NR):
            s = g & (CELL2 == k)
            if s.sum() >= 20:
                v = float(np.linalg.norm(np.median(F[s], 0))); v = 0.0 if v < DZ else v
                tot['L2'][k] += v; mx['L2'][k] = max(mx['L2'][k], v); cnt['L2'][k] += 1
    out = {}
    for m in ('L1', 'L2'):
        s = ''
        for k in range(NC*NR):
            if cnt[m][k] < 0.5*n: s += '?'
            else: s += '1' if (tot[m][k]/W5*100 <= 1.0 and mx[m][k]/W5*100 <= 0.2) else '0'
        out[m] = s
    return out
if __name__ == '__main__':
    video, sp, outp = sys.argv[1:4]; shots = json.load(open(sp)); need = set()
    for a, b in shots: need |= set(range(a, b+1))
    frames = load_frames(video, need); res = []
    for a, b in shots:
        frs = [frames[n] for n in range(a, b+1) if n in frames]
        r = shot(frs) if len(frs) >= 3 else dict(L1='?'*60, L2='?'*60)
        known = [(x, y) for x, y in zip(r['L1'], r['L2']) if x != '?' and y != '?']
        r.update(a=a, b=b, locked_share_L1=round(r['L1'].count('1')/60, 3), locked_share_L2=round(r['L2'].count('1')/60, 3),
                 cell_agree=round(sum(x == y for x, y in known)/len(known), 3) if known else None, n_known_both=len(known)); res.append(r)
        print(a, b, r['L1'], r['L2'], r['cell_agree'], flush=True)
    json.dump(res, open(outp, 'w'))
