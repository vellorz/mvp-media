"""Find round light cartoon heads (cream/white, low sat, dark ink ring) in 540x960 stills. Prints per-video head width/W, centre y/H."""
import cv2,numpy as np,glob,sys,os,random
def heads(im):
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); v=hsv[...,2].astype(int); s=hsv[...,1].astype(int); h=hsv[...,0].astype(int)
    light=((v>175)&(s<75)&((h<35)|(s<30))).astype(np.uint8)
    light[int(0.64*960):int(0.76*960)]=0   # caption band
    light=cv2.morphologyEx(light,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    dark=(v<70).astype(np.uint8)
    n,lab,st,c=cv2.connectedComponentsWithStats(light,4); out=[]
    for i in range(1,n):
        x,y,w,hh,a=st[i]
        if a<900 or w<28 or hh<28 or w>400: continue
        ar=w/hh
        if not 0.7<ar<1.35: continue
        m=(lab[y:y+hh,x:x+w]==i).astype(np.uint8)
        cnt,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cn=max(cnt,key=cv2.contourArea)
        per=cv2.arcLength(cn,True); circ=4*np.pi*cv2.contourArea(cn)/per**2
        hull=cv2.convexHull(cn); sol=cv2.contourArea(cn)/max(cv2.contourArea(hull),1)
        if circ<0.55 or sol<0.9: continue
        ring=cv2.dilate(m,np.ones((7,7),np.uint8))-m
        X,Y=np.nonzero(ring); 
        dk=dark[y:y+hh,x:x+w][ring[:hh,:w]>0].mean() if ring.sum() else 0
        # ring partly outside crop window: approximate with crop
        big=np.zeros((960,540),np.uint8); big[y:y+hh,x:x+w]=m; rg=cv2.dilate(big,np.ones((9,9),np.uint8))-big
        dk=dark[rg>0].mean()
        if dk<0.45: continue
        out.append((x,y,w,hh,circ,dk))
    return out
if __name__=='__main__':
    random.seed(1); rows=[]
    for d in sys.argv[1:]:
        fs=sorted(glob.glob(d+'/*.jpg')); W=[];Y=[];nf=0
        for f in fs:
            im=cv2.imread(f); hs=heads(im)
            if hs:
                nf+=1; b=max(hs,key=lambda t:t[2]); W.append(b[2]/540); Y.append((b[1]+b[3]/2)/960)
        if W: print('%-16s frames_with_head %3.0f%%  biggest head W p25/p50/p75 %.3f %.3f %.3f  centre_y p50 %.3f'%(os.path.basename(d),100*nf/len(fs),*np.percentile(W,[25,50,75]),np.median(Y)))
