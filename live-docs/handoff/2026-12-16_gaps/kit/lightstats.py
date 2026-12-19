import cv2,numpy as np,sys,glob
def st(f):
    im=cv2.imread(f); im=cv2.resize(im,(540,960)); L=im.astype(np.float32).mean(2)/255
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); 
    return L.mean(),np.percentile(L,2),np.percentile(L,98),(L>0.96).mean(),(L<0.06).mean(), L[:320].mean()-L[640:].mean(), hsv[...,1].mean()/255
def summ(name,fs):
    a=np.array([st(f) for f in fs]); p=lambda i:np.percentile(a[:,i],[10,50,90])
    print(f"{name:10s} n={len(fs):3d} luma {p(0).round(2)} p2 {p(1).round(3)} p98 {p(2).round(2)} clip>.96 {p(3).round(3)} black<.06 {p(4).round(3)} top-bottom {p(5).round(2)} sat {p(6).round(2)}")
B='/home/user/mvp-bridge/reference/rick-new'
summ('rick34+35',sorted(glob.glob(B+'/34/*.jpg')+glob.glob(B+'/35/*.jpg')))
summ('ours_v1',sorted(glob.glob('/tmp/fs/f_*.jpg')))
