import json,glob,subprocess,numpy as np,random,sys
sys.path.insert(0,'/root/mm/gap-audit/kit/plan92'); import verbplan as V
res=json.load(open('res.json')); ex={('25',8.7),('23',30.6),('02',14.24)}
cand=[r for r in res if r[2] in('consequence','contrast','time') and (r[0],round(r[1],1)) not in ex and r[3] in('cut','dissolve')]
random.seed(143); pick=random.sample(cand,16)
def frames(v,t0,dur):
    f=glob.glob(f'/root/gap/rick/{v}_*.mp4')[0]
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(max(0,t0)),'-i',f,'-frames:v',str(int(dur*30)),'-vf','fps=30,scale=90:160,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(b,np.uint8).reshape(-1,160,90).astype(float)
out=[]
for v,t,g,dev,off,txt in pick:
    a=frames(v,t-0.2,2.4); d1=np.abs(np.diff(a,axis=0)).mean((1,2))
    hc=np.where(d1>22)[0]
    if len(hc): jf=hc[0]+1; kind='cut'
    else:
        # dissolve: find window of strong change; fully-in = last frame where d1 > 0.3*max within the first big change region
        m=d1.max(); idx=np.where(d1>0.35*m)[0]
        if not len(idx): continue
        s=idx[0]; e=s
        while e+1<len(d1) and d1[e+1]>0.35*m: e+=1
        jf=e+1; kind='dissolve'
    tj=t-0.2+jf/30
    w=V.load_json3(glob.glob(f'/root/gap/rick/{v}_*.json3')[0],t-0.1,t+3)
    ctx=[(round(tt,2),ww) for tt,ww in w if tt<=t+2.4]
    out.append(dict(v=v,t=t,g=g,kind=kind,tj=round(tj,2),ctx=ctx))
    print(v,t,g,kind,'join',round(tj,2),'|',' '.join(f'{ww}@{tt}' for tt,ww in ctx))
json.dump(out,open('oos.json','w'))
