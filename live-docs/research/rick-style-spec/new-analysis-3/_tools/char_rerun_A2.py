#!/usr/bin/env python3
"""re-run Method A2 only (after amendment M1: bridging limited to the detected head box) on both result files"""
import sys, json
sys.path.insert(0, '/root/work/tools4')
import cv2, numpy as np
import chartools as ct, charA2


def clean(d):
    out = {}
    for k, v in d.items():
        if isinstance(v, np.floating): v = float(v)
        elif isinstance(v, np.integer): v = int(v)
        elif isinstance(v, np.bool_): v = bool(v)
        elif isinstance(v, np.ndarray): continue
        elif isinstance(v, list): v = [float(x) if isinstance(x, (np.floating, np.integer)) else x for x in v]
        out[k] = v
    return out
SCR = '/root/work/scratch_characters/'
M = json.load(open(SCR + 'measure_AA2.json'))
for r in M:
    for fr in r['frames']:
        img = cv2.imread(ct.FCACHE + '/%s/f%04d.png' % (r['video'], fr['frame']))
        b = fr['box']; cap = ct.caption_mask(img, [dict(x0=b[0], y0=b[1], x1=b[2], y1=b[3])])
        try:
            fr['A2'] = clean(charA2.measure(img, b, cap))
        except Exception as e:
            fr['A2'] = dict(status='error', err=repr(e)[:200])
json.dump(M, open(SCR + 'measure_AA2.json', 'w'), indent=1)
print('sel done', flush=True)
MF = json.load(open(SCR + 'measure_mf.json'))
for r in MF:
    if r.get('status') != 'ok':
        continue
    img = cv2.imread(ct.FCACHE + '/%s/f%04d.png' % (r['video'], r['measure_frame']))
    b = r['box']; cap = ct.caption_mask(img, [dict(x0=b[0], y0=b[1], x1=b[2], y1=b[3])])
    try:
        r['A2'] = clean(charA2.measure(img, b, cap))
    except Exception as e:
        r['A2'] = dict(status='error', err=repr(e)[:200])
json.dump(MF, open(SCR + 'measure_mf.json', 'w'), indent=1)
print('done')
