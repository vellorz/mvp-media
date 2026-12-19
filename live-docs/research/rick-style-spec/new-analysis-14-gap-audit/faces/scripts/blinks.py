"""Blink detector v2: upper-face change that reverts within 1-5 frames. usage: blinks.py FACESDIR OUT.json VID...
At frame pair (i,i+1) with dU>th: blink if some k in 2..6 has diff_up(i, i+k) < 0.45*dU[i] and every frame i+1..i+k-1
differs from i by > th. closed frames = k-1. Also records 'eyepop' (reverting change whose closed frames have MORE ink)."""
import numpy as np,cv2,json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from facecad import masks, shiftdiff, up  # noqa
fd,out=sys.argv[1],sys.argv[2]; EV=[]; tot=0
for v in sys.argv[3:]:
    z=np.load(f"{fd}/strips{v}/crops.npz")
    for key in z.files:
        c=z[key]; n=len(c)
        if n<20: continue
        tot+=n; ink=[masks(im)[0] for im in c]; A=[int((m&up).sum()) for m in ink]
        dU=np.array([shiftdiff(ink[i],ink[i+1],up) for i in range(n-1)]); th=max(0.30,2*np.percentile(dU,30))
        i=0
        while i<n-2:
            if dU[i]>th:
                hit=None
                for k in range(2,7):
                    if i+k>=n: break
                    if shiftdiff(ink[i],ink[i+k],up)<0.45*dU[i] and all(shiftdiff(ink[i],ink[i+m],up)>th for m in range(1,k)):
                        hit=k; break
                if hit:
                    closed=np.mean(A[i+1:i+hit]); kind='blink' if closed<0.8*A[i] else 'eyepop'
                    EV.append(dict(v=v,k=key,i=int(i),n=int(hit-1),type=kind)); i+=hit; continue
            i+=1
    print(v,len(EV),flush=True)
json.dump(dict(frames=tot,ev=EV),open(out,'w'))
