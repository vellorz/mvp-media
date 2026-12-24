#!/usr/bin/env python3
"""joinframes.py parts.json OUT ALL=FOLDER [PART=FOLDER ...]
Collects the frames of a film for joinv.py: links to fNNNNN.png or .jpg in OUT (emptied of old links first).
Every scene comes whole from ONE folder, PC or cloud, never mixed (random colours differ between the two). ALL = folder of every scene not named.
Last line JOINFRAMES OK n frames / JOINFRAMES FAIL n; exit 0 only for OK."""
import json, os, struct, sys
if len(sys.argv) < 4 or not all('=' in a for a in sys.argv[3:]): print(__doc__); sys.exit(2)
P = json.load(open(sys.argv[1])); out = sys.argv[2]; A = dict(a.split('=', 1) for a in sys.argv[3:]); os.makedirs(out, exist_ok=True); bad = n = 0; sizes = {}
def size(p):
    b = open(p, 'rb').read(400000)
    if b[:4] == b'\x89PNG': return struct.unpack('>II', b[16:24])
    i = 2
    while b[:2] == b'\xff\xd8' and i + 9 < len(b) and b[i] == 255:
        if b[i + 1] in (0xC0, 0xC1, 0xC2): h, w = struct.unpack('>HH', b[i + 5:i + 9]); return w, h
        i += 2 + struct.unpack('>H', b[i + 2:i + 4])[0]
for x in os.listdir(out):
    if os.path.islink(os.path.join(out, x)): os.remove(os.path.join(out, x))
    else: sys.exit(f'JOINFRAMES FAIL 1: {out} holds real files, take an empty folder')
for x in set(A) - set(P) - {'ALL'}: print('  no such scene', x); bad += 1
for s, (a, b, *_) in P.items():
    d = A.get(s, A.get('ALL')); fr = {}
    for f in range(a, b):
        fr[f] = next((p for p in (os.path.join(d or '', f'f{f:05d}.{e}') for e in ('png', 'jpg')) if d and os.path.isfile(p) and os.path.getsize(p) > 0), None)
    miss = [f for f, p in fr.items() if not p]; kinds = {p[-3:] for p in fr.values() if p}
    if miss: print(f'  {s}: {len(miss)} frames missing in {d}, first {miss[0]}'); bad += 1; continue
    if len(kinds) > 1: print(f'  {s}: PC and cloud frames mixed in {d}'); bad += 1; continue
    sizes.setdefault(size(fr[a]), []).append(s)
    for f, p in fr.items(): os.symlink(os.path.abspath(p), os.path.join(out, os.path.basename(p))); n += 1
if len(sizes) > 1 or None in sizes: print('  scenes of different size:', {str(k): v[:4] for k, v in sizes.items()}); bad += 1
print(f'JOINFRAMES FAIL {bad}' if bad else f'JOINFRAMES OK {n} frames'); sys.exit(bool(bad))
