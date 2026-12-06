"""Blink detector v3 (eye-height): eyes = lowest side-by-side pair of dark blobs in the upper face; blink = mean eye
height <= 0.5 x running median for 1-6 frames, then back >= 0.75. usage: blinks2.py FACESDIR OUT.json VID... [--valid VALID.json]"""
import numpy as np,cv2,json,sys
def eyeh(c):
    hsv=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); v=hsv[...,2]
    m=((v<100).astype(np.uint8)); m[:14]=0; m[62:]=0; m[:,:8]=0; m[:,88:]=0
    n,lab,st,cen=cv2.connectedComponentsWithStats(m,8)
    b=[(cen[k],st[k]) for k in range(1,n) if st[k][4]>=5 and st[k][2]<=32 and st[k][3]<=30]
    best=None
    for i in range(len(b)):
        for j in range(i+1,len(b)):
            (ci,si),(cj,sj)=b[i],b[j]
            if abs(ci[1]-cj[1])<8 and 10<abs(ci[0]-cj[0])<52 and min(si[2],sj[2])>=0.4*max(si[2],sj[2]):
                y=(ci[1]+cj[1])/2
                if best is None or y>best[0]: best=(y,(si[3]+sj[3])/2,(si[2]+sj[2])/2)
    return best
if __name__=='__main__':
    fd,out=sys.argv[1],sys.argv[2]; vids=[a for i,a in enumerate(sys.argv[3:],3) if not a.startswith('--') and sys.argv[i-1]!='--valid']
    V=json.load(open(sys.argv[sys.argv.index('--valid')+1])) if '--valid' in sys.argv else None
    EV=[]; H={}; frames=0
    for v in vids:
        z=np.load(f"{fd}/strips{v}/crops.npz"); H[v]={}
        for key in z.files:
            if V and np.mean(V[v][key])<0.6: continue
            c=z[key]; e=[eyeh(x) for x in c]; h=np.array([x[1] if x else np.nan for x in e]); n=len(h); frames+=n
            H[v][key]=[None if np.isnan(x) else float(x) for x in h]
            med=np.array([np.nanmedian(h[max(0,i-15):i+16]) if np.any(~np.isnan(h[max(0,i-15):i+16])) else np.nan for i in range(n)])
            # closed: eye height small OR eyes vanished (pair lost) while neighbours have open eyes
            cl=[(not np.isnan(med[i])) and med[i]>=5 and (np.isnan(h[i]) or h[i]<=0.5*med[i]) for i in range(n)]
            i=0
            while i<n:
                if cl[i]:
                    j=i
                    while j+1<n and cl[j+1]: j+=1
                    if i>0 and j<n-1 and j-i+1<=8 and np.nanmax(np.r_[h[max(0,i-3):i],0])>=0.75*med[i] and np.nanmax(np.r_[h[j+1:j+4],0])>=0.6*med[j]:
                        EV.append(dict(v=v,k=key,i=int(i),n=int(j-i+1),type='blink'))
                    i=j+1
                else: i+=1
    json.dump(dict(frames=frames,ev=EV,H=H),open(out,'w')); print('frames',frames,'blinks',len(EV))
