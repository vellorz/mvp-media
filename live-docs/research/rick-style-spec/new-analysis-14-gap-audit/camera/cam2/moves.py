#!/usr/bin/env python3
"""Per-frame + per-move camera grammar, measurers A and B, with agreement.
usage: moves.py out.json npzglob [--auto-cuts]"""
import sys, glob, json, os, numpy as np
from scipy.ndimage import median_filter, uniform_filter1d
sys.path.insert(0, '/root/cam')
from analyze import JOINS, comps, fill, R
HOLD, DRIFT, FAST = 0.17, 1.25, 5.0
FAM = ['hold', 'push', 'pull', 'pan', 'tilt', 'roll']

def shots(video, D, A, B):
    n = len(D)
    if video in JOINS:
        out = []; s = 0
        for st, ln in JOINS[video]:
            e = st - 5
            if e - s >= 8: out.append((s, e))
            s = st + ln + 4
        if n - s >= 8: out.append((s, n))
        return out, 'verified'
    # auto: hard cut = D spike; dissolve = run of D > 0.12 over 4+ frames or both trackers failing
    vA = A[:, 4] >= 0.3; bad = (D > 0.25) | ((~vA) & (B[:, 9] > 2.5)) | (np.convolve(D > 0.10, np.ones(5), 'same') >= 4)
    out = []; s = 0; i = 0
    while i < n:
        if bad[i]:
            j = i
            while j < n and bad[j]: j += 1
            if i - 2 - s >= 8: out.append((s, i - 2))
            s = j + 2; i = j
        i += 1
    if n - s >= 8: out.append((s, n))
    return out, 'auto'

def perframe(C):
    C = median_filter(C, size=(7, 1)); C = uniform_filter1d(C, 5, axis=0)
    a = np.abs(C); sp = a[:, 0] + np.hypot(C[:, 1], C[:, 2]) + a[:, 3]
    k = np.argmax(np.stack([a[:, 0], a[:, 1], a[:, 2], a[:, 3]], 1), 1)
    fam = np.where(k == 0, np.where(C[:, 0] > 0, 1, 2), k + 2)
    fam[sp < HOLD] = 0
    tier = np.digitize(sp, [HOLD, DRIFT, FAST])  # 0 hold 1 drift 2 move 3 fast
    return C, sp, fam, tier

def segments(fam, sp, C, minlen=6):
    n = len(fam); runs = []; s = 0
    for i in range(1, n + 1):
        if i == n or fam[i] != fam[s]: runs.append([s, i, int(fam[s])]); s = i
    # merge short runs into the previous one
    m = []
    for r in runs:
        if m and (r[1] - r[0] < minlen or m[-1][1] - m[-1][0] < minlen) and (r[2] != 0 or m[-1][2] != 0):
            if m[-1][1] - m[-1][0] >= r[1] - r[0]: m[-1][1] = r[1]
            else: r[0] = m[-1][0]; m[-1] = r
        else: m.append(r)
    out = []
    for s, e, f in m:
        seg = sp[s:e]; pk = float(seg.max()); pos = (int(np.argmax(seg)) + 0.5) / (e - s)
        shape = 'snap' if pos < 0.3 else 'build' if pos > 0.7 else 'inout'
        z = float(np.prod(1 + np.clip(C[s:e, 0], -0.05 * R, 0.05 * R) / R) - 1)
        out.append(dict(s=s, e=e, len=e - s, fam=FAM[f], peak=round(pk, 2), shape=shape, pos=round(pos, 2),
                        zoom=round(z * 100, 1), pan=round(float(C[s:e, 1].sum() / 270), 3), tilt=round(float(C[s:e, 2].sum() / 480), 3),
                        roll=round(float(np.degrees(C[s:e, 3].sum() / R)), 1),
                        const=round(float((seg >= 0.8 * pk).mean()), 2)))
    return out

def jitter(C):
    if len(C) < 31: return None
    from scipy.signal import savgol_filter
    p = np.cumsum(C[:, 1:3], 0); hp = p - savgol_filter(p, 15, 2, axis=0)
    return float(np.sqrt((hp ** 2).sum(1).mean()))

def one(path):
    z = np.load(path); A, B, D = z['A'], z['B'], z['D']; video = os.path.basename(path)[:-4]
    vA = (np.abs(A[:, 0]) < 0.15) & (A[:, 4] >= 0.4) & (A[:, 5] >= 20)
    vB = (np.abs(B[:, 0]) < 0.15) & (B[:, 4] >= 0.5)
    CA, CB = comps(A, vA), comps(B, vB)
    sh, src = shots(video, D, A, B)
    res = dict(video=video, frames=len(D) + 1, shotsrc=src, shots=[])
    for s, e in sh:
        row = dict(s=s, e=e)
        for nm, Cx, v in (('A', CA, vA), ('B', CB, vB)):
            if v[s:e].mean() < 0.6 or e - s < 8: row[nm] = None; continue
            C, sp, fam, tier = perframe(fill(Cx[s:e]))
            row[nm] = dict(fam=fam.tolist(), tier=tier.tolist(), sp=np.round(sp, 2).tolist(), segs=segments(fam, sp, C),
                           jit=jitter(fill(Cx[s:e])))
        # parallax from B: far (top third) vs near (bottom third) translation, per 15-frame window
        T = B[s:e, 5:9]; tc = B[s:e, 2:4]; pw = []
        for w in range(0, e - s - 14, 15):
            t = T[w:w + 15]; c = tc[w:w + 15]; ok = ~np.isnan(t).any(1) & ~np.isnan(c).any(1)
            if ok.sum() < 10: continue
            far = (t[ok, :2] + c[ok]).sum(0); near = (t[ok, 2:] + c[ok]).sum(0)
            ax = int(np.argmax(np.abs(c[ok].sum(0))))
            if max(abs(far[ax]), abs(near[ax])) < 4: continue
            pw.append(dict(f=s + w, ax='xy'[ax], far=round(float(far[ax]), 1), near=round(float(near[ax]), 1)))
        row['par'] = pw
        res['shots'].append(row)
    return res

if __name__ == '__main__':
    out = [one(p) for p in sorted(glob.glob(sys.argv[2]))]
    json.dump(out, open(sys.argv[1], 'w'))
    print(len(out), 'videos')
