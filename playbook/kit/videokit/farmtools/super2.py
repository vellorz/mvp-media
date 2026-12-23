import json,os,sys
from collections import Counter
F='/mnt/project-files/mock-run-2026-12-22/farm/'; q=json.load(open(F+'queue.json')); W={}
for c in q['chunks']:
    o=c['out']
    if o[0]=='S':
        for f in c['frames']: W[(o[-1],f)]=max(W.get((o[-1],f),''),o)
D=[];sz=0
for s in sorted(os.listdir(F+'frames')):
    if s[0]!='S': continue
    for e in os.scandir(F+'frames/'+s):
        if not e.name.endswith('.png'): continue
        f=int(e.name[1:6]); w=W.get((s[-1],f))
        if not w or w<=s: continue
        p=f'{F}frames/{w}/{e.name}'
        if os.path.exists(p) and os.path.getsize(p)>100000: D.append(e.path); sz+=e.stat().st_size
print(len(D),round(sz/1e9,2),'GB',Counter(p.split('/')[-2] for p in D))
if len(sys.argv)>1: [os.remove(p) for p in D]; print('removed')
