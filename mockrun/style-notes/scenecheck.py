"""scenecheck.py scenes7.json [ours.json]  - scene pacing against Rick (7 videos).
ours.json: {"name": {"frames": N, "starts": [0, ...]}}; one scene = one place in continuous time, 30 fps.
FAIL only outside Rick's min..max (10 % margin), WARN outside his p10..p90 (same rule as the other gates)."""
import json,sys,numpy as np
R=json.load(open(sys.argv[1]))
def m(n,s):
    L=np.diff(list(s)+[n])/30
    return {'scenes per min':len(s)/n*1800,'first scene s':L[0],'median scene s':float(np.median(L)),'longest scene s':L.max(),'shortest scene s':L.min()}
K={v:m(R['frames'][v],s) for v,s in R['scene_starts'].items()}
B={k:np.array([K[v][k] for v in K]) for k in next(iter(K.values()))}
def check(name,x):
    bad=0
    for k,v in x.items():
        b=B[k];lo,hi=b.min()*.9,b.max()*1.1
        t='FAIL' if v<lo or v>hi else 'WARN' if v<np.percentile(b,10) or v>np.percentile(b,90) else 'ok'
        bad+=t=='FAIL';print(f'{name:14s} {k:17s} {v:5.1f}  {t:4s} Rick {b.min():.1f} / {np.median(b):.1f} / {b.max():.1f}')
    return bad
if len(sys.argv)<3:
    print('Rick passes %d/%d'%(sum(check(v,x)==0 for v,x in K.items()),len(K)))
else:
    O=json.load(open(sys.argv[2]))
    sys.exit(1 if sum(check(n,m(o['frames'],o['starts'])) for n,o in O.items()) else 0)
