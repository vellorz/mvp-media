from PIL import Image,ImageDraw
S=1024;K=(18,14,12,255)
def base():
    im=Image.new('RGBA',(S,S),(0,0,0,0));return im,ImageDraw.Draw(im)
def eyes(d,kind,cx=512,cy=470,gap=150):
    for sx in(-1,1):
        x=cx+sx*gap
        if kind=='dot': d.ellipse([x-30,cy-38,x+30,cy+38],fill=K)
        elif kind=='wide': d.ellipse([x-58,cy-58,x+58,cy+58],fill=(255,255,255,255),outline=K,width=16);d.ellipse([x-22,cy-22,x+22,cy+22],fill=K)
        elif kind=='squeeze': d.line([x-45*sx,cy-35,x+40*sx,cy],fill=K,width=22); d.line([x+40*sx,cy,x-45*sx,cy+35],fill=K,width=22)
        elif kind=='half': d.chord([x-40,cy-40,x+40,cy+40],0,180,fill=K);d.line([x-50,cy,x+50,cy],fill=K,width=18)
        elif kind=='happy': d.arc([x-55,cy-30,x+55,cy+60],200,340,fill=K,width=20)
        elif kind=='closed': d.line([x-50,cy+5,x+50,cy+5],fill=K,width=20)
def brows(d,kind,cx=512,cy=360,gap=150):
    for sx in(-1,1):
        x=cx+sx*gap
        if kind=='flat': d.line([x-60,cy,x+60,cy],fill=K,width=26)
        elif kind=='angry': d.line([x-60*sx,cy-25,x+60*sx,cy+25],fill=K,width=28)
        elif kind=='up': d.line([x-60,cy-30,x+60,cy-30],fill=K,width=24)
        elif kind=='raise': 
            yy=cy-(55 if sx>0 else 0); d.line([x-60,yy+(10 if sx<0 else -10),x+60,yy],fill=K,width=26)
def mouth(d,kind,cx=512,cy=700):
    if kind=='line': d.line([cx-60,cy,cx+60,cy],fill=K,width=20)
    elif kind=='smirk': d.arc([cx-90,cy-80,cx+70,cy+30],20,110,fill=K,width=20)
    elif kind=='grit':
        d.rounded_rectangle([cx-110,cy-45,cx+110,cy+45],20,fill=(255,255,255,255),outline=K,width=16)
        for i in range(-2,3): d.line([cx+i*40,cy-45,cx+i*40,cy+45],fill=K,width=10)
        d.line([cx-110,cy,cx+110,cy],fill=K,width=10)
    elif kind=='O': d.ellipse([cx-45,cy-55,cx+45,cy+55],fill=(90,20,25,255),outline=K,width=16)
    elif kind=='laugh':
        d.chord([cx-120,cy-90,cx+120,cy+110],0,180,fill=(110,25,30,255),outline=K,width=16)
        d.rectangle([cx-95,cy+12,cx+95,cy+40],fill=(255,255,255,255))
        d.ellipse([cx-45,cy+50,cx+45,cy+95],fill=(220,90,100,255))
    elif kind=='smile': d.arc([cx-90,cy-70,cx+90,cy+50],25,155,fill=K,width=20)
def stache(d,cx=512,cy=615):
    d.chord([cx-150,cy-40,cx+5,cy+70],180,360,fill=K);d.chord([cx-5,cy-40,cx+150,cy+70],180,360,fill=K)
def blush(d):
    for x in(330,694): d.ellipse([x-70,560,x+70,610],fill=(240,120,130,150))
def sweat(d): d.polygon([(800,250),(770,330),(830,330)],fill=(120,190,255,255));d.ellipse([768,300,832,362],fill=(120,190,255,255),outline=K,width=8)
F={
 'w_neutral':dict(e='dot',b='flat',m='line',st=1),
 'w_effort':dict(e='squeeze',b='angry',m='grit',st=1),
 'w_impact':dict(e='wide',b='up',m='O',st=1,sw=1),
 'w_proud':dict(e='half',b='raise',m='smirk',st=1),
 'w_blink':dict(e='closed',b='flat',m='line',st=1),
 'g_neutral':dict(e='dot',b='flat',m='smile'),
 'g_smug':dict(e='half',b='raise',m='smirk'),
 'g_laugh':dict(e='happy',b='up',m='laugh',bl=1),
 'g_blink':dict(e='closed',b='flat',m='smile'),
 'g_wink':dict(e='wink',b='raise',m='smirk'),
}
for k,v in F.items():
    im,d=base()
    if v['e']=='wink':
        d.line([512-150-50,475,512-150+50,475],fill=K,width=20); d.ellipse([512+150-30,470-38,512+150+30,470+38],fill=K)
    else: eyes(d,v['e'])
    brows(d,v['b']);
    if v.get('st'): stache(d)
    mouth(d,v['m'])
    if v.get('bl'): blush(d)
    if v.get('sw'): sweat(d)
    im.save(f'/root/proof/tex/{k}.png')
# preview
ims=[Image.open(f'/root/proof/tex/{k}.png') for k in F]
pv=Image.new('RGBA',(256*len(ims),256),(250,246,236,255))
for i,im in enumerate(ims): pv.alpha_composite(im.resize((256,256)),(256*i,0))
pv.convert('RGB').save('/root/proof/faces_preview.jpg')
