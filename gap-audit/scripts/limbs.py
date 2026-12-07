"""G59 limb width probe, same measurer for Rick and ours. For every head found (heads.py on a 540x960 copy),
look in the leg band below it (cy+2.2r .. cy+6.5r, x within +-1.6r) at full resolution: horizontal runs of ink
(gray < 70) 2..0.16*HW wide on rows where at most 4 runs exist = leg strokes. Prints median leg width / head width.
Also counts hand blobs: compact ink components 0.05-0.14 HW in the arm band (cy+1.2r..cy+4r, beyond the torso)
and their solidity (filled mitten ~1, hollow hook < 0.75).
python3 limbs.py TAG 'glob' [TAG 'glob' ...]"""
import cv2,numpy as np,glob,sys
sys.path.insert(0,'/root/mm/gap-audit/scripts'); from heads import heads
def measure(f):
    full=cv2.imread(f); H,W=full.shape[:2]; s=540/W
    small=cv2.resize(full,(540,960),interpolation=cv2.INTER_AREA); g=cv2.cvtColor(full,cv2.COLOR_BGR2GRAY)
    legs=[];hands=[]
    for (x,y,w,hh,c,dk) in heads(small):
        if w<40: continue
        cx,cy,r=(x+w/2)/s,(y+hh/2)/s,(w/2)/s; HW=2*r
        y0,y1=int(cy+2.2*r),int(min(H,cy+6.5*r)); x0,x1=int(max(0,cx-1.6*r)),int(min(W,cx+1.6*r))
        if y1-y0<10: continue
        band=g[y0:y1,x0:x1]<70; ws=[]
        for row in band[::2]:
            d=np.diff(np.r_[0,row.astype(int),0]); st=np.nonzero(d==1)[0]; en=np.nonzero(d==-1)[0]
            runs=en-st
            if 1<=len(runs)<=4: ws+=[rr for rr in runs if 2<=rr<=0.16*HW]
        if len(ws)>=8: legs.append(np.median(ws)/HW)
        ya,yb=int(cy+1.2*r),int(min(H,cy+4*r)); xa,xb=int(max(0,cx-2.4*r)),int(min(W,cx+2.4*r))
        m=(g[ya:yb,xa:xb]<70).astype(np.uint8)
        n,lab,stt,cc=cv2.connectedComponentsWithStats(m,8)
        for i in range(1,n):
            bx,by,bw,bh,a=stt[i]; d_=max(bw,bh)/HW
            if 0.05<d_<0.14 and 0.6<bw/max(bh,1)<1.6 and abs(bx+bw/2+xa-cx)>0.55*r:
                comp=(lab[by:by+bh,bx:bx+bw]==i).astype(np.uint8); fill=cv2.morphologyEx(comp,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
                cnt,_=cv2.findContours(fill,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
                if not cnt: continue
                cn=max(cnt,key=cv2.contourArea); hull=cv2.contourArea(cv2.convexHull(cn))
                hands.append((d_, comp.sum()/max(hull,1)))
    return legs,hands
if __name__=='__main__':
    a=sys.argv[1:]
    for tag,pat in zip(a[::2],a[1::2]):
        L=[];Hd=[]
        for f in sorted(glob.glob(pat)): l,h=measure(f); L+=l; Hd+=h
        if L: print('%-10s heads_with_legs %3d  leg/HW p25/p50/p75 %.3f %.3f %.3f'%(tag,len(L),*np.percentile(L,[25,50,75])),end='')
        else: print(tag,'no legs',end='')
        if Hd: d=np.array(Hd); print('  hand blobs %d size/HW p50 %.3f solid(>0.8) %.0f%%'%(len(d),np.median(d[:,0]),100*(d[:,1]>0.8).mean()))
        else: print('  no hands')
