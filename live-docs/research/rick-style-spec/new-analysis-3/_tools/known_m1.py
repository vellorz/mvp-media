#!/usr/bin/env python3
"""known_m1.py DIR OUT.json - run the EXISTING whole-frame motion-compensated fit (blendfit2.fit_join, unmodified,
imported from /root/work/tools) on the synthetic known-answer clips of synth_dissolves.py, with the same
'recorded' guess (start +-1, len +-2) that blendtemporal gets."""
import sys, os, json
import numpy as np, cv2
sys.path.insert(0, '/root/work/tools')
import blendfit2 as bf

d, out = sys.argv[1], sys.argv[2]
truth = json.load(open(os.path.join(d, 'truth.json')))
res = []
for t in truth:
    if t['guess_len'] <= 3:
        res.append(dict(clip=t['clip'], skipped='len<=3 (blendfit2 only fits dissolves > 3 f)', true_len=t['true_len'])); continue
    fdir = os.path.join(d, t['clip'], 'f')
    bf.load = lambda vid, n, fdir=fdir: cv2.imread(os.path.join(fdir, 'f%04d.jpg' % n)).astype(np.float32) / 255.0
    J = dict(idx=1, start=t['guess_start'], len=t['guess_len'], type='dissolve')
    try:
        r = bf.fit_join('x', J, 0, t['T'] + 1, t['T'])
    except Exception as ex:
        r = dict(auto_start=None, auto_len=None, flag='error', why=str(ex))
    row = dict(clip=t['clip'], true_start=t['true_start'], true_len=t['true_len'], kind=t['kind'],
               auto_start=r.get('auto_start'), auto_len=r.get('auto_len'), flag=r.get('flag'), why=r.get('why'),
               series=r.get('series'))
    print(row['clip'], row['kind'], row['true_start'], row['true_len'], '->', row['auto_start'], row['auto_len'], row['flag'], flush=True)
    res.append(row)
json.dump(res, open(out, 'w'), indent=1)
