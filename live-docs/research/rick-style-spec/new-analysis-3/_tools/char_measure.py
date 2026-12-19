#!/usr/bin/env python3
"""char_measure.py - run Method A (charA) and Method A2 (charA2) on every selected frame (frame1, frame2).
Output: /root/work/scratch_characters/measure_AA2.json"""
import sys, json, traceback
sys.path.insert(0, '/root/work/tools4')
import numpy as np, cv2
import chartools as ct, charA, charA2

SCR = '/root/work/scratch_characters/'


def clean(d):
    out = {}
    for k, v in d.items():
        if isinstance(v, (np.floating,)):
            v = float(v)
        elif isinstance(v, (np.integer,)):
            v = int(v)
        elif isinstance(v, (np.bool_,)):
            v = bool(v)
        elif isinstance(v, np.ndarray):
            continue
        elif isinstance(v, list):
            v = [float(x) if isinstance(x, (np.floating, np.integer)) else x for x in v]
        out[k] = v
    return out


if __name__ != "__main__":
    pass
S = json.load(open(SCR + "selected_frames.json"))["items"]
res = []
for r in S:
    rec = dict(video=r['video'], id=r['id'], status=r['status'], frames=[])
    if 'frame1' not in r:
        res.append(rec); continue
    for key in ('frame1', 'frame2'):
        f = r.get(key)
        if not f:
            continue
        img = cv2.imread(ct.FCACHE + '/%s/f%04d.png' % (r['video'], f['frame']))
        box = f['box_full']
        hd = dict(x0=box[0], y0=box[1], x1=box[2], y1=box[3])
        cap = ct.caption_mask(img, [hd])
        fr = dict(which=key, frame=f['frame'], box=box, body_fails=f['fails'])
        for name, mod in (('A', charA), ('A2', charA2)):
            try:
                fr[name] = clean(mod.measure(img, box, cap))
            except Exception as e:
                fr[name] = dict(status='error', err=repr(e)[:200])
        rec['frames'].append(fr)
    res.append(rec)
    print(r['video'][:2], r['id'], [(fr['frame'], fr['A'].get('H_px'), fr['A2'].get('H_px')) for fr in rec['frames']], flush=True)
json.dump(res, open(SCR + 'measure_AA2.json', 'w'), indent=1)
print('done')
