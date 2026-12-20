import sys,numpy as np,cv2
def load(mode,f):
    im=cv2.imread(f)
    if mode.startswith('strip'):
        n=int(mode[5:]);W=im.shape[1]/n; top=20 if n==7 else 0
        return [im[top:,int(i*W)+2:int((i+1)*W)-2] for i in range(n)]
    return [im]
res=[]
for f in sys.argv[2:]:
    for im in load(sys.argv[1],f):
        im=cv2.resize(im,(540,960)); g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); g=cv2.GaussianBlur(g,(5,5),0)
        e=cv2.Canny(g,60,150)
        L=cv2.HoughLinesP(e,1,np.pi/360,60,minLineLength=90,maxLineGap=6)
        if L is None: res.append((0,0));continue
        tot=0;obl=0
        for x1,y1,x2,y2 in L.reshape(-1,4):
            ln=np.hypot(x2-x1,y2-y1); a=np.degrees(np.arctan2(abs(y2-y1),abs(x2-x1)))
            off=min(a,90-a); tot+=ln
            if off>8: obl+=ln
        res.append((obl/tot,len(L)))
r=np.array(res);print(len(r),'oblique long-line share p10/med/p90',np.percentile(r[:,0],[10,50,90]).round(2),' n lines med',np.median(r[:,1]))
