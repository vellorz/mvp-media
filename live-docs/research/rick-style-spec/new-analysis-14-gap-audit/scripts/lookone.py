import cv2,numpy as np,sys
for f in sys.argv[1:]:
    im=cv2.imread(f); im=cv2.resize(im,(540,960),interpolation=cv2.INTER_AREA); ok,b=cv2.imencode('.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,60]); im=cv2.imdecode(b,1)
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); e=cv2.Canny(g,50,150); m=cv2.dilate(e,np.ones((5,5),np.uint8))==0
    lap=np.abs(cv2.Laplacian(g.astype(np.float32),cv2.CV_32F,ksize=3)); f2=im.astype(np.float32)/255; L=f2.mean(2)
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); bb,gg,rr=f2[...,0],f2[...,1],f2[...,2]; rg=rr-gg; yb=.5*(rr+gg)-bb
    cf=(np.sqrt(rg.std()**2+yb.std()**2)+0.3*np.sqrt(rg.mean()**2+yb.mean()**2))*255
    print(f.split('/')[-1],'edge %.3f tex %.2f luma %.3f p98 %.3f p2 %.3f sat %.3f colorful %.1f'%((e>0).mean(),lap[m].mean(),L.mean(),np.percentile(L,98),np.percentile(L,2),hsv[...,1].mean()/255,cf))
