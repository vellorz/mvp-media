import cv2,numpy as np,glob,subprocess,os,sys,json
def frames_video(v,fps=0.5):
    r=subprocess.run(['ffmpeg','-v','error','-i',v,'-vf',f'fps={fps},scale=270:480','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,480,270,3)
def stats(f):
    lab=cv2.cvtColor(f,cv2.COLOR_BGR2LAB).astype(float); L=lab[...,0]*100/255; a=lab[...,1]-128; b=lab[...,2]-128; C=np.hypot(a,b); h=(np.degrees(np.arctan2(b,a))+360)%360
    m=C>15; hb=np.histogram(h[m],bins=12,range=(0,360))[0]/max(1,m.size); fam=int((hb>0.03).sum())
    cap=(slice(int(0.64*480),int(0.76*480)),slice(None))   # caption band ignored
    keep=np.ones(L.shape,bool); keep[cap]=False
    sh=(L<35)&keep; hi=(L>70)&keep
    bands=[np.median(C[i*160:(i+1)*160][keep[i*160:(i+1)*160]]) for i in range(3)]
    top=L[:int(0.3*480)]; rows=top.mean(1); grad=float(rows[:15].mean()-rows[-15:].mean())
    # smoothness of the top band: residual std after removing a per-row mean (texture/clutter in the sky/wall zone)
    resid=float(np.std(top-rows[:,None]))
    return dict(fam=fam,C50=float(np.median(C[keep])),C90=float(np.percentile(C[keep],90)),Ctop=bands[0],Cmid=bands[1],Cbot=bands[2],
        sh_a=float(a[sh].mean()) if sh.any() else np.nan,sh_b=float(b[sh].mean()) if sh.any() else np.nan,hi_a=float(a[hi].mean()) if hi.any() else np.nan,hi_b=float(b[hi].mean()) if hi.any() else np.nan,
        sh_C=float(C[sh].mean()) if sh.any() else np.nan, shL=float(sh.mean()), topgrad=grad, topresid=resid)
def summarize(tag,fr):
    R=[stats(f) for f in fr]; keys=R[0].keys(); out={k:float(np.nanmedian([r[k] for r in R])) for k in keys}; out['n']=len(R); print(tag,' '.join(f'{k}={v:.2f}' for k,v in out.items()),flush=True); return out
res={}
grp={'rick_old':[f'/root/gap/rick/{i:02d}_' for i in range(1,20)],'rick_new5':[f'/root/gap/rick/{i:02d}_' for i in range(21,26)]}
for tag,pref in grp.items():
    fr=[]
    for p in pref:
        g=glob.glob(p+'*.mp4')
        if g: fr+=list(frames_video(g[0]))
    res[tag]=summarize(tag,fr)
for v in ['rvk4c','sth8','ldn30','lyn3','ams2v2']:
    res[v]=summarize(v,list(frames_video(f'/root/gap/ours/{v}.mp4')))
fr=[cv2.resize(cv2.imread(f),(270,480),interpolation=cv2.INTER_AREA) for f in sorted(glob.glob('/root/mm/gap-audit/results/gapkit10/after_*.png'))]
res['gapkit10_after']=summarize('gapkit10_after',fr)
json.dump(res,open('colstats.json','w'),indent=1)
