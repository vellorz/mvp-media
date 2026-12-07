"""G60 open-mouth interior colour: for each head (heads.py), the largest dark blob in the mouth zone
(cy+0.05r..cy+0.8r, |x-cx|<0.65r) that is an OPEN mouth (height >= 0.07 HW); interior = blob eroded 2 px.
Prints per tag: n, median interior RGB, share of 'maroon' interiors (R-G >= 25), share near-black."""
import cv2,numpy as np,glob,sys
sys.path.insert(0,'/root/mm/gap-audit/scripts'); from heads import heads
def scan(f):
    full=cv2.imread(f); H,W=full.shape[:2]; s=540/W; sm=cv2.resize(full,(540,960),interpolation=cv2.INTER_AREA); out=[]
    for (x,y,w,hh,c,dk) in heads(sm):
        if w<50: continue
        cx,cy,r=(x+w/2)/s,(y+hh/2)/s,(w/2)/s
        y0,y1,x0,x1=int(cy+0.05*r),int(min(H,cy+0.8*r)),int(max(0,cx-0.65*r)),int(min(W,cx+0.65*r))
        crop=full[y0:y1,x0:x1]; g=cv2.cvtColor(crop,cv2.COLOR_BGR2GRAY); m=(g<110).astype(np.uint8)
        n,lab,st,cc=cv2.connectedComponentsWithStats(m,8)
        if n<2: continue
        i=1+np.argmax(st[1:,4]); bx,by,bw,bh,a=st[i]
        if bh<0.07*2*r or bw<0.12*2*r: continue
        blob=(lab==i).astype(np.uint8); inner=cv2.erode(blob,np.ones((5,5),np.uint8))
        if inner.sum()<20: continue
        rgb=np.median(crop[inner>0],0)[::-1]; out.append(rgb)
    return out
if __name__=='__main__':
    a=sys.argv[1:]
    for tag,pat in zip(a[::2],a[1::2]):
        R=[]; [R.extend(scan(f)) for f in sorted(glob.glob(pat))]
        if not R: print(tag,'none'); continue
        R=np.array(R); maroon=((R[:,0]-R[:,1])>=25).mean(); black=(R.max(1)<50).mean()
        print('%-8s n %3d median RGB %s maroon %.0f%% near-black %.0f%%'%(tag,len(R),R.astype(int).tolist() if len(R)<4 else np.median(R,0).astype(int),100*maroon,100*black))
