#!/usr/bin/env python3
"""mot_prep.py  - (1) locked-camera inventory per video from camA.csv/camB.csv (speed_f < 0.05 % W/f on BOTH, runs >= 12 f inside a shot);
(2) item list of all logged actions with shot bounds, locked share of the logged window; (3) box proposals from camera-compensated
(camA) frame-difference energy over the logged window.  Writes new-analysis-3/motion/locked_inventory.json and
/root/work/scratch_motion/items.json"""
import json, csv, numpy as np, cv2
N2 = '/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-2/'
OUT = '/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-3/motion/'
IDS = ['03_7xS87iActkU', '12_0m6G8pDtzNs', '04_Mz72MuPgnGY', '10_GM9UKnZ6JFw', '14_VS1Z_Q-Klt8', '22_i4hYq1oSXTg', '24_aD73kaL_PtY']
W, H = 540, 960
def cam(path):
    R = {}
    for r in csv.DictReader(open(path)):
        f = int(r['frame']); tx, ty, s, rot = float(r['tx']), float(r['ty']), float(r['scale']), float(r['rot'])
        R[f] = dict(tx=tx, ty=ty, s=s, rot=rot, sp=float(np.sqrt(tx * tx + ty * ty + (50 * (s - 1)) ** 2)))
    return R
def Mof(c):
    # camA convention: frame centre translation tx,ty in % W per frame; scale s and rot about... reconstruct similarity mapping prev->cur
    a = np.radians(c['rot']); s = c['s']; R = s * np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
    cc = np.array([W / 2, H / 2]); d = np.array([c['tx'], c['ty']]) * W / 100
    t = cc + d - R @ cc; return np.hstack([R, t[:, None]])
inv_all = {}; items = []
for vid in IDS:
    m = json.load(open(N2 + vid + '/merged.json')); A = cam(N2 + vid + '/camA.csv'); B = cam(N2 + vid + '/camB.csv')
    nfr = max(A); shots = sorted([(s['start_frame'], s['end_frame']) for s in m['shots']])
    locked = []
    for s, e in shots:
        run = None
        for f in range(s + 1, e + 1):         # speed of frame f = motion from f-1 to f (inside the shot)
            ok = f in A and f in B and A[f]['sp'] < 0.05 and B[f]['sp'] < 0.05
            if ok and run is None: run = [f, f]
            elif ok: run[1] = f
            if (not ok or f == e) and run is not None:
                if run[1] - run[0] + 1 >= 12: locked.append(dict(shot=[s, e], start_f=run[0], end_f=run[1], len_f=run[1] - run[0] + 1))
                run = None
    movingshare = np.mean([max(A[f]['sp'], B[f]['sp']) >= 0.05 for f in A if f > 1])
    inv_all[vid] = dict(n_frames=nfr, moving_share_maxAB=round(float(movingshare), 3), locked=locked, n_locked=len(locked), locked_frames=sum(l['len_f'] for l in locked))
    fr = np.memmap(f'/root/work/scratch_motion/frames/{vid}.gray', np.uint8, 'r', shape=(nfr, H, W))
    chars = {c['label'].split(' ')[0]: c['label'] for c in m['characters']}
    for i, a in enumerate(m['actions']):
        ls, le = a['start_f'], a['end_f']
        sh = next((x for x in shots if x[0] <= ls <= x[1]), None) or next((x for x in shots if x[0] <= le <= x[1]), [1, nfr])
        lk = [l for l in locked if l['start_f'] <= ls and le <= l['end_f']]
        # proposal: accumulate camera-compensated |diff| over [ls-2, le+2] in the shot
        f0, f1 = max(sh[0] + 1, ls - 2), min(sh[1], max(le + 2, ls + 3))
        acc = np.zeros((H, W), np.float32); cum = np.eye(3)
        for f in range(f0, f1 + 1):
            if f not in A: continue
            M = Mof(A[f]); a0 = np.asarray(fr[f - 2]); a1 = np.asarray(fr[f - 1])
            aw = cv2.warpAffine(a0, M, (W, H), borderMode=cv2.BORDER_REPLICATE)
            d = cv2.absdiff(aw, a1).astype(np.float32); d[d < 30] = 0
            # bring back to the coordinates of frame ls (approx: accumulate inverse camera)
            if f > ls: cum = cum @ np.linalg.inv(np.vstack([M, [0, 0, 1]]))
            acc += cv2.warpAffine(d, cum[:2], (W, H)) if f > ls else d
        acc[int(.655 * H):int(.745 * H)] = 0
        sm = cv2.GaussianBlur(acc, (0, 0), 12)
        box = None
        if sm.max() > 0:
            th = (sm > 0.35 * sm.max()).astype(np.uint8)
            n, lab, st, cen = cv2.connectedComponentsWithStats(th)
            if n > 1:
                k = 1 + int(np.argmax([sm[lab == j].sum() for j in range(1, n)]))
                x, y, w, h = st[k, :4]; mg = 0.25
                box = [int(max(0, x - mg * w) * 2), int(max(0, y - mg * h) * 2), int(min(W, x + w + mg * w) * 2), int(min(H, y + h + mg * h) * 2)]
        items.append(dict(key=f'{vid[:2]}_{i:03d}', vid=vid, idx=i, character=a['character'], char_label=chars.get(a['character'].split(' ')[0], ''), cls=a['class'],
                          logged=[ls, le], shot=list(sh), locked=bool(lk), motion_type=a['motion_type'], note=a.get('note', '')[:160], box_prop=box, box_f=max(ls, sh[0]), nfr=nfr))
    print(vid, inv_all[vid]['n_locked'], inv_all[vid]['locked_frames'], len(m['actions']), flush=True)
json.dump(inv_all, open(OUT + 'locked_inventory.json', 'w'), indent=1)
json.dump(items, open('/root/work/scratch_motion/items.json', 'w'), indent=0)
print('items', len(items), 'in locked stretches', sum(i['locked'] for i in items))
