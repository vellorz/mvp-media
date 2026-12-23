"""Measure mix-level bands on all Rick mixes. usage: rickbands_mix.py RICK_DIR OUT.json"""
import sys, glob, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from measure import load, loud, side_onsets
rows = {}
for p in sorted(glob.glob(sys.argv[1] + '/*.m4a')):
    y = load(p); dur = y.shape[1] / 48000
    L = loud(y); on = side_onsets(y)
    L['side_onsets_per_min'] = float(len(on) / dur * 60); L['dur'] = dur
    rows[os.path.basename(p)[:2]] = L; print(os.path.basename(p)[:2], {k: round(v, 2) for k, v in L.items()}, flush=True)
keys = list(next(iter(rows.values())).keys())
bands = {k: [float(x) for x in np.percentile([r[k] for r in rows.values()], [5, 10, 50, 90, 95])] + [float(min(r[k] for r in rows.values())), float(max(r[k] for r in rows.values()))] for k in keys}
json.dump(dict(n=len(rows), cols='p5,p10,p50,p90,p95,min,max', bands=bands, per_video=rows), open(sys.argv[2], 'w'), indent=1)
for k, v in bands.items(): print(f'{k:22s}', ' '.join(f'{x:8.2f}' for x in v))
