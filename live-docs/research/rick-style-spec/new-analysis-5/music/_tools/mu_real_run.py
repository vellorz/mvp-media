#!/usr/bin/env python3
"""mu_real_run.py STEM(uvr|dm) - mu_measure on each Rick video's non-vocal residual (UVR: /root/work/out/<id>/stems/nonvocal.wav;
htdemucs: /root/work/scratch_audio/demucs/<id>/d_nonvocal.wav) and (uvr pass) mu_beats on the story beats. Outputs /root/work/scratch_music/real/."""
import sys, os, json
sys.path.insert(0, '/root/work/tools5_music'); import mu_measure, mu_beats
O = '/root/work/scratch_music/real/'; os.makedirs(O, exist_ok=True); st = sys.argv[1]
SB = json.load(open('/root/work/scratch_music/storybeats.json'))
for v in SB:
    s = f'/root/work/out/{v}/stems/'; d = f'/root/work/scratch_audio/demucs/{v}/'; nv = s+'nonvocal.wav' if st == 'uvr' else d+'d_nonvocal.wav'
    o = O+f'{v}_{st}.json'
    if not os.path.exists(o):
        r = mu_measure.run(nv); r['file'] = nv; json.dump(r, open(o, 'w'), indent=1, default=str)
    if st == 'uvr' and not os.path.exists(O+f'{v}_beats.json'):
        segs = [(b['t0'], b['t1']) for b in SB[v]['beats']]
        json.dump(mu_beats.three(s+'nonvocal.wav', d+'d_nonvocal.wav', s+'original.wav', s+'vocals.wav', segs), open(O+f'{v}_beats.json', 'w'), indent=1)
    print(v, st, 'done', flush=True)
