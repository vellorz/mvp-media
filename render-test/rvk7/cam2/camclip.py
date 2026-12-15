#!/usr/bin/env python3
"""camclip: did a generated clip do the camera move it was asked for?
Compares the camera of a GENERATED clip with a REFERENCE clip of the same move (the Blender camera path rendered
cheaply, e.g. prev.py 270x480 4 spp over the same frames). Both are measured with measure.py (A = ORB edges,
B = Farneback dense); B is the primary reading, A is printed as a second opinion.
Reports per clip: total zoom (x), pan and tilt (fraction of frame width/height, + = content moves right/down),
roll (deg), the timing curve correlation (cumulative move resampled to the same length), and EXTRA motion
(share of frames where the generated camera moves while the reference is still, i.e. drift the model invented).
Verdict PASS when: zoom within +-25 % (log ratio), pan/tilt within .08 of frame, same direction for any move
bigger than .05, timing corr >= .8 (if the reference moves), extra motion <= 15 % of frames.
usage: camclip.py GEN.mp4 REF.mp4 [OUT.json]       (needs measure.py next to it; opencv-python-headless, numpy)
       camclip.py --npz GEN.npz REF.npz [OUT.json]  (already measured)
"""
import sys, os, json, subprocess, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 270, 480


def measure(mp4):
    out = mp4 + '.camclip.npz'
    subprocess.run([sys.executable, os.path.join(HERE, 'measure.py'), mp4, out], check=True, capture_output=True)
    return out


def series(npz, key):
    d = np.load(npz, allow_pickle=True); M = np.asarray(d[key], float)
    s, r, tx, ty = M[:, 0], M[:, 1], M[:, 2], M[:, 3]
    ok = np.isfinite(s) & (np.abs(s) < 0.3)   # drop failed fits / cuts
    s, r, tx, ty = [np.where(ok, x, 0.0) for x in (s, r, tx, ty)]
    return dict(lz=np.log1p(s), r=r, tx=tx / W, ty=ty / H)


def summary(S):
    lz = np.cumsum(S['lz']); px = np.cumsum(S['tx']); py = np.cumsum(S['ty']); rr = np.cumsum(S['r'])
    mag = np.abs(S['lz']) * 8 + np.hypot(S['tx'], S['ty']) + np.abs(S['r']) / 60   # rough per-frame motion size
    return dict(zoom=float(np.exp(lz[-1])), pan=float(px[-1]), tilt=float(py[-1]), roll=float(rr[-1]),
                curve=np.abs(lz) / max(np.abs(lz).max(), 1e-9) + np.abs(px) / max(np.abs(px).max(), 1e-9), mag=mag)


def resample(x, n):
    return np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(x)), x)


def compare(G, R):
    n = 64; cg, cr = resample(G['curve'], n), resample(R['curve'], n)
    corr = float(np.corrcoef(cg, cr)[0, 1]) if cr.std() > 1e-6 and cg.std() > 1e-6 else None
    mg, mr = resample(G['mag'], n), resample(R['mag'], n)
    thr = 0.004
    extra = float(np.mean((mg > thr) & (mr <= thr)))
    zr = float(np.log(G['zoom']) - np.log(R['zoom']))
    fails = []
    if abs(zr) > np.log(1.25): fails.append('zoom %.2fx vs asked %.2fx' % (G['zoom'], R['zoom']))
    for k in ('pan', 'tilt'):
        if abs(G[k] - R[k]) > 0.08: fails.append('%s %.2f vs asked %.2f' % (k, G[k], R[k]))
        if abs(R[k]) > 0.05 and np.sign(G[k]) != np.sign(R[k]): fails.append('%s direction flipped' % k)
    if corr is not None and corr < 0.8 and (abs(np.log(R['zoom'])) > 0.05 or max(abs(R['pan']), abs(R['tilt'])) > 0.05):
        fails.append('timing corr %.2f' % corr)
    if extra > 0.15: fails.append('extra camera motion on %.0f %% of frames' % (100 * extra))
    return dict(zoom_gen=round(G['zoom'], 3), zoom_ref=round(R['zoom'], 3), pan_gen=round(G['pan'], 3), pan_ref=round(R['pan'], 3),
                tilt_gen=round(G['tilt'], 3), tilt_ref=round(R['tilt'], 3), roll_gen=round(G['roll'], 2), roll_ref=round(R['roll'], 2),
                timing_corr=None if corr is None else round(corr, 3), extra_motion=round(extra, 3), fails=fails, verdict='PASS' if not fails else 'FAIL')


def main():
    a = sys.argv[1:]
    if a and a[0] == '--npz': gn, rn = a[1], a[2]; out = a[3] if len(a) > 3 else None
    else: gn, rn = measure(a[0]), measure(a[1]); out = a[2] if len(a) > 2 else None
    res = {}
    for key in ('B', 'A'):
        res[key] = compare(summary(series(gn, key)), summary(series(rn, key)))
    res['verdict'] = res['B']['verdict']
    print('CAMCLIP', res['verdict'], json.dumps(res['B']['fails']), '| B', {k: v for k, v in res['B'].items() if k not in ('fails', 'verdict')})
    print('CAMCLIP_A', res['A']['verdict'], json.dumps(res['A']['fails']))
    if out: json.dump(res, open(out, 'w'), indent=1)


if __name__ == '__main__':
    main()
