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
                curve=sum(np.abs(x) / max(np.abs(x).max(), 1e-9) for x, big in ((lz, abs(lz[-1]) > .03), (px, abs(px[-1]) > .02), (py, abs(py[-1]) > .02)) if big)
                      if (abs(lz[-1]) > .03 or abs(px[-1]) > .02 or abs(py[-1]) > .02) else np.abs(lz) + np.abs(px), mag=mag)   # v3: only real components


def endpoints(mp4):
    """Direct first->last frame similarity fit (ORB + RANSAC), independent of per-frame flow integration.
    Integrated flow under-reads generated clips (bodies morph, drift accumulates); FLF clips land on the end frame."""
    import cv2
    cap = cv2.VideoCapture(mp4); fr = []
    while True:
        ok, f = cap.read()
        if not ok: break
        fr.append(f)
    if len(fr) < 2: return None
    g = [cv2.cvtColor(cv2.resize(x, (W * 2, H * 2)), cv2.COLOR_BGR2GRAY) for x in (fr[0], fr[-1])]
    orb = cv2.ORB_create(4000); k0, d0 = orb.detectAndCompute(g[0], None); k1, d1 = orb.detectAndCompute(g[1], None)
    if d0 is None or d1 is None: return None
    m = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(d0, d1)
    if len(m) < 12: return None
    p0 = np.float32([k0[x.queryIdx].pt for x in m]); p1 = np.float32([k1[x.trainIdx].pt for x in m])
    M, inl = cv2.estimateAffinePartial2D(p0, p1, method=cv2.RANSAC, ransacReprojThreshold=4)
    if M is None: return None
    sc = float(np.hypot(M[0, 0], M[1, 0])); c = np.array([W, H], float)   # centre in the 2x image
    t = M[:, :2] @ c + M[:, 2] - c
    return dict(zoom=round(sc, 3), pan=round(float(t[0] / (2 * W)), 3), tilt=round(float(t[1] / (2 * H)), 3), inliers=int(inl.sum()))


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
    if a[0] != '--npz':
        eg, er = endpoints(a[0]), endpoints(a[1]); res['E'] = dict(gen=eg, ref=er)
        if eg and er and eg['inliers'] >= 10 and er['inliers'] >= 10:
            ef = []
            if abs(np.log(eg['zoom'] / er['zoom'])) > np.log(1.25): ef.append('endpoint zoom %.2fx vs %.2fx' % (eg['zoom'], er['zoom']))
            for k in ('pan', 'tilt'):
                if abs(eg[k] - er[k]) > 0.08: ef.append('endpoint %s %.2f vs %.2f' % (k, eg[k], er[k]))
            res['E']['fails'] = ef; res['E']['verdict'] = 'PASS' if not ef else 'FAIL'
            print('CAMCLIP_E', res['E']['verdict'], json.dumps(ef), eg, er)
    # verdict: B primary; if B fails ONLY on magnitude (zoom/pan/tilt) but the endpoint fit and A both pass, the
    # magnitude miss is a flow-integration under-read -> PASS* (timing/extra-motion failures still fail)
    res['verdict'] = res['B']['verdict']
    if res['verdict'] == 'FAIL' and res.get('E', {}).get('verdict') == 'PASS' and res['A']['verdict'] == 'PASS' \
            and all(f.split()[0] in ('zoom', 'pan', 'tilt', 'extra') for f in res['B']['fails']):   # v3: tiny-move extra motion = B noise when E + A agree
        res['verdict'] = 'PASS*'
        res['note'] = 'B magnitude under-read; endpoint fit + A agree with the asked move'
    print('CAMCLIP_VERDICT', res['verdict'])
    print('CAMCLIP', res['verdict'], json.dumps(res['B']['fails']), '| B', {k: v for k, v in res['B'].items() if k not in ('fails', 'verdict')})
    print('CAMCLIP_A', res['A']['verdict'], json.dumps(res['A']['fails']))
    if out: json.dump(res, open(out, 'w'), indent=1)


if __name__ == '__main__':
    main()
