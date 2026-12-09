import sys,os,json;sys.path[:0]=['/home/user/r31/gap-audit/kit/face2','/root/cc/src','/root/cc/kits/c16b','/root/cc/kits/faces154'];os.chdir('/root/cc/src')
import cast,face2
from PIL import Image,ImageDraw,ImageFont
RC='/mnt/project-files/modern-vista-social/research/rick-style-spec/expression-library/ref-crops/'
T=cast.TRACES; OUT=sys.argv[1]; KIND=sys.argv[2]; RD=sys.argv[3]; os.makedirs(OUT,exist_ok=True)
keys=sorted(set(f.split('__')[1].split('@')[0] for f in os.listdir(RD)))
try: fnt=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',22)
except Exception: fnt=ImageFont.load_default()
E='/mnt/project-files/modern-vista-social/research/rick-style-spec/expression-library/'
PK=json.load(open(E+'picks.json')); PICKS=PK['picks']; INF=PK.get('inferred',{})
ALLRC=os.listdir(RC)
def pick_src(k):
    for p in PICKS.get(k,[]):
        b=os.path.basename(p)[:-4]
        m=[f[:-4] for f in ALLRC if f.endswith('_'+b+'.png')]
        if m: return m[0]
    return None
def src_of(k):
    sp=face2.SPEC.get(k,{}); m=sp.get('mouth','tr'); out=[]
    for kk in [k]+([m.split(':',1)[1]] if m.startswith('tr:') else []):
        s=(T.get(kk) or {}).get('src')
        if s and os.path.exists(RC+s+'.png'): out.append((kk,s))
    if not out:
        ps=pick_src(k)
        if ps: out.append((k,ps))
    return out
CW,CH=300,380; rows=[]; meta=[]
for k in keys:
    ss=src_of(k)
    rk=Image.open(RC+ss[0][1]+'.png').convert('RGB') if ss else None
    cell=Image.new('RGB',(CW*3,CH+34),'white'); d=ImageDraw.Draw(cell)
    if rk: rk.thumbnail((CW-10,CH-10)); cell.paste(rk,((CW-rk.width)//2,34+(CH-rk.height)//2))
    else: d.text((20,160),'no Rick frame of this face:\n'+('INFERRED in the library' if k in INF else 'drawn from Rick parts')+'\n(eyes/brows/mouth shapes)',fill=(120,0,0),font=fnt)
    for j,a in enumerate(('F','L2')):
        p=f'{RD}/{KIND}__{k}@{a}.png'
        if os.path.exists(p): im=Image.open(p).convert('RGB').crop((105,150,315,435)).resize((CW-20, CH)); cell.paste(im,(CW*(j+1)+10,34))
    lab=f'{k}   Rick: '+(', '.join(s for _,s in ss) if ss else 'none (drawn)')
    d.text((8,4),lab,fill=(0,0,0),font=fnt); rows.append(cell); meta.append(dict(key=k,src=[s for _,s in ss]))
per=8
for i in range(0,len(rows),per):
    grp=rows[i:i+per]; S=Image.new('RGB',(CW*3*2,(CH+34)*((len(grp)+1)//2)),'white')
    for j,c in enumerate(grp): S.paste(c,((j%2)*CW*3,(j//2)*(CH+34)))
    S.save(f'{OUT}/faces_{i//per+1:02d}.jpg',quality=86)
json.dump(meta,open(f'{OUT}/faces_meta.json','w'),indent=0)
print('SHEETS',(len(rows)+per-1)//per,'keys',len(keys),'nosrc',sum(1 for m in meta if not m['src']))
