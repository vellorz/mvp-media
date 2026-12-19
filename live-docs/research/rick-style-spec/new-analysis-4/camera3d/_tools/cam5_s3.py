#!/usr/bin/env python3
"""cam5_s3.py VIDEO MOVES.json OUT.json - Method S3 (third principle, used only where S1 vs S2 agree < 75 %): direct photometric
alignment, no feature tracks. Per frame pair and fixed band T/M/B (far/char/near), ECC (MOTION_AFFINE, coarse-to-fine,
initialised by the previous pair) -> similarity; composed over the move. Ranking = band order by path. See PREREG_camera3d.md."""
import sys, json, time, numpy as np, cv2
sys.path.insert(0, '/root/work/tools5'); from cam5_lib import *
from cam5_s2 import compose
S = 0.5   # ECC at 270x480
def masks():
    out = {}
    for k, (a, b) in BANDS.items():
        m = np.zeros((int(H5*S), int(W5*S)), np.uint8); m[int(a*H5*S):int(b*H5*S)] = 255; out[k] = m
    return out
MK = masks()
def ecc(a, b, mask, init):
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 60, 1e-5); Wm = init.copy()
    for lev in (0.5, 1.0):
        sa = cv2.resize(a, None, fx=lev, fy=lev, interpolation=cv2.INTER_AREA).astype(np.float32); sb = cv2.resize(b, None, fx=lev, fy=lev, interpolation=cv2.INTER_AREA).astype(np.float32)
        sm = cv2.resize(mask, (sa.shape[1], sa.shape[0]), interpolation=cv2.INTER_NEAREST)
        Wl = Wm.copy(); Wl[:, 2] *= lev
        try: _, Wl = cv2.findTransformECC(sa, sb, Wl.astype(np.float32), cv2.MOTION_AFFINE, crit, sm, 5)
        except cv2.error: return None
        Wm = Wl.copy(); Wm[:, 2] /= lev
    return Wm
def to_sim(Wm):   # affine (ECC scale) -> similarity at 540 scale
    a = (Wm[0, 0] + Wm[1, 1])/2; b = (Wm[1, 0] - Wm[0, 1])/2
    return np.array([[a, -b, Wm[0, 2]/S], [b, a, Wm[1, 2]/S], [0, 0, 1.]])
def solve_move(frames, a, b):
    small = {n: cv2.resize(frames[n], None, fx=S, fy=S, interpolation=cv2.INTER_AREA) for n in range(a-1, b+1)}
    lay = {}; miss = {}
    for k in BANDS:
        Ms = []; init = np.eye(2, 3, dtype=np.float32); nm = 0
        for n in range(a, b+1):
            Wm = ecc(small[n-1], small[n], MK[k], init)
            if Wm is None: Wm = init.copy(); nm += 1
            Ms.append(to_sim(Wm)); init = Wm.astype(np.float32)
        g = summ(compose(Ms)); g['path'] = float(sum(speed(summ(M)) for M in Ms)); lay[k] = g; miss[k] = nm/len(Ms)
    if max(miss.values()) > 0.2: return dict(status='cannot', error='ECC failed on > 20 % of pairs', miss=miss)
    L = dict(far=lay['T'], char=lay['M'], near=lay['B'])
    order = sorted(BANDS, key=lambda k: lay[k]['path']); nm = {order[0]: 'far', order[1]: 'char', order[2]: 'near'}
    return dict(status='ok', nlayers=3, layers=L, scale_ratio=L['char']['scale'], pan=L['far']['dx'], tilt=L['far']['dy'], roll=L['far']['rot'],
                parallax_screen=L['near']['path']/L['far']['path'] if L['far']['path'] > 1e-9 else None, depth_ratio=None,
                band_labels={k: nm[k] for k in BANDS}, members={'far': {'frame_offset': 0, 'pts': []}, 'char': {'frame_offset': 0, 'pts': []}, 'near': {'frame_offset': 0, 'pts': []}}, miss=miss)
if __name__ == '__main__':
    video, mv, outp = sys.argv[1:4]; moves = json.load(open(mv)); need = set()
    for a, b in moves: need |= set(range(a-1, b+1))
    frames = load_frames(video, need); res = []
    for a, b in moves:
        t0 = time.time()
        try: r = solve_move(frames, a, b)
        except Exception as e: r = dict(status='cannot', error=repr(e)[:200])
        r.update(a=a, b=b, sec=round(time.time()-t0, 1)); res.append(r)
        print(a, b, r['status'], {k: (round(r[k], 3) if isinstance(r.get(k), float) else r.get(k)) for k in ('scale_ratio', 'pan', 'tilt', 'roll', 'parallax_screen')}, r['sec'], flush=True)
        json.dump(res, open(outp, 'w'))
