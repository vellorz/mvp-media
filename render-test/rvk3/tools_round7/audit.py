import sys, json; sys.path.insert(0,'/root/cc/src'); import os; os.chdir('/root/cc/src')
import cast
T=json.load(open('rick_face_traces.json'))
def info(p):
    xs=[q[0] for q in p['pts']]; ys=[q[1] for q in p['pts']]
    return sum(xs)/len(xs), sum(ys)/len(ys), max(xs)-min(xs), max(ys)-min(ys), min(ys)
res={}
for k,t in T.items():
    eyes,ey,mouth=cast._classify(t)
    ex=sorted(e[1] for e in eyes); mx=sum(ex)/len(ex) if ex else 512
    etop=min((e[2]-e[4]/2 for e in eyes),default=ey-40)
    br={'L':[], 'R':[]}
    eid=[id(e[0]) for e in eyes]; mid=[id(m) for m in mouth]
    for i,p in enumerate(t['polys']):
        if id(p) in eid or id(p) in mid or p['fill']!='K': continue
        cx,cy,w,h,y0=info(p)
        if ey-230<cy<ey-15 and w>30 and w>1.3*h and abs(cx-mx)<260:
            br['L' if cx<mx else 'R'].append(i)
    res[k]={'eyes':ex,'ey':round(ey),'mx':round(mx),'L':br['L'],'R':br['R']}
json.dump(res,open('/root/cc/brows/audit.json','w'))
for k,v in res.items():
    flag='' if v['L'] and v['R'] else ('MISSING '+('L' if not v['L'] else '')+('R' if not v['R'] else ''))
    print(f"{k:16s} eyes={len(v['eyes'])} L={v['L']} R={v['R']} {flag}")
