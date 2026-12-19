import sys, subprocess, numpy as np, json
v=sys.argv[1]; W,H=540,960  # half scale
p=subprocess.Popen(['ffmpeg','-v','quiet','-i',v,'-vf',f'scale={W}:{H},format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE)
win=np.outer(np.hanning(H//2-40),np.hanning(W-40))
prev=None; prevF=None; sp=[]; dif=[]
def sub(c,i,n):
    a,b,cc=c[(i-1)%n],c[i],c[(i+1)%n]; d=a-2*b+cc
    return 0 if d==0 else 0.5*(a-cc)/d
while True:
    buf=p.stdout.read(W*H)
    if len(buf)<W*H: break
    f=np.frombuffer(buf,np.uint8).reshape(H,W).astype(np.float32)
    roi=f[20:H//2-20,20:W-20]; roi=(roi-roi.mean())*win
    F=np.fft.fft2(roi)
    if prevF is not None:
        R=F*np.conj(prevF); R/=np.abs(R)+1e-6; c=np.fft.ifft2(R).real
        y,x=np.unravel_index(np.argmax(c),c.shape); h,w=c.shape
        dy=sub(c[:,x],y,h); dx=sub(c[y,:],x,w)
        yy=y+dy; xx=x+dx
        if yy>h/2: yy-=h
        if xx>w/2: xx-=w
        sp.append(2*np.hypot(xx,yy))   # 1080p px/frame
        dif.append(float(np.abs(f-prev).mean()))
    prev=f; prevF=F
sp=np.array(sp); dif=np.array(dif)
still=sp<0.54; run=0; best=0
for s in still:
    run=run+1 if s else 0; best=max(best,run)
# isolated hard cuts: diff spike > 6x local median and >25, neighbours low
md=np.median(dif); cuts=[i+1 for i in range(1,len(dif)-1) if dif[i]>25 and dif[i]>4*max(dif[i-1],dif[i+1],1)]
print(json.dumps(dict(v=v.split('/')[-1][:2],n=len(sp),move=round(float((sp>=0.54).mean()*100),1),glide=round(float((sp>=2).mean()*100),1),burst=round(float((sp>=20).mean()*100),1),med=round(float(np.median(sp)),2),p90=round(float(np.percentile(sp,90)),1),maxhold_s=round(best/30,2),cuts=len(cuts),cutframes=cuts[:20])))
