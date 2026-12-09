"""H3 sheet: per hat Rick crop | old 2D card | 3D front | 3D q (400x380 tiles), 2 hats per row."""
import sys, os
from PIL import Image, ImageDraw
V=sys.argv[1]; H=sys.argv[2].split(',') if len(sys.argv)>2 else ['beanie','toque','nightcap','crown','kettle','bicorne','tricorn','newsboy']
R='/home/user/c16/hats/'; T=[]
for h in H:
    row=Image.new('RGB',(1600,400),'white')
    for i,f in enumerate([R+'rkc/'+h+'.png',R+'rkc/ours2d_'+h+'.png',R+f'h3/{h}_front_{V}.png',R+f'h3/{h}_q_{V}.png']):
        if os.path.exists(f): row.paste(Image.open(f).convert('RGB').resize((400,380)),(i*400,20))
    ImageDraw.Draw(row).text((4,4),f'{h}: Rick | old 2D card | C16 3D front | 3D q',fill='black'); T.append(row)
S=Image.new('RGB',(3200+20,400*((len(T)+1)//2)),'white')
for i,t in enumerate(T): S.paste(t,((i%2)*1620,(i//2)*400))
out=sys.argv[3] if len(sys.argv)>3 else f'/home/user/c16/hats/h3/sheet_{V}.jpg'; S.save(out,quality=86); print(S.size)
