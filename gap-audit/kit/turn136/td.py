import json,glob,subprocess,numpy as np,re,collections,random
TIME=('then','later','eventually','soon','now','next','night','morning','day','after','years','weeks','months','meanwhile','finally')
def sents(v):
    j=json.load(open(glob.glob(f'/root/gap/rick/{v}_*.json3')[0])); ws=[]
    for e in j.get('events',[]):
        for s in e.get('segs',[]) or []:
            w=s.get('utf8','').strip()
            if w: ws.append(((e.get('tStartMs',0)+s.get('tOffsetMs',0))/1000,w))
    out=[]
    for i in range(1,len(ws)):
        if re.search(r'[.?!]["”]?$',ws[i-1][1]):
            w=re.sub(r'\W','',ws[i][1]).lower(); nxt=' '.join(x[1] for x in ws[i:i+3]).lower()
            if w=='but': g='contrast'
            elif w in('so',): g='consequence'
            elif w in TIME or (w in('the','that','one','a') and any(t in nxt for t in TIME)): g='time'
            else: continue
            out.append((ws[i][0],g,' '.join(x[1] for x in ws[i:i+3])))
    return out
def frames(v,t0,dur):
    f=glob.glob(f'/root/gap/rick/{v}_*.mp4')[0]
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(max(0,t0)),'-i',f,'-frames:v',str(int(dur*30)),'-vf','fps=30,scale=90:160,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(b,np.uint8).reshape(-1,160,90).astype(float)
res=[]
vids=sorted({p.split('/')[-1][:2] for p in glob.glob('/root/gap/rick/*.mp4')})
for v in vids:
    for t,g,txt in sents(v):
        a=frames(v,t-0.5,1.5)
        if len(a)<40: continue
        d1=np.abs(np.diff(a,axis=0)).mean((1,2)); d8=np.array([np.abs(a[i+8]-a[i]).mean() for i in range(len(a)-8)])
        dev='none'; off=None
        hc=np.where(d1>22)[0]
        if len(hc): dev='cut'; off=int(hc[0])+1-15
        else:
            dz=np.where(d8>28)[0]
            if len(dz): dev='dissolve'; off=int(dz[0])+4-15
            elif d1.mean()>2.5: dev='move'
        res.append((v,round(t,2),g,dev,off,txt))
json.dump(res,open('res.json','w'))
C=collections.defaultdict(collections.Counter); O=collections.defaultdict(list)
for v,t,g,dev,off,txt in res:
    C[g][dev]+=1
    if off is not None: O[(g,dev)].append(off)
for g in C:
    n=sum(C[g].values()); print(g,n,{k:f'{c} ({100*c//n}%)' for k,c in C[g].most_common()})
for k,o in O.items(): print(k,'offset f median',np.median(o),'IQR',np.percentile(o,25),np.percentile(o,75),'n',len(o))
