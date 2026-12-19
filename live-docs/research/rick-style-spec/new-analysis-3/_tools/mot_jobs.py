#!/usr/bin/env python3
"""mot_jobs.py - merge reviewed boxes (tenths of frame W/H at the item's box_f, written by viewing review sheets) into job files per video.
Writes new-analysis-3/motion/boxes_reviewed.json and /root/work/scratch_motion/jobs_<vid>.json"""
import json, glob
S = '/root/work/scratch_motion/'; OUT = '/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-3/motion/'
items = json.load(open(S + 'items.json')); B = {}
for f in sorted(glob.glob(S + 'boxes/b*.txt')):
    for line in open(f):
        if line.strip():
            k, v = line.split(); B[k] = [float(x) for x in v.split(',')]
assert len(B) == len(items), (len(B), len(items))
rev = {}; per = {}
for it in items:
    t = B[it['key']]; box = [int(t[0] * 108), int(t[1] * 192), int(t[2] * 108), int(t[3] * 192)]
    rev[it['key']] = dict(box_tenths=t, box_px1080=box, box_f=it['box_f'], character=it['character'], cls=it['cls'], logged=it['logged'])
    j = dict(key=it['key'], frames=f"{S}frames/{it['vid']}.gray", nfr=it['nfr'], box=box, box_f=it['box_f'], shot=it['shot'], logged=it['logged'],
             logged_type=it['motion_type'], cls=it['cls'], locked=it['locked'])
    per.setdefault(it['vid'], []).append(j)
json.dump(dict(note='boxes given by the motion agent from review sheets (frame at logged start and end, 10 % grid), tenths of frame width/height at box_f; px at 1080x1920', boxes=rev), open(OUT + 'boxes_reviewed.json', 'w'), indent=0)
for v, js in per.items(): json.dump(js, open(f'{S}jobs_{v}.json', 'w'))
print({v: len(js) for v, js in per.items()})
