"""G51 (owner 22:17Z Dec 6: "one has ... 3 eyes"): clean contaminated Rick face traces in rick_face_traces.json.
Usage: python3 facefix.py path/to/rick_face_traces.json   (writes a .bak_g51 copy first, then fixes in place)
Found by drawing all 60 traces (gap-audit G51): angry_squint's left eye was a long slanted zig-zag chain (hat/edge merged
into the trace) that reads as 2 extra eyes; squint's left eye a blob; stray marks/hat arcs on happy, open_smile, shock,
wink_grin, side_eye, whistle. Fix = drop the bad polygons; where an eye is lost, mirror Rick's other traced eye of the
same face across the brow centre (Rick draws both eyes the same shape on squints)."""
import json, sys, shutil
import numpy as np
DROP = {'angry_squint': [1, 3, 4, 5, 6], 'squint': [1, 6, 3, 4], 'happy': [5, 6], 'open_smile': [5, 8], 'shock': [5],
        'wink_grin': [4, 11, 14], 'side_eye': [1, 6, 2, 5], 'whistle': [4]}
MIRROR = {'angry_squint': (8, (9, 10)), 'squint': (2, (8, 9)), 'side_eye': (3, (8, 9))}   # face: (eye poly to mirror, (left brow, right brow) for the centre line)
def fix(d):
    log = []
    for k, idx in DROP.items():
        P = d[k]['polys']; keep = [p for i, p in enumerate(P) if i not in idx]
        if k in MIRROR:
            e, (bl, br) = MIRROR[k]; xs = [q[0] for q in P[bl]['pts']] + [q[0] for q in P[br]['pts']]; cx = (min(xs) + max(xs)) / 2
            keep.append(dict(P[e], pts=[[2 * cx - q[0], q[1]] for q in P[e]['pts']]))
        d[k]['polys'] = keep; d[k]['g51'] = 'cleaned'; log.append((k, len(P), len(keep)))
    return log
if __name__ == '__main__':
    p = sys.argv[1]; d = json.load(open(p))
    if any(v.get('g51') for v in d.values() if isinstance(v, dict)): print('FACEFIX already applied'); sys.exit(0)
    shutil.copy(p, p + '.bak_g51'); log = fix(d); json.dump(d, open(p, 'w')); print('FACEFIX', log)
