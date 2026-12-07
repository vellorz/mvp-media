"""Preview rick_outfits entries on a capsule torso with cast.py's u,v mapping + cylinder shade; sheet beside Rick crops."""
import json,sys,numpy as np
from PIL import Image,ImageDraw
O=json.load(open(sys.argv[1])); K=(30,22,28)
def torso(e):
    W,H=600,800; im=Image.new('RGBA',(W,H),(255,255,255,0)); gm=Image.new('L',(W,H),0)
    box=[110,80,490,740]; ImageDraw.Draw(gm).rounded_rectangle(box,170,fill=255)
    gx0,gy0,gx1,gy1=box; base=Image.new('RGBA',(W,H),tuple(e['base'])+(255,)); tl=Image.new('RGBA',(W,H),(0,0,0,0)); td=ImageDraw.Draw(tl)
    M=lambda q:(gx0+q[0]*(gx1-gx0),gy0+(0.07+0.93*q[1])*(gy1-gy0)); s=lambda v:v*0.5
    for e_ in e['details']:
        if 'poly' in e_: P_=[M(q) for q in e_['poly']]; td.polygon(P_,fill=tuple(e_['fill'])+(255,)); td.line(P_+P_[:1],fill=K,width=int(s(e_.get('ink',7))),joint='curve') if e_.get('ink',7) else None
        if 'line' in e_:
            P_=[M(q) for q in e_['line']]; w_=e_.get('w',0.02)*(gx1-gx0)
            if e_.get('ink',True): td.line(P_,fill=K,width=int(w_+5))
            td.line(P_,fill=tuple(e_['col'])+(255,),width=max(1,int(w_)))
        if 'dot' in e_:
            (u,v),r=e_['dot'],e_['r']*(gx1-gx0); x,y=M((u,v)); td.ellipse([x-r,y-r,x+r,y+r],fill=tuple(e_['fill'])+(255,),outline=K,width=int(s(e_.get('ink',6))))
    base.alpha_composite(tl); A=np.asarray(base).astype(float); u=(np.arange(W)-300)/190; f=1-0.24*np.clip((1-u)/2,0,1); A[...,:3]*=f[None,:,None]
    out=Image.new('RGBA',(W,H),(255,255,255,255)); out.paste(Image.fromarray(A.clip(0,255).astype(np.uint8)),(0,0),gm)
    ImageDraw.Draw(out).rounded_rectangle(box,170,outline=K,width=14); ImageDraw.Draw(out).ellipse([150,-260,450,110],fill=(252,246,244),outline=K,width=14)
    return out.convert('RGB')
pairs=json.loads(sys.argv[2]); tiles=[]
for k,ref in pairs:
    a=Image.open(ref).convert('RGB'); a=a.resize((int(a.width*400/a.height),400)); b=torso(O[k]).resize((300,400))
    t=Image.new('RGB',(a.width+b.width+6,420),'white'); t.paste(a,(0,0)); t.paste(b,(a.width+6,0)); tiles.append(t)
S=Image.new('RGB',(sum(t.width+16 for t in tiles),420),'white'); x=0
for t in tiles: S.paste(t,(x,0)); x+=t.width+16
S.save(sys.argv[3]); print(S.size)
