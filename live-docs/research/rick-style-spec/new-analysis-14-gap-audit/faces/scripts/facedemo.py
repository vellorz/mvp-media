"""Side-by-side face timing demo from a Rick-cast traced face: left = our rig now (blink every 34 f, 2 f pop; lipsync 3 shapes x 3 f),
right = proposed PF1-PF3 (faces_rick.blink_plan / talk_plan). usage: facedemo.py TRACES.json FACE OUTDIR"""
import json,sys,os,numpy as np
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,'/root/mm/gap-audit/kit'); import faces_rick as F
T=json.load(open(sys.argv[1]))[sys.argv[2]]; od=sys.argv[3]; os.makedirs(od,exist_ok=True)
P=[np.array(p['pts'],float) for p in T['polys']]; C=[p.mean(0) for p in P]
mouth=max(range(len(P)),key=lambda i:C[i][1]); eyes=sorted([i for i in range(len(P)) if i!=mouth],key=lambda i:-C[i][1])[:2]
hw=T['head_w_px']; ex=np.mean([C[i][0] for i in eyes]); ey=np.mean([C[i][1] for i in eyes]); cen=np.array([ex,ey+0.12*hw]); S=300/hw
font=ImageFont.truetype('/root/gap/kit/fonts/Poppins-Bold.ttf',22)
def draw(eye,mo,label):
    im=Image.new('RGB',(400,460),(90,130,170)); d=ImageDraw.Draw(im); o=np.array([200,250])
    d.ellipse([o[0]-150-7,o[1]-140-7,o[0]+150+7,o[1]+140+7],fill=(20,16,14)); d.ellipse([o[0]-150,o[1]-140,o[0]+150,o[1]+140],fill=(253,244,243))
    for i in eyes:
        q=(P[i]-C[i])*[1,eye]+C[i]; q=(q-cen)*S+o
        if eye<0.2: d.line([(q[:,0].min(),q[:,1].mean()),(q[:,0].max(),q[:,1].mean())],fill=(20,16,14),width=7)
        else: d.polygon([tuple(x) for x in q],fill=(20,16,14))
    m=(C[mouth]-cen)*S+o; w=np.ptp(P[mouth][:,0])*S*0.8; h=max(5,np.ptp(P[mouth][:,1])*S*(0.35+2.4*mo))
    d.ellipse([m[0]-w/2,m[1]-h/2,m[0]+w/2,m[1]+h/2],fill=(60,10,12),outline=(20,16,14),width=4)
    d.text((200,20),label,fill=(255,255,255),font=font,anchor='mt'); return im
N=150; TALK=(70,140)
# current rig
cur_e={34:0.0,35:0.0}; cur_m={}
for f in range(TALK[0],TALK[1]+1): cur_m[f]=[0.15,1.0,0.55][((f-TALK[0])//3)%3]
# proposed
st={'open':1.0,'half':0.5,'closed':0.0}; pe={}
for f,s in F.blink_plan(0,69,seed=10,close=True): pe[f]=st[s]
tp=F.talk_plan([TALK],seed=4,levels=6); pm={f:v/5 for f,v in tp.items()}
pb=F.blink_plan(TALK[1]+1,N-1,seed=2,close=True)
for f,s in pb: pe[f]=st[s]
for f in range(N):
    a=draw(cur_e.get(f,1.0),cur_m.get(f,0.0),'our rig now'); b=draw(pe.get(f,1.0),pm.get(f,0.0),'Rick timing')
    im=Image.new('RGB',(800,500),(30,30,30)); im.paste(a,(0,0)); im.paste(b,(400,0))
    ImageDraw.Draw(im).text((400,470),f"frame {f:3d}   "+('talking' if TALK[0]<=f<=TALK[1] else 'listening'),fill=(255,255,0),font=font,anchor='mt')
    im.save(f'{od}/f{f:04d}.png')
print('proposed blinks',sorted(pe.items())[:20])
