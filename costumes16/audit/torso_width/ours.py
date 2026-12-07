import sys, os, json
sys.path[:0]=['/root/cc/src','/home/user/mm/costumes16/sil','/home/user/mm/costumes16/shade']; os.chdir('/root/cc/src')
if os.environ.get('SIL16CAP') is None: os.environ['SIL16CAP']='1'
import cast, sil16, shade16
import numpy as np
sil16.apply(cast); shade16.apply(cast,force=True)
C=json.load(open('/root/cc/src/cast.json')); HW=430.0
res={}
for n,c in C.items():
    try: b=cast.body(n)
    except Exception as e: print(n,"ERR",e); continue
    a=np.array(b)[...,3]>100
    rows=[]
    for y in range(a.shape[0]):
        r=a[y]
        if not r[400]: 
            if rows: break
            continue
        l=400
        while l>0 and r[l-1]: l-=1
        rr=400
        while rr<799 and r[rr+1]: rr+=1
        w=rr-l+1
        if rows and max(rows)>0.5*HW and w<0.3*HW: break
        rows.append(w)
    if len(rows)<20: continue
    N=len(rows); sh=rows[int(.1*N)]/HW; md=rows[int(.5*N)]/HW; wd=max(rows[int(.5*N):int(.95*N)])/HW
    res[n]=dict(body=c.get('body'),sil=c.get('sil','capsule_r'),sh=round(sh,3),mid=round(md,3),wide=round(wd,3),H=round(N/HW,3))
    print(n,res[n])
json.dump(res,open('/home/user/c16/tw/ours_'+os.environ.get('TAG','cap')+'.json','w'),indent=1)
