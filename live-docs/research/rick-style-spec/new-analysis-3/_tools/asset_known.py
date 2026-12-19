#!/usr/bin/env python3
"""asset_known.py ROOT -> ROOT/known_result.json : runs camA/camB + method A and B on every synthetic clip, scores vs truth under
v4 s6 and v3 s8 tolerances."""
import sys, os, json, subprocess, math, numpy as np, cv2
sys.path.insert(0, '/root/work/tools4'); import asset_track as AT
R = sys.argv[1]; truth = json.load(open(R+'/truth.json' if os.path.exists(R+'/truth.json') else R+'/truth_dry.json')); out = []
ONLY = sys.argv[2].split(',') if len(sys.argv) > 2 else None
def f1080_for(d):
    def g(f):
        p = f'{d}/f1080_{f:04d}.jpg'
        if not os.path.exists(p):
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', d+'/clip.mp4', '-q:v', '3', d+'/f1080_%04d.jpg'])
        return cv2.imread(p, 0)
    return g
for t in truth:
    if ONLY and t['id'] not in ONLY: continue
    d = R+'/'+t['id']
    for k in 'AB':
        if not os.path.exists(f'{d}/cam{k}.csv'):
            subprocess.run(['python3', f'/root/work/tools/cam{k}.py', d+'/clip.mp4', f'{d}/cam{k}.csv'], capture_output=True)
    F = AT.Frames(d+'/f'); rec = dict(id=t['id'], truth=t)
    for k in os.environ.get('METHODS', 'AB'):
        cam = AT.load_cam(f'{d}/cam{"A" if k == "C" else k}.csv', t['n'])
        T = AT.track(k, F, cam, 1, t['n'], t['kf'], t['box540'])
        o = AT.derive(T, AT.make_blur_fn(f1080_for(d)))
        rec[k] = {kk: v for kk, v in o.items()}
    out.append(rec); print(t['id'], {k: {f: rec[k].get(f) for f in ('start_f', 'end_f', 'easing', 'bounces', 'rot_deg_per_f', 'loop_f', 'g_Hps2', 'on_twos', 'blur', 'blur_ratio', 'overshoot', 'class', 'travel_px')} for k in os.environ.get('METHODS', 'AB')},
                          {f: t.get(f) for f in ('start_f', 'end_f', 'easing', 'travel_px', 'rot_deg_per_f', 'loop_f', 'g_Hps2', 'bounces')}, flush=True)
json.dump(out, open(R+('/known_result%s.json' % os.environ.get('SUFFIX', '')) if not ONLY else R+'/known_partial.json', 'w'), indent=1, default=str)
