"""Valid face frames: 2 eye-like dark blobs side by side in the upper face + crop contrast within 70% of track median.
usage: facevalid.py FACESDIR OUT.json VID...  -> {vid:{key:[valid bools]}} and prints kept tracks"""
import numpy as np,cv2,json,sys
fd,out=sys.argv[1],sys.argv[2]; R={}
def eyes_ok(c):
    hsv=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); v=hsv[...,2]
    m=((v<95).astype(np.uint8)); m[:14]=0; m[60:]=0; m[:,:10]=0; m[:,86:]=0
    n,lab,st,cen=cv2.connectedComponentsWithStats(m,8)
    b=[(cen[k],st[k]) for k in range(1,n) if 8<=st[k][4]<=400 and st[k][2]<=30]
    for i in range(len(b)):
        for j in range(i+1,len(b)):
            (ci,si),(cj,sj)=b[i],b[j]
            if abs(ci[1]-cj[1])<9 and 10<abs(ci[0]-cj[0])<50 and abs(si[4]-sj[4])<max(si[4],sj[4])*0.7: return True
    return False
for v in sys.argv[3:]:
    z=np.load(f"{fd}/strips{v}/crops.npz"); R[v]={}
    for k in z.files:
        c=z[k]; sd=np.array([cv2.cvtColor(x,cv2.COLOR_BGR2GRAY).std() for x in c]); med=np.median(sd)
        ok=[bool(eyes_ok(x) and s>0.7*med) for x,s in zip(c,sd)]
        R[v][k]=ok
    kept=[k for k,o in R[v].items() if np.mean(o)>=0.6]
    print(v,len(R[v]),'tracks',len(kept),'face tracks',sum(len(R[v][k]) for k in kept),'frames',flush=True)
json.dump(R,open(out,'w'))
