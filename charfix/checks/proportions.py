"""Body proportions in head widths vs rule 336 (Rick build: torso 0.95-1.05, legs 1.20-1.30, total 3.2-3.35, torso width
0.6-0.85, limb 5.5-6.5 % HW). usage: python3 checks/proportions.py BODYDIR[,BODYDIR..] [OUT.json]"""
import sys, os, glob, json, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import seat, turnaround as T
dirs = sys.argv[1].split(',')
HW = seat.DISC_W_PX * T.HEAD_RATIO          # head width in body-card px
rows = []
for d in dirs:
    for p in sorted(glob.glob(os.path.join(d, '*_btop.png'))):
        k = os.path.basename(p)[:-9]
        t = np.array(Image.open(p))[..., 3] > 128
        lg = np.array(Image.open(os.path.join(d, k + '_blegs.png')))[..., 3] > 128
        ys = np.nonzero(t.any(1))[0]; t0, t1 = ys.min(), ys.max()
        tw = t.sum(1).max()
        ly = np.nonzero(lg.any(1))[0]; l1 = ly.max()
        # leg stroke width: median run width of one leg in the middle of the leg
        ym = (t1 + l1) // 2; r = lg[ym]; xs = np.nonzero(r)[0]
        runs = np.split(xs, np.nonzero(np.diff(xs) > 1)[0] + 1); lw = np.median([len(x) for x in runs]) if len(xs) else 0
        torso = (t1 - t0) / HW; legs = (l1 - t1) / HW
        total = 1 + torso + legs - 0.078 * 0 
        rows.append(dict(kind=k, torso=round(torso, 3), legs=round(legs, 3), total_hw=round(1 + torso + legs, 3),
                         torso_w=round(tw / HW, 3), limb_w_pct=round(100 * lw / HW, 1)))
for r in rows: print(r)
a = lambda key: np.median([r[key] for r in rows])
print('MEDIAN torso %.3f legs %.3f total %.3f torso_w %.3f limb %.1f%%' % (a('torso'), a('legs'), a('total_hw'), a('torso_w'), a('limb_w_pct')))
if len(sys.argv) > 2: json.dump(rows, open(sys.argv[2], 'w'), indent=1, default=float)
