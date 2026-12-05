import json, sys
sys.path.insert(0,'/root/cc/src'); import cast
from PIL import Image, ImageDraw
K=(46,30,38)
def col(f): return K if f=='K' else tuple(f)
def draw(o):
    im=Image.new('RGBA',(1024,2300),(150,205,150,255)); d=ImageDraw.Draw(im)
    if 'torso' in o:
        x0,y0,x1,y1=180,940,844,2050   # torso box under the head (aspect from the trace)
        bx=o['torso_box_px']; asp=(bx[3]-bx[1])/(bx[2]-bx[0]); w=640; h=w*asp; x0=512-w/2; y0=930
        for p in o['torso']: d.polygon([(x0+q[0]*w,y0+q[1]*h) for q in p['pts']],fill=col(p['fill']))
    d.polygon(cast.EGG,fill=K); d.polygon(cast.EGG_IN,fill=(251,244,241))
    for p in cast.TRACES['neutral']['polys']: d.polygon([tuple(q) for q in p['pts']],fill=col(p['fill']))
    for L in ('fh','top'):
        for p in o.get(L,[]): d.polygon([tuple(q) for q in p['pts']],fill=col(p['fill']))
    return im
T=json.load(open(sys.argv[1])); ims=[]
for k,o in T.items():
    a=Image.open(f'/root/cc/chars/cut_{k}.png').convert('RGBA'); bg=Image.new('RGBA',a.size,(150,205,150,255)); bg.alpha_composite(a); a=bg; a.thumbnail((420,900))
    b=draw(o); b.thumbnail((420,900)); ims.append((a,b))
W=sum(a.width+b.width+20 for a,b in ims); H=max(max(a.height,b.height) for a,b in ims)
S=Image.new('RGB',(W,H),'white'); x=0
for a,b in ims: S.paste(a.convert('RGB'),(x,0)); S.paste(b.convert('RGB'),(x+a.width+5,0)); x+=a.width+b.width+20
S.save(sys.argv[2],quality=88)
