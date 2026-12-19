import sys,subprocess,numpy as np,cv2
# usage: gridframe.py out.jpg vid:t [vid:t ...]
out=sys.argv[1]; cells=[]
for a in sys.argv[2:]:
    v,t=a.rsplit(':',1)
    b=subprocess.check_output(['ffmpeg','-v','error','-ss',t,'-i',f'rick/{v}.mp4','-frames:v','1','-vf','scale=540:960','-f','rawvideo','-pix_fmt','bgr24','-'])
    f=np.frombuffer(b,np.uint8).reshape(960,540,3).copy()
    for y in range(0,960,12):
        c=(0,255,255) if y%96==0 else (0,180,0) if y%48==0 else None
        if c: cv2.line(f,(0,y),(539,y),c,1)
        if y%48==0: cv2.putText(f,str(y//12),(2,y+11),0,0.4,(0,0,255),1)
    for x in range(0,540,54): cv2.line(f,(x,0),(x,959),(255,255,0),1)
    cv2.putText(f,a,(60,950),0,0.5,(0,0,255),2); cells.append(f)
cv2.imwrite(out,np.hstack(cells),[cv2.IMWRITE_JPEG_QUALITY,90])
