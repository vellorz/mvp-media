# side-by-side strip: Rick #03 (pose frame aligned to our word frame 10) | old | new, frames 6..21
import numpy as np,subprocess,glob
from PIL import Image,ImageDraw
f=glob.glob('/root/gap/rick/03_*.mp4')[0]; t0=53.98-10/30
b=subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-i',f,'-frames:v','36','-vf','fps=30,scale=540:960','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
R=np.frombuffer(b,np.uint8).reshape(-1,960,540,3)
FR=list(range(6,22)); tw=110; th=200
out=Image.new('RGB',(tw*len(FR),3*(th+14)),'black'); d=ImageDraw.Draw(out)
for j,k in enumerate(FR):
    imgs=[Image.fromarray(R[k][200:800,80:480]), Image.open(f'old/f_{k:04d}.png').convert('RGB').crop((70,0,470,730)), Image.open(f'new/f_{k:04d}.png').convert('RGB').crop((70,0,470,730))]
    for i,im in enumerate(imgs):
        out.paste(im.resize((tw,th)),(j*tw,i*(th+14)+14)); d.text((j*tw+2,i*(th+14)+1),f"{['RICK','OLD','NEW'][i]} f{k}{' WORD' if k==10 else ''}",fill='yellow')
out.save('/root/g61/st78/t/cmp78.jpg',quality=88)
