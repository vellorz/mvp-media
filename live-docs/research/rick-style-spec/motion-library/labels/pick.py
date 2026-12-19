import json,sys,glob
out={}
for fn in sorted(glob.glob('det_*.json')):
    v=fn[4:-5]; R=json.load(open(fn))
    cand=[r for r in R if r['glob']<1.5 and r['top']>18 and 1<=r['n']<=30]
    # cluster
    ev=[]
    for r in cand:
        if ev and r['f']-ev[-1][-1]['f']<=6: ev[-1].append(r)
        else: ev.append([r])
    ev=[e for e in ev if len(e)>=2]   # motion over >=2 frames (not a single flash)
    ev.sort(key=lambda e:-max(r['top'] for r in e)*len(e)**.5)
    chosen=[]
    for e in ev:
        f=e[0]['f']
        if all(abs(f-c['f'])>=40 for c in chosen):
            xs=[r['bb'][0] for r in e]+[r['bb'][2] for r in e]; ys=[r['bb'][1] for r in e]+[r['bb'][3] for r in e]
            chosen.append(dict(f=f,last=e[-1]['f'],bb=[min(xs),min(ys),max(xs),max(ys)],score=round(max(r['top'] for r in e),1)))
        if len(chosen)>=14: break
    out[v]=sorted(chosen,key=lambda c:c['f']); print(v,len(ev),len(chosen))
json.dump(out,open('events.json','w'),indent=0)
