import json,subprocess,glob,numpy as np,cv2,sys,os
M=json.load(open('/root/g152/meta.json'))
def grab(i,S=384,mg=0.30):
    m=M[i]; out=f'/root/g154/rick/{i:03d}.png'
    if os.path.exists(out): return out
    f=glob.glob(f"/root/gap/rick/{m['v']}_*.mp4")[0]
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(m['t']),'-i',f,'-frames:v','1','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    im=np.frombuffer(b,np.uint8).reshape(1920,1080,3)
    x,y,w,h=[2*v for v in m['box']]; s=max(w,h); cx,cy=x+w/2,y+h/2; r=s*(0.5+mg)
    pad=cv2.copyMakeBorder(im,800,800,800,800,cv2.BORDER_CONSTANT,value=(30,30,30))
    c=pad[int(cy-r+800):int(cy+r+800),int(cx-r+800):int(cx+r+800)]
    cv2.imwrite(out,cv2.resize(c,(S,S),interpolation=cv2.INTER_AREA)); return out
if __name__=='__main__':
    for a in sys.argv[1:]: print(grab(int(a)))
