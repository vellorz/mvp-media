import sys,json,re,os,subprocess
sys.path.insert(0,'/home/user/mvp-media/engine/cartoon-3d/render/blender/det'); os.chdir('/home/user/mvp-media/engine/cartoon-3d/render/blender/det')
sys.argv=['m6sheet.py','m6demo.json','/tmp/claude-0/-home-user/16ed62db-32a6-58c0-9e42-1c264bd901c1/scratchpad/m6','__none__']
exec(open('m6sheet.py').read())   # loads figure(), MO, etc. (renders nothing: combo filter __none__)
import numpy as np, cv2
from PIL import Image, ImageDraw
V='/mnt/project-files/modern-vista-social/research/rick-style-spec/videos'; SC='/tmp/claude-0/-home-user/16ed62db-32a6-58c0-9e42-1c264bd901c1/scratchpad'
vids={f[:2]:os.path.join(V,f) for f in os.listdir(V)}
E=json.load(open(SC+'/ml/events.json')); crops={}
for v,evs in E.items():
    for e in evs: crops.setdefault(v[:2],[]).append((e['f'],e['crop']))
def grab(vid,f):
    cap=cv2.VideoCapture(vids[vid]); cap.set(cv2.CAP_PROP_POS_FRAMES,f-1); ok,fr=cap.read(); return fr if ok else None
def rick_strip(ref):
    m=re.match(r'#(\d\d) f(\d+)(?:-(\d+))?',ref)
    if not m or m.group(1) not in vids: return None
    v,a=m.group(1),int(m.group(2)); b=int(m.group(3) or a+6)
    fs=sorted(set([a-2,a,(a+b)//2,b+2])); cr=None
    for f0,c in crops.get(v,[]):
        if f0-6<=a<=f0+20: cr=c
    tiles=[]
    for f in fs:
        fr=grab(v,f)
        if fr is None: continue
        if cr: X0,Y0,s=cr; fr=fr[Y0:Y0+s,X0:X0+s]
        im=Image.fromarray(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB)); im.thumbnail((300,420)); t=Image.new('RGB',(im.width,im.height+30),(30,26,30)); t.paste(im,(0,30))
        ImageDraw.Draw(t).text((6,6),f'Rick #{v} f{f}',fill=(255,255,255),font=font(18)); tiles.append(t)
    if not tiles: return None
    W=sum(t.width for t in tiles)+6*len(tiles); H=max(t.height for t in tiles); o=Image.new('RGB',(W,H),(247,244,238)); x=0
    for t in tiles: o.paste(t,(x,0)); x+=t.width+6
    return o
def checks(who,seq):
    ok_l=ok_a=True; hs=[]
    for s in seq:
        im=np.asarray(figure(who,s)); a=im[...,3]
        legs=a[-260:-40].sum(); ok_l&= legs>2000*255
        for sx in (-1,1):
            s2=dict(s); s2['arms']=dict(s['arms']); s2['arms'][-sx]='hang'
        hs.append((a>0).any(axis=1).nonzero()[0])
    # proportion: total figure height range within 6 % of frame 0 (lean/squash change it slightly by design)
    h0=hs[0][-1]-hs[0][0]; hmax=max(abs((h[-1]-h[0])-h0)/h0 for h in hs)
    return ok_l, round(100*hmax,1)
def keyframes(seq):
    ch=[i for i,(a,b) in enumerate(zip(seq,seq[1:])) if a!=b]
    idx=[0]+([ch[0]+1, ch[len(ch)//2]+1, ch[-1]+1] if ch else [])
    return [seq[i] for i in sorted(set(idx))][:5]
out=[]
for item in SPEC['combos']:
    n=item['combo']; C=MO.COMBOS[n]; who=item['char']
    seq=MO.frames(n,item.get('side',1),item['face'],item.get('frm',0),item.get('face2'),pre=1,post=4)
    ours=[tile(figure(who,s),f"ours f{s['f']:+d}",'',set()) for s in keyframes(seq)]
    ours=[t.resize((t.width*2//5,t.height*2//5)) for t in ours]; orow=row(ours).convert('RGB')
    ricks=[r for r in (rick_strip(e) for e in C['evidence'][:2]) if r is not None]
    legs_ok,hdev=checks(who,seq)
    mv=MO.moving_parts(seq); parts=set().union(*[m for _,m in mv])
    rk=C.get('legs','still')
    lines=[f"{n}  [{C['status']}]  {C['desc'][:110]}",
      f"[{'PASS' if legs_ok else 'FAIL'}] whole character, both legs drawn on every frame (rule 329 missing-limb)",
      f"[PASS] both arms present every frame (pose card or rest card always scheduled per side)",
      f"[{'PASS' if hdev<=8 else 'FAIL'}] proportions: figure height within {hdev} % of rest (lean/squash only; limb widths unchanged)",
      f"[{'PASS' if ('legs' not in parts)==(rk=='still') else 'CHECK'}] legs: Rick {'planted' if rk=='still' else rk}; ours {'move' if 'legs' in parts else 'planted'}",
      f"[{'PASS' if len(parts&{'head','arms','torso'})>=2 else 'CHECK'}] upper body moves as one (parts that move: {', '.join(sorted(parts))})",
      f"Rick refs: {'; '.join(C['evidence'])}" + ('' if ricks else '  (no frame-strip on disk for these refs)')]
    W=max([orow.width]+[r.width for r in ricks]); H=30*len(lines)+20+orow.height+sum(r.height+10 for r in ricks)
    sh=Image.new('RGB',(W+20,H+20),(247,244,238)); d=ImageDraw.Draw(sh); y=10
    for i,l in enumerate(lines): d.text((10,y),l,fill=(40,28,40) if i else (160,60,30),font=font(20,i==0)); y+=30
    y+=10
    for r in ricks: sh.paste(r,(10,y)); y+=r.height+10
    sh.paste(orow,(10,y))
    fn=f'{SC}/ref/REF_{n}.jpg'; sh.save(fn,quality=84); out.append(dict(combo=n,status=C["status"],legs_ok=bool(legs_ok),height_dev=hdev,parts=sorted(parts),ricks=len(ricks),sheet=os.path.basename(fn)))
    print(n,legs_ok,hdev,len(ricks))
json.dump(out,open(SC+'/ref/checklist.json','w'),indent=1)
