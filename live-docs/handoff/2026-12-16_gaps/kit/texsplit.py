import sys,subprocess,numpy as np,cv2
# tex (off-edge |lap|) on raw vs temporally+spatially denoised frames -> noise share
def frames(path,vf,ss,t,n=40):
    W,H=540,960
    p=subprocess.run(["ffmpeg","-v","error","-ss",str(ss),"-t",str(t),"-i",path,"-vf",vf+f",scale={W}:{H}:flags=area","-f","rawvideo","-pix_fmt","gray","-"],capture_output=True)
    a=np.frombuffer(p.stdout,np.uint8).reshape(-1,H,W)
    return a[::max(1,len(a)//n)]
def tex(a):
    out=[]
    for g in a:
        e=cv2.Canny(g,50,150); m=cv2.dilate(e,np.ones((5,5),np.uint8))==0
        out.append(np.abs(cv2.Laplacian(g.astype(np.float32),cv2.CV_32F,ksize=3))[m].mean())
    return np.mean(out)
path,ss,t=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
raw=tex(frames(path,"null",ss,t)); dn=tex(frames(path,"hqdn3d=0:0:8:8",ss,t)); sp=tex(frames(path,"hqdn3d=4:4:0:0",ss,t))
print(f"{path.split('/')[-1][:20]:20s} raw {raw:.2f}  temporal-dn {dn:.2f} ({dn/raw:.2f})  spatial-dn {sp:.2f} ({sp/raw:.2f})")
