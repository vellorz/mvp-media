import json,numpy as np
D=json.load(open('/root/g148/prof.json'))
res=[]
for d in D:
    rec=d['rec']; segs=[]; cur=[]
    for r in rec:
        if 'cut' in r or r['frac']<0.25:
            if cur: segs.append(cur); cur=[]
            continue
        cur.append(r)
    if cur: segs.append(cur)
    for sg in segs:
        if len(sg)<12: continue
        z=np.array([np.log(r['s']) for r in sg])*270   # px-equivalent zoom per frame at frame edge
        v=np.array([np.hypot(r['tx'],r['ty']) for r in sg])
        sp=np.abs(z)+v
        sp=np.convolve(sp,np.ones(3)/3,mode='same')
        pk=sp.max()
        if pk<0.6: continue   # static
        on=np.nonzero(sp>0.15*pk)[0]; a,b=on[0],on[-1]
        if b-a<6: continue
        seg=sp[a:b+1]; n=len(seg); p=np.argmax(seg)
        hi=np.nonzero(seg>=0.8*pk)[0]
        ein=hi[0]; eout=n-1-hi[-1]; plateau=hi[-1]-hi[0]+1
        cut_in = a<=1; cut_out = b>=len(sp)-2
        res.append(dict(vid=d['vid'],t=sg[a]['t'],t_end=sg[b]['t'],cam=d['cam'],n=n,peak=round(float(pk),2),kind='zoom' if np.abs(z[a:b+1]).sum()>v[a:b+1].sum() else 'pan',ein=int(ein),eout=int(eout),plat=int(plateau),pkpos=round(p/(n-1),2),starts_at_cut=bool(cut_in),ends_at_cut=bool(cut_out)))
for r in res: print(r)
import statistics as S
full=[r for r in res if not r['starts_at_cut'] and not r['ends_at_cut']]
print('N moves',len(res),'fully seen',len(full))
for k in ('n','ein','eout','plat','pkpos'):
    vals=[r[k] for r in full]
    if vals: print(k,'median',S.median(vals),'IQR',np.percentile(vals,25),np.percentile(vals,75))
json.dump(res,open('/root/g148/moves.json','w'))
