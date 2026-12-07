import sys,os
from PIL import Image,ImageDraw
H='/home/user/c16/hats/'; N=['bowler','tophatw','porkpie','ranger','sheriff','straw','bucket','cowboy']
views=sys.argv[2].split(',') if len(sys.argv)>2 else ['front','q']
cols=2+len(views); S=Image.new('RGB',(400*cols*2+20,380*4),'white')
for i,n in enumerate(N):
    x0=(i%2)*(400*cols+20); y0=(i//2)*380
    ims=[H+'rkc/'+n+'.png', H+'rkc/ours2d_'+n+'.png' if os.path.exists(H+'rkc/ours2d_'+n+'.png') else None]+[H+'h2/%s_%s.png'%(n,v) for v in views]
    for j,f in enumerate(ims):
        if f and os.path.exists(f): S.paste(Image.open(f).convert('RGB').resize((400,380)),(x0+j*400,y0))
    ImageDraw.Draw(S).text((x0+4,y0+4),n,fill=(255,0,0))
S.save(sys.argv[1],quality=85); print(S.size)
