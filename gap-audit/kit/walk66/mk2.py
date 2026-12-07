import subprocess,glob,os,sys
from PIL import Image, ImageDraw
C=[('02',1.0,1.2),('07',24.0,1.2),('16',0.0,1.2),('16',16.5,0.8),('12',56.0,1.5),('15',57.0,0.6),('13',48.0,0.8)]
for v,t,d in C:
    src=glob.glob(f'/root/gap/rick/{v}_*.mp4')[0]; o=f'{v}_{t}'; os.makedirs(o,exist_ok=True)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(t),'-i',src,'-t',str(d),'-vf','scale=540:960',o+'/%03d.png'],check=True)
    fr=sorted(glob.glob(o+'/*.png'))
    W,H=135,240; n=min(len(fr),36); cols=12
    im=Image.new('RGB',(W*cols,H*((n+cols-1)//cols)),'black'); dr=ImageDraw.Draw(im)
    for j in range(n):
        x,y=(j%cols)*W,(j//cols)*H; im.paste(Image.open(fr[j]).convert('RGB').resize((W,H)),(x,y)); dr.rectangle([x,y,x+18,y+11],fill=0); dr.text((x+2,y+1),str(j),fill='yellow')
    im.save(f'{o}_strip.jpg',quality=85); print(o,len(fr))
