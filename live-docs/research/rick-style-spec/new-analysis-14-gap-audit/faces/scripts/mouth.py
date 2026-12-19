"""Mouth series: largest dark/red blob centred under the eyes in the lower face (y 50-90 of 96).
usage: mouth.py FACESDIR VID KEY A B"""
import numpy as np,cv2,sys
def mouth(c):
    hsv=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); v=hsv[...,2]; s=hsv[...,1]; h=hsv[...,0]
    m=((v<100)|((s>90)&(v<210)&((h<12)|(h>165)))).astype(np.uint8); m[:50]=0; m[90:]=0; m[:,:14]=0; m[:,82:]=0
    n,lab,st,cen=cv2.connectedComponentsWithStats(m,8)
    b=[st[k] for k in range(1,n) if st[k][4]>=4 and st[k][2]<40 and st[k][3]<30]
    if not b: return (0,0,0)
    x=max(b,key=lambda q:q[4]); return (int(x[4]),int(x[2]),int(x[3]))
if __name__=='__main__':
    fd,v,k,a,b=sys.argv[1:6]; z=np.load(f"{fd}/strips{v}/crops.npz")[k]
    for i in range(int(a),int(b)): print(i,mouth(z[i]))
