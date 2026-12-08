import sys,glob,os
from PIL import Image,ImageDraw,ImageFont
D=sys.argv[1]; n=sys.argv[2]; out=sys.argv[3]; T=int(sys.argv[4]) if len(sys.argv)>4 else 200; cols=int(sys.argv[5]) if len(sys.argv)>5 else 12
fs=sorted(glob.glob(f'{D}/{n}__*.png'))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',max(10,T//14))
rows=(len(fs)+cols-1)//cols; S=Image.new('RGB',(cols*T,rows*(T+T//7)),'white'); d=ImageDraw.Draw(S)
for i,p in enumerate(fs):
    im=Image.open(p); bg=Image.new('RGBA',im.size,(205,214,228,255)); bg.alpha_composite(im)
    w=T; h=int(T*im.height/im.width); t=bg.convert('RGB').resize((w,h))
    t=t.crop((0,max(0,h-T),T,h)) if h>T else t
    x=(i%cols)*T; y=(i//cols)*(T+T//7); S.paste(t,(x,y+T//7)); d.text((x+3,y+2),os.path.basename(p).split('__')[1][:-4],fill='black',font=f)
S.save(out,quality=88); print(S.size,len(fs))
