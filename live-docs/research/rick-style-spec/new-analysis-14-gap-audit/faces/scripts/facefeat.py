"""Per-frame face features from facetrack2 crops.npz: eye area, mouth area/openness, mouth x. usage: facefeat.py CROPS.npz OUT.json"""
import cv2,numpy as np,sys,json
z=np.load(sys.argv[1]); out={}
yy,xx=np.mgrid[0:96,0:96]; disc=((xx-47.5)**2+(yy-47.5)**2)<(0.40*96)**2
def feats(c):
    hsv=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); v=hsv[...,2]; s=hsv[...,1]
    dark=((v<95)&disc).astype(np.uint8)
    red=((s>90)&(v>60)&(v<200)&disc&((hsv[...,0]<12)|(hsv[...,0]>165))).astype(np.uint8)  # mouth interior/tongue
    n,lab,st,cen=cv2.connectedComponentsWithStats(dark|red,8)
    eyes=[];mouth=[];brows=[]
    for k in range(1,n):
        x,y,w,h,a=st[k]; cx,cy=cen[k]
        if a<6: continue
        if cy<52:
            (brows if w>2.6*h and h<7 else eyes).append((a,cx,cy,w,h))
        else: mouth.append((a,cx,cy,w,h))
    ea=sum(e[0] for e in eyes); eh=np.mean([e[4] for e in eyes]) if eyes else 0
    m=max(mouth,default=(0,0,0,0,0))
    return dict(ne=len(eyes),ea=int(ea),eh=round(float(eh),1),nb=len(brows),ma=int(m[0]),mw=int(m[3]),mh=int(m[4]),mx=round(float(m[1]),1),red=int(red.sum()))
for k in z.files:
    out[k]=[feats(c) for c in z[k]]
json.dump(out,open(sys.argv[2],'w'))
print(len(out),'tracks')
