import json,subprocess,numpy as np,re,collections
exec(open('td.py').read().split('def sents')[0])  # TIME
J=json.load(open('/mnt/project-files/modern-vista-social/handoff/2026-11-29_sunday-run/wed-reykjavik/audio/vo_final.words.json'))
ws=[(s,w) for w,s,e in J]
b=subprocess.run(['ffmpeg','-v','error','-i','/root/gap/ours/rvk4c.mp4','-vf','fps=30,scale=90:160,format=gray','-f','rawvideo','-'],capture_output=True).stdout
A=np.frombuffer(b,np.uint8).reshape(-1,160,90).astype(float)
res=[]
for i in range(1,len(ws)):
    if not re.search(r'[.?!]["”]?$',ws[i-1][1]): continue
    w=re.sub(r'\W','',ws[i][1]).lower(); nxt=' '.join(x[1] for x in ws[i:i+3]).lower()
    if w=='but': g='contrast'
    elif w=='so': g='consequence'
    elif w in TIME or (w in('the','that','one','a') and any(t in nxt for t in TIME)): g='time'
    else: continue
    f0=int((ws[i][0]-0.5)*30); a=A[max(0,f0):f0+45]
    if len(a)<40: continue
    d1=np.abs(np.diff(a,axis=0)).mean((1,2)); d8=np.array([np.abs(a[k+8]-a[k]).mean() for k in range(len(a)-8)])
    dev='none'; off=None; hc=np.where(d1>22)[0]
    if len(hc): dev='cut'; off=int(hc[0])+1-15
    else:
        dz=np.where(d8>28)[0]
        if len(dz): dev='dissolve'; off=int(dz[0])+4-15
        elif d1.mean()>2.5: dev='move'
    res.append((round(ws[i][0],2),g,dev,off,nxt))
for r in res: print(r)
C=collections.defaultdict(collections.Counter)
for t,g,dev,off,txt in res: C[g][dev]+=1
for g in C: print(g,dict(C[g]))
