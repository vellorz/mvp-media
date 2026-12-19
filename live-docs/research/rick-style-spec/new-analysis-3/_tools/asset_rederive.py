#!/usr/bin/env python3
"""asset_rederive.py VID IN.json OUT.json - re-runs the shared field derivation (asset_track.derive, current version) on the
tracks stored by asset_run.py, so derivation amendments made on known answers apply without re-tracking."""
import sys, json, numpy as np, cv2
sys.path.insert(0, '/root/work/tools4'); import asset_track as AT
vid, src, dst = sys.argv[1:4]; R = json.load(open(src)); F = AT.Frames(f'/root/work/{vid}/f')
f1080 = lambda f: cv2.imread(f'/root/work/{vid}/frames-1080/f{f:04d}.jpg', cv2.IMREAD_GRAYSCALE)
for k, r in R.items():
    for m in 'AB':
        o = r.get(m)
        if not o or 'track' not in o: continue
        t = o['track']; box = r['box540']; n = len(t['frames'])
        T = dict(frames=np.array(t['frames']), X=np.array(t['X'], float), LS=np.array(t['LS'], float), TH=np.array(t['TH'], float),
                 c=np.array(t['c'], float), a=np.array(t['a'], float), hw=(box[2]-box[0]), hh=(box[3]-box[1]), F=F, method=m,
                 S=np.exp(np.array(t['LS'], float)), THi=np.array(t['TH'], float), kf=r['kf'], box=box)
        try:
            new = AT.derive(T, AT.make_blur_fn(f1080)); new['track'] = t; new['sec'] = o.get('sec'); r[m] = new
        except Exception as e:
            r[m] = dict(fail='rederive: '+repr(e)[:200], track=t)
json.dump(R, open(dst, 'w')); print('rederived', vid, len(R))
