import cv2,numpy as np,glob,subprocess,sys
sys.path.insert(0,'/root/mm/gap-audit/scripts'); from heads import heads
out=[]
for v in ('21','22','23','24','25'):
    f=glob.glob(f'/root/gap/rick/{v}_*.mp4')
    if not f: continue
    for t in range(2,64,2):
        b=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',f[0],'-frames:v','1','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
        if not b: continue
        full=np.frombuffer(b,np.uint8).reshape(1920,1080,3) if len(b)==1920*1080*3 else None
        if full is None: continue
        s=0.5; small=cv2.resize(full,(540,960))
        for (x,y,w,hh,c,dk) in heads(small):
            if w<60: continue
            cx,cy,r=(x+w/2)/s,(y+hh/2)/s,(w/2)/s
            y0,y1,x0,x1=int(cy+1.3*r),int(cy+2.4*r),int(cx-0.6*r),int(cx+0.6*r)
            if y1>1920 or x0<0 or x1>1080: continue
            out.append((v,t,cv2.resize(full[y0:y1,x0:x1],(160,147))))
print(len(out))
cols=10; rows=(len(out)+cols-1)//cols
S=np.zeros((rows*160,cols*160,3),np.uint8)
for i,(v,t,p) in enumerate(out):
    S[(i//cols)*160:(i//cols)*160+147,(i%cols)*160:(i%cols)*160+160]=p
    cv2.putText(S,f'{v}@{t}',((i%cols)*160+2,(i//cols)*160+157),0,0.35,(0,255,255),1)
cv2.imwrite('rick_torsos.jpg',S,[cv2.IMWRITE_JPEG_QUALITY,85])
