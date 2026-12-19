#!/usr/bin/env python3
"""fx_curves.py OUT.json - frame-by-frame size and opacity curves of flat FX (spark, ring, speed lines, foam/splash, flash).
Per example: the hand-placed seed box (scratch_assets/boxes) carried by the camA camera chain; reference = the window's first
frame warped by the accumulated camera transform; FX pixels = |frame - warped reference| > 25 grey levels inside the box.
size_px = equivalent diameter sqrt(4 area / pi) at 1080 W; cover = FX pixel share of the box; opacity proxy = mean grey change
of the FX pixels / 255 (signed: + brighter). Span: method A start-2 .. end+4; reference = the first frame of that span (rest before the FX)."""
import sys, json, math, numpy as np, cv2
sys.path.insert(0, '/root/work/tools4'); import asset_track as AT
N2 = '/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-2/'
EX = {'spark': [('03_7xS87iActkU', 18), ('03_7xS87iActkU', 41), ('22_i4hYq1oSXTg', 8), ('24_aD73kaL_PtY', 48), ('04_Mz72MuPgnGY', 16), ('24_aD73kaL_PtY', 15)],
      'ring': [('04_Mz72MuPgnGY', 3), ('22_i4hYq1oSXTg', 24), ('24_aD73kaL_PtY', 52), ('04_Mz72MuPgnGY', 13)],
      'speed lines': [('12_0m6G8pDtzNs', 5), ('14_VS1Z_Q-Klt8', 4), ('12_0m6G8pDtzNs', 1), ('04_Mz72MuPgnGY', 59)],
      'foam/splash': [('04_Mz72MuPgnGY', 1), ('04_Mz72MuPgnGY', 58), ('04_Mz72MuPgnGY', 63), ('04_Mz72MuPgnGY', 20), ('24_aD73kaL_PtY', 94)],
      'flash': [('22_i4hYq1oSXTg', 51), ('14_VS1Z_Q-Klt8', 1), ('12_0m6G8pDtzNs', 26), ('14_VS1Z_Q-Klt8', 9), ('12_0m6G8pDtzNs', 6)]}
out = {}
for kind, lst in EX.items():
    out[kind] = []
    for vid, i in lst:
        meta = {m['id']: m for m in json.load(open(f'/root/work/scratch_assets/seeds/{vid}/meta.json'))}[i]
        bx = json.load(open(f'/root/work/scratch_assets/boxes/{vid}.json')).get(str(i))
        if bx is None: continue
        a0, b0 = meta['window']; import os
        RA = json.load(open(f'/root/work/scratch_assets/real/{vid}.json')).get(str(i), {}).get('A', {})
        if 'start_f' not in RA: continue
        a = max(a0, RA['start_f'] - 2); b = min(b0, RA['end_f'] + 4)   # reference = frame before method A's start
        nf = len(os.listdir(f'/root/work/{vid}/f')); cam = AT.load_cam(f'/root/work/{vid}/camA.csv', nf)
        box = np.array([bx[1]*54, bx[2]*96, bx[3]*54, bx[4]*96]); kf = meta['frames'][bx[0]]
        G = {f: cv2.imread(f'/root/work/{vid}/f/f{f:04d}.jpg', 0).astype(np.float32) for f in range(a, b+1)}
        # accumulated camera a -> f, and box position: box fixed in world at kf -> carried to each f
        acc = {a0: np.eye(3)}
        for f in range(a0+1, b0+1): acc[f] = AT.h3(cam[f]) @ acc[f-1]
        to_kf = np.linalg.inv(acc[kf]); to_a = np.linalg.inv(acc[a]); rows = []
        for f in range(a, b+1):
            M = (acc[f] @ to_a)[:2]; ref = cv2.warpAffine(G[a], M, (540, 960), borderMode=cv2.BORDER_REPLICATE)
            Mb = (acc[f] @ to_kf)[:2]; c = Mb[:, :2] @ ((box[:2]+box[2:])/2) + Mb[:, 2]; hw, hh = (box[2]-box[0])/2, (box[3]-box[1])/2
            x0, y0, x1, y1 = int(max(c[0]-hw, 0)), int(max(c[1]-hh, 0)), int(min(c[0]+hw, 540)), int(min(c[1]+hh, 960))
            if x1-x0 < 4 or y1-y0 < 4: rows.append([f, 0, 0, 0]); continue
            d = (G[f]-ref)[y0:y1, x0:x1]; m = np.abs(d) > 25; A = m.sum()*4.0
            rows.append([f, round(math.sqrt(4*A/math.pi), 1), round(float(m.mean()), 4), round(float(d[m].mean()/255) if m.any() else 0.0, 3)])
        out[kind].append(dict(video=vid, id=i, object=meta['object'], window=[a, b], A_start=RA['start_f'], A_end=RA['end_f'], cols=['frame', 'size_px_1080', 'cover', 'opacity_proxy'], rows=rows))
        print(kind, vid, i, len(rows), flush=True)
json.dump(out, open(sys.argv[1], 'w'), indent=1)
