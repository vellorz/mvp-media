#!/usr/bin/env python3
"""mu_known_run.py STEM(uvr|dm) [ids...] - runs mu_measure + mu_beats on every known-answer clip whose separation is done."""
import sys, os, json
sys.path.insert(0, '/root/work/tools5_music'); import mu_measure, mu_beats
R = '/root/work/scratch_music/known/'; st = sys.argv[1]; ids = sys.argv[2:] or sorted(d for d in os.listdir(R) if d.startswith('k'))
for i in ids:
    d = R+i+'/'; nv = d+('uvr/nonvocal.wav' if st == 'uvr' else 'dm/d_nonvocal.wav'); o = d+f'm_{st}.json'
    if not os.path.exists(nv) or os.path.exists(o): continue
    r = mu_measure.run(nv); json.dump(r, open(o, 'w'), indent=1, default=str)
    if st == 'uvr' and os.path.exists(d+'dm/d_nonvocal.wav'):
        t = json.load(open(d+'truth.json')); segs = [(s['t0'], s['t1']) for s in t['sections']]
        json.dump(mu_beats.three(d+'uvr/nonvocal.wav', d+'dm/d_nonvocal.wav', d+'uvr/original.wav', d+'uvr/vocals.wav', segs), open(d+'beats.json', 'w'), indent=1)
    print(i, st, 'done', flush=True)
