"""face-motion test clip: Rick #04 8.0-11.3 + #22 10.2-12.9 (left) vs ours (right), 180 f, 2D composite of real cast cards"""
import sys, os, json, math, random
sys.path[:0]=['/root/fq','/root/cc/src','/root/cc/kits/c16b','/root/cc/kits/faces154']; os.chdir('/root/cc/src')
os.environ.setdefault('HAIR16','1'); os.environ.setdefault('GLASSES16','1')
import cast, hair16, glasses16, faces152, face2, facemotion as FM
from PIL import Image, ImageDraw, ImageFont
faces152.apply(cast, chars=tuple(cast.C)); hair16.apply(cast); glasses16.apply(cast); face2.apply(cast)
OUT=sys.argv[1]; MODE=sys.argv[2] if len(sys.argv)>2 else 'motion'   # 'motion' or 'static' (old behaviour: pops)
os.makedirs(OUT,exist_ok=True)
N=180
def words(spans):   # (start, n words, word len) -> word list; every 3rd word stressed
    out=[]
    for a,n in spans:
        f=a
        for i in range(n): L=random.Random(f).randint(6,10); out.append((f,f+L-1,i%3==1,True)); f+=L+random.randint(0,2)
    return out
random.seed(3)
CH=[dict(name='kidS',x=0.34,beats=[(0,'deadpan'),(48,'skeptical'),(96,'angry'),(138,'shout')],words=words([(8,4),(58,4),(104,3),(140,4)]),role='featured',seed=11),
    dict(name='womanS',x=0.66,beats=[(0,'neutral'),(66,'worried'),(146,'shock')],words=[],role='listener',seed=5)]
for c in CH:
    if MODE=='motion': c['frames'],c['head']=FM.plan(c['beats'],0,N-1,c['words'],seed=c['seed'],role=c['role'])
    else:
        fr=[];k=c['beats'][0][1]
        for f in range(N):
            for bf,bk in c['beats']:
                if bf<=f: k=bk
            fr.append((f,k,{}))
        # old pipeline talk: 3-shape x 3 f cycle (lib.lipsync before rule 575)
        for a,b,s,t in c['words']:
            for f in range(a,b+1): fr[f]=(f,fr[f][1],{'mix':{'mouth':('talk_D','talk_lens','talk_o')[(f//3)%3]}})
        c['frames']=fr; c['head']=[(f,0,0,0) for f in range(N)]
cache={}
def head(n,k,P):
    key=(n,k,json.dumps(P,sort_keys=True))
    if key not in cache: cache[key]=cast.head(n,k+'@F',P=dict(P))
    return cache[key]
bodies={c['name']:cast.body(c['name']) for c in CH}
rk=[f'/root/fq/rk/a_{i:03d}.png' for i in range(1,100)]+[f'/root/fq/rk/b_{i:03d}.png' for i in range(1,82)]
fnt=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
log=[]
for f in range(N):
    # camera: push-in 18 % over the clip + slow drift (FM1 R1)
    z=1.25*(1.0+0.18*f/N); dx=8*math.sin(f/37.0); dy=5*math.sin(f/53.0+1)
    W,H=540*2,960*2
    bg=Image.new('RGBA',(W,H),(0,0,0,255)); d=ImageDraw.Draw(bg)
    for y in range(H): d.line([(0,y),(W,y)],fill=(150+int(60*y/H),190-int(40*y/H),220-int(90*y/H),255))
    d.rectangle([0,int(H*0.40+335),W,H],fill=(176,128,84,255))
    for c in CH:
        _,k,P=c['frames'][f]; _,hx,hy,hr=c['head'][f]
        b=bodies[c['name']].resize((270,int(270*1050/800)))
        bx=int(W*c['x'])-135; by=int(H*0.40)
        bg.alpha_composite(b,(bx,by))
        h=head(c['name'],k,P); s=330/1024; h2=h.resize((int(h.width*s),int(h.height*s)))
        if hr: h2=h2.rotate(-hr,resample=Image.BICUBIC,expand=False)
        hx0=int(W*c['x']-h2.width/2+hx*s*1.0); hy0=int(by+30-(h.height-1024+940)*s+30+hy*s)
        bg.alpha_composite(h2,(hx0,hy0))
        log.append((f,c['name'],k,json.dumps(P,sort_keys=True)))
    cw,chh=W/z,H/z; cx,cy=W/2+dx*2,H*0.40+dy*2
    fr=bg.crop((int(cx-cw/2),int(cy-chh*0.42),int(cx+cw/2),int(cy+chh*0.58))).resize((540,960),Image.LANCZOS).convert('RGB')
    S=Image.new('RGB',(1080,960)); S.paste(Image.open(rk[min(f,len(rk)-1)]).convert('RGB'),(0,0)); S.paste(fr,(540,0))
    dd=ImageDraw.Draw(S); dd.text((8,8),'RICK #04 / #22',fill='white',font=fnt,stroke_width=2,stroke_fill='black')
    dd.text((548,8),'OURS face2 + motion' if MODE=='motion' else 'OURS before (pops)',fill='white',font=fnt,stroke_width=2,stroke_fill='black')
    dd.text((548,930),f'f{f}',fill='white',font=fnt,stroke_width=2,stroke_fill='black')
    S.save(f'{OUT}/c_{f:03d}.png')
json.dump(log,open(f'{OUT}/log.json','w'))
print('unique cards',len(cache))
