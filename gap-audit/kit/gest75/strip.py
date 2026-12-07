import numpy as np,subprocess,glob,sys
from PIL import Image,ImageDraw
rows=[r.split(':') for r in sys.argv[2:]]  # vid:t0:n:x0:y0:x1:y1 (540x960 coords)
tw=120
ims=[]
for v,t,n,x0,y0,x1,y1 in rows:
    n=int(n);x0,y0,x1,y1=map(int,(x0,y0,x1,y1))
    f=glob.glob(f'/root/gap/rick/{v}_*.mp4')[0]
    b=subprocess.run(['ffmpeg','-v','error','-ss',t,'-i',f,'-frames:v',str(n),'-vf','scale=540:960','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    a=np.frombuffer(b,np.uint8).reshape(-1,960,540,3)
    th=int(tw*(y1-y0)/(x1-x0))
    R=Image.new('RGB',(tw*n,th+12),'black');d=ImageDraw.Draw(R)
    for i,x in enumerate(a):
        R.paste(Image.fromarray(x[y0:y1,x0:x1]).resize((tw,th)),(tw*i,12));d.text((tw*i+2,0),f'{v} f{i}',fill='yellow')
    ims.append(R)
W=Image.new('RGB',(max(i.width for i in ims),sum(i.height for i in ims)))
y=0
for i in ims: W.paste(i,(0,y));y+=i.height
W.save(sys.argv[1],quality=88)
