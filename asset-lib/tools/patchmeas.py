import os as _os; W=_os.environ.get('ALIB_WORK','/home/user/alib'); RK=_os.environ.get('RICK_FRAMES','/home/user/rk')
import json,sys,glob,numpy as np,cv2,collections
def meas(img):
    lab=cv2.cvtColor(img,cv2.COLOR_BGR2LAB).astype(np.float32)
    L=lab[...,0]*100/255; a=lab[...,1]-128; b=lab[...,2]-128
    C=np.sqrt(a*a+b*b)
    g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY).astype(np.float32)
    hf=np.abs(g-cv2.GaussianBlur(g,(0,0),2)).mean()       # fine grain
    mf=np.abs(cv2.GaussianBlur(g,(0,0),2)-cv2.GaussianBlur(g,(0,0),8)).mean()  # mid structure
    return dict(L=float(np.median(L)),C=float(np.median(C)),Lsd=float(L.std()),hf=float(hf),mf=float(mf),
                spec=float((L>np.percentile(L,50)+25).mean()))
if __name__=="__main__":
    rows=[]
    for f in glob.glob(W+'/rick-measure/*.json'):
        for p in json.load(open(f)):
            im=cv2.imread(RK+'/'+p['frame'] if not p['frame'].startswith('/') else p['frame'])
            if im is None: continue
            x0,y0,x1,y1=map(int,p['box']); m=meas(im[y0:y1,x0:x1]); m.update(cls=p['cls'],mat=p['material'],side=p['side'],frame=p['frame'],night=p['frame'][:3]=='r25')
            rows.append(m)
    json.dump(rows,open(W+'/rick_patch_metrics.json','w'),indent=0)
    g=collections.defaultdict(list)
    for r in rows:
        if r['night']: continue
        g[(r['mat'],'lit' if r['side']!='shade' else 'shade')].append(r)
    print(f"{'material':22s}{'side':6s}{'n':>3s}{'L':>6s}{'C':>6s}{'Lsd':>6s}{'hf':>6s}{'mf':>6s}")
    for k in sorted(g):
        v=g[k]
        if len(v)<3: continue
        md=lambda key: np.median([x[key] for x in v])
        print(f"{k[0]:22s}{k[1]:6s}{len(v):3d}{md('L'):6.1f}{md('C'):6.1f}{md('Lsd'):6.1f}{md('hf'):6.2f}{md('mf'):6.2f}")
    print(len(rows))
