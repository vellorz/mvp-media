#!/usr/bin/env python3
"""mu_clean_diag.py - diagnostic: mu_measure on each known clip's music_clean.wav (no voice, no chain, no separator), to tell method failure from voice/separator damage."""
import sys, os, json
sys.path.insert(0, '/root/work/tools5_music'); import mu_measure
R = '/root/work/scratch_music/known/'
for i in sorted(d for d in os.listdir(R) if d.startswith('k')):
    o = R+i+'/m_clean.json'
    if os.path.exists(o): continue
    json.dump(mu_measure.run(R+i+'/music_clean.wav'), open(o, 'w'), indent=1, default=str); print(i, 'clean done', flush=True)
