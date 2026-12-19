#!/usr/bin/env python3
"""char_measure_mf.py - Method A and A2 at the FIRST MEASURER'S measure_frame (the comparable frame for the
first and second vision measurers). Head = the detected head disc closest to the identity chosen by
char_select.py (same cost: width vs H hint, centre vs second-measurer x range). Output measure_mf.json"""
import sys, json
sys.path.insert(0, '/root/work/tools4')
import numpy as np, cv2
import chartools as ct, charA, charA2


def clean(d):
    out = {}
    for k, v in d.items():
        if isinstance(v, np.floating):
            v = float(v)
        elif isinstance(v, np.integer):
            v = int(v)
        elif isinstance(v, np.bool_):
            v = bool(v)
        elif isinstance(v, np.ndarray):
            continue
        elif isinstance(v, list):
            v = [float(x) if isinstance(x, (np.floating, np.integer)) else x for x in v]
        out[k] = v
    return out
SCR = '/root/work/scratch_characters/'
S = json.load(open(SCR + 'selected_frames.json'))['items']
for v in ct.VIDS:
    ct.extract_frames(v, [r['measure_frame'] for r in S if r['video'] == v and r.get('measure_frame')])
out = []
for r in S:
    rec = dict(video=r['video'], id=r['id'], measure_frame=r.get('measure_frame'))
    idt = r.get('identity')
    if not idt or not r.get('measure_frame'):
        rec['status'] = 'no identity'; out.append(rec); continue
    img = cv2.imread(ct.FCACHE + '/%s/f%04d.png' % (r['video'], r['measure_frame']))
    small = cv2.resize(img, (540, 960), interpolation=cv2.INTER_AREA)
    hs = ct.detect_heads(small)
    if not hs:
        rec['status'] = 'no head at measure_frame'; out.append(rec); continue
    h = min(hs, key=lambda h: abs(h['w'] - idt['w_half']) / max(1, idt['w_half']) + abs(h['cx'] - idt['cx_half']) / 100.0)
    if abs(h['w'] - idt['w_half']) > 0.35 * idt['w_half'] or abs(h['cx'] - idt['cx_half']) > max(30, 0.6 * idt['w_half']):
        rec['status'] = 'identity head not found at measure_frame'; out.append(rec); continue
    box = [2 * h['x0'], 2 * h['y0'], 2 * h['x1'], 2 * h['y1']]
    cap = ct.caption_mask(img, [dict(x0=box[0], y0=box[1], x1=box[2], y1=box[3])])
    rec.update(status='ok', box=box, identity_ok=idt.get('ok'))
    for name, mod in (('A', charA), ('A2', charA2)):
        try:
            rec[name] = clean(mod.measure(img, box, cap))
        except Exception as e:
            rec[name] = dict(status='error', err=repr(e)[:200])
    out.append(rec)
    print(r['video'][:2], r['id'], rec['A'].get('H_px'), rec['A2'].get('H_px'), r.get('H1'), flush=True)
json.dump(out, open(SCR + 'measure_mf.json', 'w'), indent=1)
print('done')
