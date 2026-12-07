#!/usr/bin/env python3
"""actburst.py - action bursts vs holds, camera removed (gap audit G61).
Per frame pair (15 fps, 270x480): dense Farneback flow; camera = robust affine fit (RANSAC) on the flow field;
residual = |flow - affine| -> things moving on their own (characters, props). Energy = 95th pct residual
(px/frame at 270 W, scaled to /s and to frame width). Bursts = runs where energy > T_ON (hysteresis T_OFF), merged
if gap < 3 frames. Prints per video: burst rate /10 s, burst dur p50, hold (gap) p50/p90, share of time moving,
and writes a CSV of bursts (t0,t1,peak) for word-sync checks.
usage: actburst.py OUTDIR TAG video [t0 t1] [TAG video ...]
"""
import sys, os, cv2, numpy as np
FPS=15.0; W,H=270,480; T_ON=0.06; T_OFF=0.035   # frame-widths per second
def run(tag,path,t0=None,t1=None,outdir='.'):
    cap=cv2.VideoCapture(path); vf=cap.get(cv2.CAP_PROP_FPS) or 30; n=int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    step=max(1,round(vf/FPS)); prev=None; E=[]; T=[]; i=0
    a=int((t0 or 0)*vf); b=int(t1*vf) if t1 else n
    cap.set(cv2.CAP_PROP_POS_FRAMES,a); i=a
    gx,gy=np.meshgrid(np.arange(0,W,6),np.arange(0,H,6))
    while i<b:
        ok,fr=cap.read()
        if not ok: break
        if (i-a)%step==0:
            g=cv2.cvtColor(cv2.resize(fr,(W,H),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
            if prev is not None:
                d=cv2.absdiff(g,prev).mean()
                if d>40: E.append(np.nan)   # hard cut
                else:
                    fl=cv2.calcOpticalFlowFarneback(prev,g,None,0.5,3,15,3,5,1.2,0)
                    f=fl[::6,::6]; src=np.stack([gx.ravel(),gy.ravel()],1).astype(np.float32); dst=src+f.reshape(-1,2)
                    M,_=cv2.estimateAffine2D(src,dst,method=cv2.RANSAC,ransacReprojThreshold=1.0)
                    if M is None: E.append(np.nan)
                    else:
                        pred=src@M[:,:2].T+M[:,2]; r=np.linalg.norm(dst-pred,axis=1)
                        E.append(np.percentile(r,97)*FPS/W)
                T.append(i/vf)
            prev=g
        i+=1
    E=np.array(E); T=np.array(T)
    on=np.zeros(len(E),bool); st=False
    for k,e in enumerate(E):
        if np.isnan(e): st=False; continue
        st = e>T_ON if not st else e>T_OFF; on[k]=st
    # bursts
    B=[]; k=0
    while k<len(on):
        if on[k]:
            j=k
            while j<len(on) and on[j]: j+=1
            B.append([k,j]); k=j
        else: k+=1
    M=[]
    for s in B:
        if M and s[0]-M[-1][1]<3 and not np.isnan(E[M[-1][1]:s[0]]).any(): M[-1][1]=s[1]
        else: M.append(s)
    dur=np.array([(j-k)/FPS for k,j in M]) if M else np.array([0.])
    gaps=np.array([(M[q+1][0]-M[q][1])/FPS for q in range(len(M)-1) if not np.isnan(E[M[q][1]:M[q+1][0]]).any()]) if len(M)>1 else np.array([0.])
    if len(gaps)==0: gaps=np.array([np.nan])
    valid=~np.isnan(E); secs=valid.sum()/FPS
    print(f"{tag:10s} {secs:5.0f}s bursts/10s {10*len(M)/max(secs,1):4.1f} dur p50 {np.median(dur):.2f}s p90 {np.percentile(dur,90):.2f} | hold p50 {np.nanmedian(gaps):.2f}s p90 {np.nanpercentile(gaps,90):.2f} | moving {100*on[valid].mean():3.0f}% | E p50 {np.nanmedian(E):.3f} p90 {np.nanpercentile(E,90):.3f}",flush=True)
    with open(os.path.join(outdir,f"bursts_{tag}.csv"),'w') as fo:
        fo.write("t0,t1,peak\n")
        for k,j in M: fo.write(f"{T[k]:.3f},{T[min(j,len(T)-1)]:.3f},{np.nanmax(E[k:j]):.3f}\n")
    np.save(os.path.join(outdir,f"energy_{tag}.npy"),np.stack([T,E]))
if __name__=='__main__':
    out=sys.argv[1]; os.makedirs(out,exist_ok=True); a=sys.argv[2:]; i=0
    while i<len(a):
        tag,p=a[i],a[i+1]; i+=2; t0=t1=None
        if i+1<len(a) and a[i].replace('.','').isdigit(): t0,t1=float(a[i]),float(a[i+1]); i+=2
        run(tag,p,t0,t1,out)
