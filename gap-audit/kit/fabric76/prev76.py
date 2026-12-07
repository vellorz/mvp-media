"""prev.py + G76 finish layer (vgrad, folds, patterns) -> sheet Rick | ours G70 | ours G76; prints lap/pattern metrics."""
import json,sys,numpy as np,cv2
from PIL import Image,ImageDraw
sys.path.insert(0,'/root/g61/fab'); import fabric76 as FB
O=json.load(open('/root/g61/outfit/u70/outfits_g70.json')); F=json.load(open('/root/g61/fab/finish76.json')); K=(30,22,28)
def torso(e,fin=None):
    W,H=600,800; im=Image.new('RGBA',(W,H),(255,255,255,0)); gm=Image.new('L',(W,H),0)
    box=[110,80,490,740]; ImageDraw.Draw(gm).rounded_rectangle(box,170,fill=255)
    gx0,gy0,gx1,gy1=box; Wt=gx1-gx0; base=Image.new('RGBA',(W,H),tuple(e['base'])+(255,))
    M=lambda q:(gx0+q[0]*(gx1-gx0),gy0+(0.07+0.93*q[1])*(gy1-gy0)); s=lambda v:v*0.5
    adds=(fin or {}).get('add',[])
    for a in adds:   # base patterns under the details
        if a.get('pattern') and a['region']=='base': base.alpha_composite(FB.pattern_layer((W,H),[M(q) for q in [[0,0],[1,0],[1,1],[0,1]]],tuple(FB.shade(a.get('on',e['base']),-9))+(255,),a,Wt))
    def draw_details(dets):
        tl=Image.new('RGBA',(W,H),(0,0,0,0)); td=ImageDraw.Draw(tl)
        for e_ in dets:
            if 'poly' in e_: P_=[M(q) for q in e_['poly']]; td.polygon(P_,fill=tuple(e_['fill'])+(255,)); td.line(P_+P_[:1],fill=K,width=int(s(e_.get('ink',7))),joint='curve') if e_.get('ink',7) else None
            if 'line' in e_:
                P_=[M(q) for q in e_['line']]; w_=e_.get('w',0.02)*(gx1-gx0)
                if e_.get('ink',True): td.line(P_,fill=K,width=int(w_+5))
                td.line(P_,fill=tuple(e_['col'])+(255,),width=max(1,int(w_)))
            if 'dot' in e_:
                (u,v),r=e_['dot'],e_['r']*(gx1-gx0); x,y=M((u,v)); td.ellipse([x-r,y-r,x+r,y+r],fill=tuple(e_['fill'])+(255,),outline=K,width=int(s(e_.get('ink',6))))
        base.alpha_composite(tl)
    D=e['details']; cuts=sorted(set(a['over'] for a in adds if 'over' in a)); i0=0
    for c in cuts:
        draw_details(D[i0:c+1]); i0=c+1
        for a in adds:
            if a.get('over')==c: base.alpha_composite(FB.pattern_layer((W,H),[M(q) for q in a['region']],tuple(FB.shade(a.get('on',e['base']),-9))+(255,),a,Wt))
    draw_details(D[i0:])
    fl=Image.new('RGBA',(W,H),(0,0,0,0)); fd=ImageDraw.Draw(fl)
    for a in adds:
        if a.get('pattern') and a['region']!='base' and 'over' not in a: base.alpha_composite(FB.pattern_layer((W,H),[M(q) for q in a['region']],tuple(FB.shade(a.get('on',e['base']),-9))+(255,),a,Wt))
        if 'fold' in a:
            P=[M(q) for q in a['fold']]; col=tuple(a.get('col') or FB.shade(e['base'],-14))+(255,)
            fd.line(P,fill=col,width=max(2,int(a.get('w',0.008)*Wt)),joint='curve')
    fl=fl.filter(__import__('PIL.ImageFilter',fromlist=['x']).GaussianBlur(1.2)); base.alpha_composite(fl)
    A=np.asarray(base).astype(float); u=(np.arange(W)-300)/190; f=1-0.24*np.clip((1-u)/2,0,1); A[...,:3]*=f[None,:,None]
    if fin and fin.get('vgrad'):
        v=np.clip((np.arange(H)-gy0)/(gy1-gy0),0,1); g=1-fin['vgrad']/60.0*v**1.5; A[...,:3]*=g[:,None,None]
    out=Image.new('RGBA',(W,H),(255,255,255,255)); out.paste(Image.fromarray(A.clip(0,255).astype(np.uint8)),(0,0),gm)
    ImageDraw.Draw(out).rounded_rectangle(box,170,outline=K,width=14); ImageDraw.Draw(out).ellipse([150,-260,450,110],fill=(252,246,244),outline=K,width=14)
    return out.convert('RGB')
def metric(im):   # torso.py metric on the upper-torso patch (head r=150 at cy=-75)
    g=cv2.cvtColor(np.asarray(im),cv2.COLOR_RGB2GRAY); p=g[140:300,190:410]
    lab=cv2.cvtColor(np.asarray(im)[140:300,190:410],cv2.COLOR_RGB2LAB).astype(float); L=lab[...,0]*100/255
    Lb=cv2.GaussianBlur(L,(0,0),max(2,p.shape[1]/8)); hi=float(np.std(L-Lb)); lap=float(np.abs(cv2.Laplacian(cv2.resize(p,(64,64)).astype(np.float32),cv2.CV_32F)).mean())
    return lap,hi
REF={'cowboy':'cowboy','gunslinger':'gunslinger','conductor':'conductor','pirate_capt':'pirate','captain_navy':'captain','chef':'chef','farmer':'farmer','sailor_stripe':'sailor','priest':'priest','knight':'knight','king_red':'redking','king_teal':'tealking','blacksmith':'blacksmith'}
tiles=[];rows=[]
for k in O:
    a=Image.open(f'/root/g61/outfit/u70/r_{REF[k]}.png').convert('RGB'); a=a.resize((int(a.width*400/a.height),400))
    b0=torso(O[k]); b1=torso(O[k],F.get(k)); m0=metric(b0); m1=metric(b1); rows.append((k,m0,m1))
    t=Image.new('RGB',(a.width+612,430),'white'); t.paste(a,(0,0)); t.paste(b0.resize((300,400)),(a.width+6,0)); t.paste(b1.resize((300,400)),(a.width+312,0))
    ImageDraw.Draw(t).text((a.width+10,405),f'G70 lap {m0[0]:.1f}',fill=(0,0,0)); ImageDraw.Draw(t).text((a.width+316,405),f'G76 lap {m1[0]:.1f}',fill=(0,0,0)); tiles.append(t)
for r in rows: print(f'{r[0]:14s} G70 lap {r[1][0]:5.1f} hi {r[1][1]:4.1f} | G76 lap {r[2][0]:5.1f} hi {r[2][1]:4.1f}')
cols=4; Wd=max(t.width for t in tiles)+10; S=Image.new('RGB',(Wd*cols,440*((len(tiles)+cols-1)//cols)),'white')
for i,t in enumerate(tiles): S.paste(t,((i%cols)*Wd,(i//cols)*440))
S.save(sys.argv[1],quality=85)
