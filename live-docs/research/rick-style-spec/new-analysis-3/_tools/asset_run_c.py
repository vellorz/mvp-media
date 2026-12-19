#!/usr/bin/env python3
"""asset_run_c.py VID - method C (A's appearance tracker with LOCAL ring-background camera compensation, camA fallback) on every
logged asset; adds key 'C' to /root/work/scratch_assets/real/<VID>_C.json"""
import sys, os, json, time, traceback, cv2
sys.path.insert(0, '/root/work/tools4'); import asset_track as AT
vid = sys.argv[1]; out = f'/root/work/scratch_assets/real/{vid}_C.json'
N2 = '/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-2/'
items = json.load(open(N2+vid+'/blind_items_for_B.json'))['assets']; nf = len(os.listdir(f'/root/work/{vid}/f'))
meta = {m['id']: m for m in json.load(open(f'/root/work/scratch_assets/seeds/{vid}/meta.json'))}
boxes = json.load(open(f'/root/work/scratch_assets/boxes/{vid}.json'))
F = AT.Frames(f'/root/work/{vid}/f'); camA = AT.load_cam(f'/root/work/{vid}/camA.csv', nf)
f1080 = lambda f: cv2.imread(f'/root/work/{vid}/frames-1080/f{f:04d}.jpg', cv2.IMREAD_GRAYSCALE)
res = json.load(open(out)) if os.path.exists(out) else {}
for it in items:
    k = str(it['id'])
    if k in res: continue
    m = meta[it['id']]; bx = boxes.get(k)
    if bx is None: res[k] = dict(C=dict(fail='no seed box')); continue
    kf = m['frames'][bx[0]]; box = [bx[1]*54, bx[2]*96, bx[3]*54, bx[4]*96]; t0 = time.time()
    try:
        T = AT.track('C', F, camA, m['window'][0], m['window'][1], kf, box); o = AT.derive(T, AT.make_blur_fn(f1080))
        o['track'] = dict(frames=[int(x) for x in T['frames']], X=[[round(float(a), 1), round(float(b), 1)] for a, b in T['X']], TH=[round(float(x), 2) for x in T['TH']])
    except Exception as e: o = dict(fail=repr(e)[:300])
    o['sec'] = round(time.time()-t0, 1); res[k] = dict(C=o); json.dump(res, open(out, 'w'))
    print(vid, k, {f: o.get(f) for f in ('start_f', 'end_f', 'easing', 'sec', 'fail')}, flush=True)
json.dump(res, open(out, 'w')); print('DONE', vid)
