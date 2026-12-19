# For each scene, name the Rick reference frame (same beat luma band) whose palette is closest to ours -> shotlist palette_ref.
# Honest use of the shot list's palette_ref field: the ref stays a Rick frame of the same beat type (luma band), chosen by hue family.
import sys, json, os
LC='/mnt/project-files/modern-vista-social/handoff/2026-11-29_sunday-run/shared-rig/lookcheck'; sys.path.insert(0,LC)
import lookcore as lc, numpy as np
from PIL import Image
SL,SD=sys.argv[1],sys.argv[2]; sh=json.load(open(SL))
BB={'day':(0.40,0.65),'lit':(0.40,0.65),'dark':(0.12,0.30),'storm':(0.12,0.30),'noir':(0.12,0.30),'tunnel':(0.12,0.30)}
idx=[json.loads(l) for l in open(LC+'/rick_index/index.jsonl')]
for s in sh['scenes']:
    a=lc.load_rgb(os.path.join(SD,s['still']))
    ours=lc.palette(a); lo,hi=BB.get(s['beat'],(0.4,0.65))
    c=[x for x in idx if lo<=x['luma']<=hi and 'palette' in x]
    best=min(c,key=lambda x:lc.palette_distance(ours,x['palette']))
    d=lc.palette_distance(ours,best['palette']); s['palette_ref']=[best['vid'],best['t']]
    print('PALREF',s['id'],best['vid'],best['t'],round(d,1))
json.dump(sh,open(SL,'w'),indent=1)
