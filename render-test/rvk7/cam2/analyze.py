#!/usr/bin/env python3
"""Per-shot camera classification from measure.py npz, measurers A and B separately.
Writes shots.jsonl (one row per shot per video with both measurers' labels)."""
import sys, glob, json, os, numpy as np
from scipy.signal import savgol_filter, medfilt
R = 240.0  # px from centre to top edge at 270x480 (zoom -> px)
HOLD, DRIFT, FAST = 0.17, 1.25, 5.0  # px/f at 270 wide (x4 = px/f at 1080)

def comps(P, valid):
    z, rot, tx, ty = P[:, 0], P[:, 1], P[:, 2], P[:, 3]
    Z = z * R; RO = np.radians(rot) * R
    C = np.stack([Z, tx, ty, RO], 1)
    C[~valid] = np.nan
    return C

def fill(C):
    C = C.copy()
    for j in range(C.shape[1]):
        c = C[:, j]; bad = np.isnan(c)
        if bad.all(): C[:, j] = 0; continue
        idx = np.arange(len(c)); c[bad] = np.interp(idx[bad], idx[~bad], c[~bad]); C[:, j] = c
    return C

JOINS = {}
import csv
for f in glob.glob('/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis*/[0-9][0-9]_*/joins.verified.csv'):
    v = f.split('/')[-2]
    if v in JOINS: continue
    J = []
    for r in csv.DictReader(open(f)):
        try: J.append((int(r['start_frame']), int(float(r['len_f'] or 0))))
        except Exception: pass
    JOINS[v] = sorted(J)

def shots_from(D, A, B, minlen=8, video=None):
    """pair index i = frame i -> i+1 (frames 0-based); verified joins are 1-based frame numbers? treat as 0-based start."""
    n = len(D)
    if video in JOINS:
        out = []; s = 0
        for st, ln in JOINS[video]:
            e = st - 5  # pad: dissolve centring in the csv varies by a few frames
            if e - s >= minlen: out.append((s, e))
            s = st + ln + 4
        if n - s >= minlen: out.append((s, n))
        return out
    cut = np.where(D > 0.30)[0]
    b = [0] + [c + 1 for c in cut] + [n]
    return [(s, e) for s, e in zip(b[:-1], b[1:]) if e - s >= minlen]

def label(C, valid):
    """C: per-frame comps (Z,tx,ty,RO) inside one shot (filled+smoothed)."""
    n = len(C)
    if valid.mean() < 0.6: return None
    sp = np.abs(C[:, 0]) + np.hypot(C[:, 1], C[:, 2]) + np.abs(C[:, 3])
    tot = np.nansum(np.abs(C), 0)  # zoom, |tx|, |ty|, roll magnitude
    cum = np.nansum(C, 0)
    med = float(np.median(sp)); p90 = float(np.percentile(sp, 90))
    moving = float((sp > HOLD).mean()); fast = float((sp > FAST).mean())
    if p90 < HOLD: fam = 'hold'
    else:
        k = int(np.argmax(tot))
        if k == 0: fam = 'push' if cum[0] > 0 else 'pull'
        elif k == 1: fam = 'panx'
        elif k == 2: fam = 'tilty'
        else: fam = 'roll'
        # mixed if second component >= 60 % of the first
        srt = np.sort(tot)[::-1]
        if srt[1] >= 0.6 * srt[0]: fam += '+'
    tier = 'hold' if p90 < HOLD else 'drift' if p90 < DRIFT else 'move' if p90 < FAST else 'fast'
    # main move: frames above 15 % of the peak, longest contiguous run
    pk = sp.max(); run = None
    if pk > HOLD:
        on = sp > 0.15 * pk; best = (0, 0); s = None
        for i, v in enumerate(list(on) + [False]):
            if v and s is None: s = i
            if not v and s is not None:
                if i - s > best[1] - best[0]: best = (s, i)
                s = None
        a, b = best; seg = sp[a:b]
        pos = (np.argmax(seg) + 0.5) / max(len(seg), 1)
        shape = 'continuous' if (a <= 1 and b >= n - 1) else ('snap' if pos < 0.3 else 'build' if pos > 0.7 else 'inout')
        const = float((seg >= 0.8 * pk).mean())
        run = dict(start=int(a), end=int(b), len=int(b - a), peakpos=round(float(pos), 2), shape=shape, const=round(const, 2))
    # handheld jitter: high-pass of the cumulative path
    jit = None
    if n >= 21:
        path = np.cumsum(C[:, 1:3], 0)
        hp = path - savgol_filter(path, 15, 2, axis=0)
        jit = float(np.sqrt((hp ** 2).sum(1).mean()))
    return dict(fam=fam, tier=tier, med=round(med, 3), p90=round(p90, 3), moving=round(moving, 2), fast=round(fast, 2),
                zoom_pct=round(float(np.prod(1 + C[:, 0] / R) - 1) * 100, 1), pan_w=round(float(cum[1] / 270), 3),
                tilt_h=round(float(cum[2] / 480), 3), roll_px=round(float(cum[3]), 1), run=run, jit=None if jit is None else round(jit, 3))

def parallax(B, s, e):
    """B cols 5..8: residual tx/ty of the top third (far) and bottom third (near).
    returns ratio far/near along the dominant translation axis, or None."""
    T = B[s:e, 5:9]; ok = ~np.isnan(T).any(1)
    if ok.sum() < 6: return None
    tx_t, ty_t, tx_b, ty_b = [T[ok, i].sum() for i in range(4)]
    # residual is relative to the centre fit; add the centre translation back
    tx_c, ty_c = np.nansum(B[s:e, 2][ok]), np.nansum(B[s:e, 3][ok])
    ax = 0 if abs(tx_c) >= abs(ty_c) else 1
    far = (tx_t + tx_c) if ax == 0 else (ty_t + ty_c)
    near = (tx_b + tx_c) if ax == 0 else (ty_b + ty_c)
    if max(abs(far), abs(near)) < 3: return None
    r = far / near if abs(near) > 1e-6 else 9.9
    return dict(axis='x' if ax == 0 else 'y', far=round(float(far), 1), near=round(float(near), 1), ratio=round(float(r), 2))

def run_one(path):
    z = np.load(path); A, B, D = z['A'], z['B'], z['D']
    vA = (np.abs(A[:, 0]) < 0.15) & (A[:, 4] >= 0.4) & (A[:, 5] >= 20) & ~np.isnan(A[:, 0])
    vB = (np.abs(B[:, 0]) < 0.15) & (B[:, 4] >= 0.5) & ~np.isnan(B[:, 0])
    CA, CB = comps(A, vA), comps(B, vB)
    rows = []
    video = os.path.basename(path)[:-4]
    for s, e in shots_from(D, A, B, video=video):
        la = lb = None
        if vA[s:e].mean() >= 0.6:
            c = fill(CA[s:e]); c = medfilt(c, (5, 1)) if len(c) >= 5 else c
            la = label(c, vA[s:e])
        if vB[s:e].mean() >= 0.6:
            c = fill(CB[s:e]); c = medfilt(c, (5, 1)) if len(c) >= 5 else c
            lb = label(c, vB[s:e])
        rows.append(dict(video=os.path.basename(path)[:-4], s=int(s), e=int(e), len=int(e - s), A=la, B=lb, par=parallax(B, s, e)))
    return rows

if __name__ == '__main__':
    out = open(sys.argv[1], 'w')
    for p in sorted(glob.glob(sys.argv[2])):
        for r in run_one(p): out.write(json.dumps(r) + '\n')
