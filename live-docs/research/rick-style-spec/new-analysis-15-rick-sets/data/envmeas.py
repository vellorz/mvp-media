#!/usr/bin/env python3
"""Environment look measures per sampled frame at 540x960.
usage: envmeas.py VIDEO FPS OUT.json"""
import sys, subprocess, json, numpy as np, cv2
vid, fps, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
W, H = 540, 960
p = subprocess.Popen(["ffmpeg","-v","error","-i",vid,"-vf",f"fps={fps},scale={W}:{H}:flags=area","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
rows=[]
T=24
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    f=np.frombuffer(b,np.uint8).reshape(H,W,3)
    lab=cv2.cvtColor(f,cv2.COLOR_BGR2LAB).astype(np.float32)
    L=lab[...,0]*100/255
    g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY).astype(np.float32)
    # caption band mask (0.66-0.75 H) excluded
    valid=np.ones((H,W),bool); valid[int(.64*H):int(.76*H)]=False
    # vignette: corners vs centre
    c=int(.12*W); r=int(.10*H)
    corners=np.concatenate([L[:r,:c].ravel(),L[:r,-c:].ravel(),L[-r:,:c].ravel(),L[-r:,-c:].ravel()])
    ring=np.concatenate([L[:r,c:-c].ravel(),L[-r:,c:-c].ravel()])  # edge middles
    vig=float(np.median(corners)-np.median(ring))
    # tile sharpness: p95 grad / tile contrast (std) on tiles with contrast
    gx=cv2.Sobel(g,cv2.CV_32F,1,0,ksize=3); gy=cv2.Sobel(g,cv2.CV_32F,0,1,ksize=3)
    gm=np.sqrt(gx*gx+gy*gy)
    sharp=[];band=[]
    for y in range(0,H-T+1,T):
        for x in range(0,W-T+1,T):
            if not valid[y:y+T,x:x+T].all(): continue
            t=g[y:y+T,x:x+T]; s=t.std()
            if s<6: continue
            sharp.append(float(np.percentile(gm[y:y+T,x:x+T],95)/s)); band.append(y/H)
    sharp=np.array(sharp); band=np.array(band)
    blur_share=float((sharp<2.2).mean()) if len(sharp) else None  # defocus proxy
    def bs(lo,hi):
        m=(band>=lo)&(band<hi)
        return float((sharp[m]<2.2).mean()) if m.sum()>3 else None
    # haze: chroma + contrast in top-half deep region vs bottom
    a=lab[...,1]-128; bb=lab[...,2]-128; C=np.sqrt(a*a+bb*bb)
    # bloom: around clipped blobs
    clip=(g>=250).astype(np.uint8)
    n,lbl,st,_=cv2.connectedComponentsWithStats(clip)
    glow=[]
    for k in range(1,n):
        if st[k,4]<30 or st[k,4]>W*H*0.05: continue
        m=(lbl==k).astype(np.uint8)
        d=cv2.distanceTransform(1-m,cv2.DIST_L2,3)
        prof=[float(g[(d>r0)&(d<=r0+2)].mean()) for r0 in range(0,24,2)]
        base=prof[-1]
        # radius where excess over base drops below 1/e of the first ring's excess
        e0=prof[0]-base
        if e0<8: glow.append(0.0); continue
        rad=next((2*i for i,v in enumerate(prof) if v-base<e0/np.e),24)
        glow.append(float(rad))
    # chromatic aberration: R vs B gradient centroid offset at strong edges in outer zone, radial
    yy,xx=np.mgrid[0:H,0:W]; rr=np.hypot((xx-W/2)/(W/2),(yy-H/2)/(H/2))
    ca=None
    try:
        R=f[...,2].astype(np.float32); B=f[...,0].astype(np.float32)
        Rx=cv2.Sobel(R,cv2.CV_32F,1,0); Bx=cv2.Sobel(B,cv2.CV_32F,1,0)
        m=(rr>0.75)&(np.abs(Rx)>80)&(np.abs(Bx)>80)&valid
        if m.sum()>50:
            # sign agreement of shift: compare R grad at x+1 vs B grad at x-1
            ca=float(np.mean(np.sign(xx[m]-W/2)*(np.abs(np.roll(Rx,-1,1)[m])-np.abs(np.roll(Bx,-1,1)[m]))))
    except Exception: pass
    # sharpening halo: overshoot at strong luminance step edges (count of pixels beyond local min/max)
    hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV); hh=hsv[...,0].astype(np.float32)*2; ss=hsv[...,1]/255.; vv=hsv[...,2]/255.
    green=(hh>=65)&(hh<=165)&(ss>0.25)&(vv>0.12)
    hf=np.abs(g-cv2.GaussianBlur(g,(0,0),1.5))
    hfm=cv2.blur((hf>6).astype(np.float32),(9,9))>0.25
    fol=float((green&hfm&valid).mean()); greenflat=float((green&~hfm&valid).mean())
    rows.append(dict(fol=fol,greenflat=greenflat,vig=vig,blur=blur_share,blur_top=bs(0,.33),blur_mid=bs(.33,.64),blur_bot=bs(.76,1.0),
        sharp_med=float(np.median(sharp)) if len(sharp) else None, glow=float(np.median(glow)) if glow else None,
        nglow=len(glow), ca=ca, Lmean=float(L[valid].mean())))
json.dump(rows,open(out,"w"))
print(vid, len(rows))
