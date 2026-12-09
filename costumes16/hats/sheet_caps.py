import sys,os
from PIL import Image,ImageDraw
H='/home/user/c16/hats/'; ns=sys.argv[2].split(',')
rows=[]
for n in ns:
    ref=H+'rkc/'+n+'.png' if os.path.exists(H+'rkc/'+n+'.png') else None
    if ref: r=Image.open(ref).convert('RGB')
    else:
        g=Image.open(H+'rk/guardcap.png').convert('RGB'); r=g.crop((600,800,960,1140)).resize((400,380))
    o2=H+'rkc/ours2d_'+n+'.png'; o=Image.open(o2).convert('RGB') if os.path.exists(o2) else Image.new('RGB',(400,380),'white')
    f=Image.open(H+'h1/'+n+'_f.png').convert('RGB'); q=Image.open(H+'h1/'+n+'_q.png').convert('RGB') if os.path.exists(H+'h1/'+n+'_q.png') else Image.new('RGB',(400,380),'white')
    t=Image.new('RGB',(1600,400),'white')
    for i,im in enumerate((r,o,f,q)): t.paste(im.resize((400,380)),(400*i,20))
    ImageDraw.Draw(t).text((4,4),n+': Rick | old 2D card | 3D front | 3D 3/4',fill='black'); rows.append(t)
cols=2 if len(rows)>3 else 1; nr=(len(rows)+cols-1)//cols
S=Image.new('RGB',(1600*cols+10*(cols-1),400*nr),'white')
for i,t in enumerate(rows): S.paste(t,((i%cols)*1610,(i//cols)*400))
S.save(sys.argv[1],quality=86); print(S.size)
