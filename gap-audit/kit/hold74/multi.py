import numpy as np,subprocess,glob
from PIL import Image,ImageDraw
L=[('03',31.0),('07',18.0),('08',13.0),('09',14.0),('10',5.0),('11',12.5),('17',16.0)]
W=Image.new('RGB',(135*8,240*len(L)),'white')
for r,(v,t) in enumerate(L):
    f=glob.glob(f'/root/gap/rick/{v}_*.mp4')[0]
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',f,'-frames:v','48','-vf','scale=135:240','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    a=np.frombuffer(b,np.uint8).reshape(-1,240,135,3)[::6]
    for i,x in enumerate(a): W.paste(Image.fromarray(x),(135*i,240*r))
    ImageDraw.Draw(W).text((2,240*r+2),f'#{v} {t}',fill='yellow')
W.save('multi.jpg',quality=85)
