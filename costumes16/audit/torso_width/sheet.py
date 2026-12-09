import sys, os, json, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18); f2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
code='''
import sys, os
sys.path[:0]=['/root/cc/src','/home/user/mm/costumes16/sil','/home/user/mm/costumes16/shade']; os.chdir('/root/cc/src'); os.environ['SIL16CAP']='1'
import cast, sil16, shade16
sil16.apply(cast); shade16.apply(cast,force=True)
for n in ('teacher','gent','archivist'): cast.body(n).save('/home/user/c16/tw/card_%s_%s.png'%(n,os.environ.get('TAG')))
'''
for tag,env in (('before',{}),('after',{'SIL16W':'1'})):
    subprocess.run(['python3','-c',code],env=dict(os.environ,TAG=tag,**env),check=True)
HW=430
def card(n,tag):
    b=Image.open(f'card_{n}_{tag}.png').convert('RGBA'); a=np.array(b)[...,3]>100
    ys=[y for y in range(a.shape[0]) if a[y,400]]; top=ys[0]
    rows=[]
    for y in range(top,a.shape[0]):
        r=a[y]
        if not r[400]: break
        l=400
        while l>0 and r[l-1]: l-=1
        rr=400
        while rr<799 and r[rr+1]: rr+=1
        w=rr-l+1
        if rows and max(x[3] for x in rows)>0.5*HW and w<0.3*HW: break
        rows.append((y,l,rr,w))
    N=len(rows); sh=rows[int(.1*N)]; md=rows[int(.5*N)]; wd=max(rows[int(.5*N):int(.95*N)],key=lambda t:t[3])
    im=Image.new('RGBA',(800,1050+330),(236,232,226,255)); im.alpha_composite(b,(0,330)); d=ImageDraw.Draw(im)
    hb=330+top+10; d.ellipse([400-HW/2,hb-HW,400+HW/2,hb],fill=(250,246,242,255),outline=(38,22,30,255),width=14)
    for (y,l,r,w),c in ((sh,(0,200,0)),(md,(0,120,255)),(wd,(255,0,200))): d.line([(l,330+y),(r,330+y)],fill=c,width=6)
    im=im.convert('RGB').crop((100,0,700,330+rows[-1][0]+80)); im=im.resize((int(im.width*420/im.height),420))
    return im,(sh[3]/HW,md[3]/HW,wd[3]/HW)
R=json.load(open('rick_tw.json'))['stats']
rk={'regular':('v23_t37_a',(250,350,780,1300),'tophat23'),'round':('v13_t17.8_a',(300,480,900,1320),'police13'),'slim':('v23_t37_a',(0,780,250,1200),'small23')}
cols=[('regular','teacher'),('round','gent'),('slim','archivist')]
tiles=[]
for typ,n in cols:
    f,box,lab=rk[typ]; r=Image.open('/home/user/c16/cap/'+f+'.png').convert('RGB').crop(box); r=r.resize((int(r.width*420/r.height),420))
    b,vb=card(n,'before'); a,va=card(n,'after'); st=R[typ]
    W=r.width+b.width+a.width+20; t=Image.new('RGB',(W,560),'white'); d=ImageDraw.Draw(t)
    t.paste(r,(0,40)); t.paste(b,(r.width+10,40)); t.paste(a,(r.width+b.width+20,40))
    d.text((4,6),f"{typ}: Rick ({lab}) | ours {n} now | ours SIL16W",fill='black',font=F)
    d.text((4,470),f"Rick {typ} median (n={st['mid']['n']}): shoulder {st['shoulder']['med']:.2f}  mid {st['mid']['med']:.2f}  widest {st['widest']['med']:.2f} HW",fill='black',font=f2)
    d.text((4,492),f"ours now:  {vb[0]:.2f} / {vb[1]:.2f} / {vb[2]:.2f}",fill=(160,0,0),font=f2)
    d.text((4,514),f"SIL16W:    {va[0]:.2f} / {va[1]:.2f} / {va[2]:.2f}   (green = 10 % row, blue = 50 %, pink = widest)",fill=(0,110,0),font=f2)
    tiles.append(t)
S=Image.new('RGB',(max(t.width for t in tiles),560*len(tiles)+50),'white'); y=0
ImageDraw.Draw(S).text((6,6),"C16 torso width: Rick n=20 front adults vs ours (HW units)",fill='black',font=F); y=40
for t in tiles: S.paste(t,(0,y)); y+=560
S.save('/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-16-costumes/audit/c16_torso_width_v1.jpg',quality=90); print(S.size)
