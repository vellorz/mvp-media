# Memory-lean re-implementation of kin2.py (same maths, rolling 5-frame window of tile FFTs instead of all frames)
import sys,subprocess,numpy as np,json
from collections import deque
v=sys.argv[1]; W,H=540,960
p=subprocess.Popen(['ffmpeg','-v','quiet','-i',v,'-vf',f'scale={W}:{H},format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE)
h=int(H*0.6); th,tw=h//3,W//3
win=np.outer(np.hanning(th),np.hanning(tw))
def sub(c,i,n):
    a,b,cc=c[(i-1)%n],c[i],c[(i+1)%n]; d=a-2*b+cc
    return 0 if d==0 else 0.5*(a-cc)/d
def tiles(f):
    out=[]
    for r in range(3):
        for c in range(3):
            t=f[r*th:(r+1)*th,c*tw:(c+1)*tw]; out.append(np.fft.fft2((t-t.mean())*win).astype(np.complex64))
    return out
buf=deque(maxlen=5); sp=[]
while True:
    b=p.stdout.read(W*H)
    if len(b)<W*H: break
    f=np.frombuffer(b,np.uint8).reshape(H,W)[:h].astype(np.float32)
    buf.append(tiles(f))
    if len(buf)==5:
        s=[]
        for a,bb in zip(buf[4],buf[0]):
            R=a*np.conj(bb);R/=np.abs(R)+1e-6;c=np.fft.ifft2(R).real
            y,x=np.unravel_index(np.argmax(c),c.shape);hh,ww=c.shape
            yv=y+sub(c[:,x],y,hh);xv=x+sub(c[y,:],x,ww)
            if yv>hh/2:yv-=hh
            if xv>ww/2:xv-=ww
            s.append(2*np.hypot(xv,yv)/4)
        sp.append(np.median(s))
sp=np.array(sp); hook=sp[:90].max()
print(json.dumps(dict(v=v.split('/')[-1][:2],move=round(float((sp>=0.54).mean()*100),1),glide=round(float((sp>=2).mean()*100),1),burst=round(float((sp>=20).mean()*100),1),med=round(float(np.median(sp)),2),p90=round(float(np.percentile(sp,90)),1),hookmax=round(float(hook),1))))
