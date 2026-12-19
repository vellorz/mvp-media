#!/usr/bin/env python3
"""asset_run.py VID OUT.json - methods A and B on every logged asset of VID (window from blind_items_for_B.json clipped to
the shot, hand-placed seed box from /root/work/scratch_assets/boxes/VID.json on the seed-sheet panel frame)."""
import sys, os, json, csv, time, traceback, cv2
sys.path.insert(0, '/root/work/tools4'); import asset_track as AT
vid, out = sys.argv[1], sys.argv[2]
N2 = '/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-2/'
items = json.load(open(N2+vid+'/blind_items_for_B.json'))['assets']; nf = len(os.listdir(f'/root/work/{vid}/f'))
meta = {m['id']: m for m in json.load(open(f'/root/work/scratch_assets/seeds/{vid}/meta.json'))}
boxes = json.load(open(f'/root/work/scratch_assets/boxes/{vid}.json'))
F = AT.Frames(f'/root/work/{vid}/f'); camA = AT.load_cam(f'/root/work/{vid}/camA.csv', nf); camB = AT.load_cam(f'/root/work/{vid}/camB.csv', nf)
f1080 = lambda f: cv2.imread(f'/root/work/{vid}/frames-1080/f{f:04d}.jpg', cv2.IMREAD_GRAYSCALE)
res = json.load(open(out)) if os.path.exists(out) else {}
for it in items:
    k = str(it['id'])
    if k in res: continue
    m = meta[it['id']]; bx = boxes.get(k); r = dict(id=it['id'], object=it['object'], window=m['window'])
    if bx is None: r['fail'] = 'no seed box (object not found on the seed sheet)'; res[k] = r; continue
    kf = m['frames'][bx[0]]; box = [bx[1]*54, bx[2]*96, bx[3]*54, bx[4]*96]; r.update(kf=kf, box540=box)
    for meth, cam in (('A', camA), ('B', camB)):
        t0 = time.time()
        try:
            T = AT.track(meth, F, cam, m['window'][0], m['window'][1], kf, box)
            o = AT.derive(T, AT.make_blur_fn(f1080))
            o['track'] = dict(frames=[int(x) for x in T['frames']], X=[[round(float(a), 1), round(float(b), 1)] for a, b in T['X']],
                              LS=[round(float(x), 4) for x in T['LS']], TH=[round(float(x), 2) for x in T['TH']],
                              c=[[round(float(a), 1), round(float(b), 1)] for a, b in T['c']], a=[round(float(x), 2) for x in T['a']])
        except Exception as e:
            o = dict(fail=repr(e)[:300], tb=traceback.format_exc()[-600:])
        o['sec'] = round(time.time()-t0, 1); r[meth] = o
    res[k] = r; json.dump(res, open(out, 'w'))
    print(vid, k, {mm: {f: r[mm].get(f) for f in ('start_f', 'end_f', 'easing', 'class', 'sec', 'fail')} for mm in 'AB'}, flush=True)
json.dump(res, open(out, 'w')); print('DONE', vid)
