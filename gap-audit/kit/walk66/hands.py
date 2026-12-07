# hands.py LABEL x0 y0 x1 y1 : filled dark mitten blobs per frame inside a box that follows the head x (from LABEL_hs.json)
import sys,json,glob,numpy as np
from PIL import Image
from scipy import ndimage as ndi
lab=sys.argv[1]; X0,Y0,X1,Y1=map(int,sys.argv[2:6]); D=f'/root/g61/heads/{lab}'
T=json.load(open(D+'_hs.json'))['track']; fs=sorted(glob.glob(D+'/*.png')); hx0=T[0]['x']
for i,f in enumerate(fs):
    dx=int(T[i]['x']-hx0); a=np.asarray(Image.open(f).convert('L'),dtype=float)
    sub=a[Y0:Y1,X0+dx:X1+dx]; dark=sub<70
    op=ndi.binary_opening(dark,structure=np.ones((9,9)))   # survives only blobs >= ~9 px wide (mittens), not 5-6 px lines
    lab_,n=ndi.label(op); out=[]
    for k,sl in enumerate(ndi.find_objects(lab_)):
        m=lab_[sl]==k+1; A=m.sum(); h,w=m.shape
        if A<60 or A>900 or max(h,w)>2.2*min(h,w): continue
        cy,cx=ndi.center_of_mass(m); out.append((int(cx+sl[1].start+X0+dx),int(cy+sl[0].start+Y0),int(A)))
    print(i,out)
