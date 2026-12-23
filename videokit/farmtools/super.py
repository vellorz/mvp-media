import json,os,sys
F='/mnt/project-files/mock-run-2026-12-22/farm/'; q=json.load(open(F+'queue.json')); L={}
for c in q['chunks']:
    o=c['out']
    if o[0]=='S':
        for f in c['frames']: L.setdefault((o[-1],f),set()).add(o)
S=[]; 
for (k,f),os_ in L.items():
    w=sorted(os_)[-1]; W=f'{F}frames/{w}/f{f:05d}.png'
    if not (os.path.exists(W) and os.path.getsize(W)>100000): continue
    for o in os_-{w}:
        p=f'{F}frames/{o}/f{f:05d}.png'
        if os.path.exists(p): S.append(p)
sz=sum(os.path.getsize(p) for p in S); from collections import Counter
print(len(S),round(sz/1e9,2),'GB',Counter(p.split('/')[-2] for p in S))
if len(sys.argv)>1: [os.remove(p) for p in S]; print('removed')
