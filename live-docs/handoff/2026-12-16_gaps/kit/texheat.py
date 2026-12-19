import cv2,numpy as np,subprocess
def grab(p,t):
    o=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',p,'-frames:v','1','-vf','scale=540:960:flags=area','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    return np.frombuffer(o,np.uint8).reshape(960,540,3).copy()
outs=[]
for t in (13,24,36):
    f=grab('v3.mp4',t); g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)
    e=cv2.Canny(g,50,150); m=cv2.dilate(e,np.ones((5,5),np.uint8))==0
    lap=np.abs(cv2.Laplacian(g.astype(np.float32),cv2.CV_32F,ksize=3))*m
    heat=cv2.blur(lap,(31,31)); heat=np.clip(heat/20*255,0,255).astype(np.uint8)
    hm=cv2.applyColorMap(heat,cv2.COLORMAP_JET)
    outs.append(np.hstack([f,cv2.addWeighted(f,.4,hm,.6,0)]))
    H=lap.reshape(32,30,27,20).mean(axis=(1,3))
    print(t,'top-10%% tiles hold %.0f%% of tex'%(100*np.sort(H.ravel())[::-1][:86].sum()/H.sum()))
cv2.imwrite('texheat.jpg',cv2.resize(np.hstack(outs),None,fx=.5,fy=.5))
