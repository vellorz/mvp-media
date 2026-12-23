import json,os
F='/mnt/project-files/mock-run-2026-12-22/farm/'; q=json.load(open(F+'queue.json')); W={}
for c in q['chunks']:
    for f in c['frames']: k=(c['out'][-1],f); W[k]=max(W.get(k,''),c['out'])
n0=len(q['chunks']); C=[]
for c in q['chunks']:
    fr=[f for f in c['frames'] if W[(c['out'][-1],f)]==c['out']]
    if fr: c['frames']=fr; C.append(c)
q['chunks']=C; json.dump(q,open(F+'queue.json.tmp','w')); os.replace(F+'queue.json.tmp',F+'queue.json')
print(n0,len(C),sum(not os.path.exists(F+f"frames/{c['out']}/f{f:05d}.png") for c in C for f in c['frames']))
