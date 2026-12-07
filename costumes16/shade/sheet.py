import sys,glob
from PIL import Image,ImageDraw,ImageFont
fs=sorted(glob.glob('rk/*.png'))[int(sys.argv[1]):int(sys.argv[2])]
W,H=270,480; cols=6
im=Image.new('RGB',(W*cols,H*((len(fs)+cols-1)//cols)),'white'); d=ImageDraw.Draw(im)
for i,f in enumerate(fs):
    a=Image.open(f).convert('RGB').resize((W,H)); da=ImageDraw.Draw(a)
    for k in range(1,10):
        da.line([(k*W/10,0),(k*W/10,H)],fill=(255,0,255),width=1); da.line([(0,k*H/10),(W,k*H/10)],fill=(255,0,255),width=1)
    da.rectangle([0,0,W,16],fill='black'); da.text((3,2),f.split('/')[-1],fill='yellow')
    im.paste(a,((i%cols)*W,(i//cols)*H))
im.save(sys.argv[3],quality=85)
