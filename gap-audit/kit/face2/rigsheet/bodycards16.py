# python3 bodycards16.py NAMES.txt OUTDIR  -> every non-head card in the list, drawn with the approved Dec 9 stack
# (faces152, hat3d_rick.strip, role16, body16, STYLE16 switches, hair16, glasses16, face2, fh16, depth16 last). Same file names.
import sys,os,re
for k,v in dict(SIL16CAP='1',SIL16W='shoulder',RULE674='1',SHADE16='1',FABRIC16='1',DETAIL16='1',LEGINK16='1',BEAN16='1',HAIR16='1',GLASSES16='1').items(): os.environ.setdefault(k,v)
C16='/home/user/r31/costumes16/'
sys.path[:0]=['/home/user/r31/gap-audit/kit/face2','/root/cc/src','/root/cc/kits/c16b','/root/cc/kits/faces154',C16+'hats',C16+'roles',C16+'fhair',C16+'sil',C16+'shade',C16+'fabric',C16+'outfits',C16+'limbs',C16+'depth','/home/user/r31/gap-audit/kit']
os.chdir('/root/cc/src')
import cast,hair16,glasses16,faces152,face2,hat3d_rick,role16,body16,fh16,sil16,shade16,fabric16,details16,legink16,depth16
faces152.apply(cast,chars=tuple(cast.C)); hat3d_rick.strip(cast); role16.apply(cast); body16.apply(cast)
sil16.apply(cast); shade16.apply(cast); fabric16.apply(cast); details16.apply(cast.X); legink16.apply(cast)
import bean16; bean16.apply(cast)   # Dec 10 Rick bean torso (BEAN16=1 default)
sys.path.insert(0,C16+'walk'); import walk16; walk16.apply(cast)
sys.path.insert(0,'/home/user/r31/costumes16/views'); import view16; os.environ.setdefault('VIEW16','1'); view16.apply(cast)   # rule 673 3/4 grammar (was missing from STYLE16)
hair16.apply(cast); glasses16.apply(cast); face2.apply(cast); fh16.apply(cast,force=True); depth16.apply(cast)
import poses_g61 as PG
import seam16
if os.environ.get('SEAM16','1')=='1': seam16.apply_legs(cast,PG)   # Dec 11: no pale joint ticks on diagonal leg cards (leg functions only)
from PIL import Image
names=[l.strip() for l in open(sys.argv[1]) if l.strip()]; O=sys.argv[2]; os.makedirs(O,exist_ok=True)
ONLY=os.environ.get('ONLY','').split(',') if os.environ.get('ONLY') else None
kinds=sorted(cast.C,key=len,reverse=True); bad=[]
def make(n,s):
    if s=='body': return cast.body(n)
    m=re.fullmatch(r'bodyw(\d)',s)
    if m: return cast.body(n,int(m.group(1)))
    if s=='btop': return cast.split_body(n)[0]
    if s=='blegs': return cast.split_body(n)[1]
    m=re.fullmatch(r'blegsw(\d)',s)
    if m: return cast.split_body(n,int(m.group(1)))[1]
    if s=='btopback': return cast.turn_top(n,180)
    m=re.fullmatch(r'btop(q|qb)([RL])',s)
    if m: t=cast.TOP_TURNS[m.group(1)]; return cast.turn_top(n,t if m.group(2)=='R' else -t)
    if s in('blegsturnR','blegsturnL'): return cast.turned_legs(n,'turn',1 if s[-1]=='R' else -1)
    if s=='blegsback': return cast.turned_legs(n,'back')
    m=re.fullmatch(r'blegswalk([RL])(\d)',s)
    if m: return cast.walk_legs(n,int(m.group(2)),1 if m.group(1)=='R' else -1)
    m=re.fullmatch(r'blegsrun([RL])(\d)',s)
    if m: return cast.run_legs(n,int(m.group(2)),1 if m.group(1)=='R' else -1)
    m=re.fullmatch(r'blegswk([RLF])([a-z]+)(\d+)',s)
    if m: return cast.walk2_legs(n,m.group(2),int(m.group(3)),m.group(1))
    m=re.fullmatch(r'blegsP([a-z]+)([RL])',s)
    if m: return PG.pose_legs(n,m.group(1),1 if m.group(2)=='R' else -1)
    if s=='bodysit': return cast.bodysit(n)
    mir=s.endswith('_L'); b=s[:-2] if mir else s
    im=None
    if b=='arm': im=cast.arm(n)
    elif b=='armS': im=cast.arm(n,straight=4)
    elif b.startswith('arm_pose_'): return None
    elif b.startswith('arm_'): im=cast.arm(n,b[4:])
    elif b=='hand': im=cast.arm(n,None,raw=True)
    elif b=='hand_open': return 'OPEN'
    elif b=='hand_point': return 'POINT'
    elif b.startswith('hand_'): im=cast.arm(n,b[5:],raw=True)
    if im is None: return None
    return im.transpose(Image.FLIP_LEFT_RIGHT) if mir else im
for fn in names:
    k=next((k for k in kinds if fn.startswith(k+'_')),None)
    if k is None or (ONLY and k not in ONLY): continue
    s=fn[len(k)+1:-4]; p=f'{O}/{fn}'
    if os.path.exists(p): continue
    try:
        im=make(k,s)
        if im=='OPEN':   # lib._open_hand_tex: plain bigger mitten (rule 607), unchanged by costume
            from PIL import ImageDraw
            im=Image.new('RGBA',(400,900),(0,0,0,0)); d=ImageDraw.Draw(im); K=(30,22,30,255); d.ellipse([162,674,238,750],fill=K); d.ellipse([150,662,250,762],fill=K)
            if s.endswith('_L'): im=im.transpose(Image.FLIP_LEFT_RIGHT)
        if im=='POINT':  # Rick #04 f343/f405 point: plain mitten + one index-finger capsule along the arm line (Dec 11, faces thread)
            from PIL import ImageDraw
            im=Image.new('RGBA',(400,900),(0,0,0,0)); d=ImageDraw.Draw(im); K=(30,22,30,255)
            d.ellipse([158,650,242,734],fill=K); d.rounded_rectangle([183,690,217,808],radius=17,fill=K)
            if s.endswith('_L'): im=im.transpose(Image.FLIP_LEFT_RIGHT)
        if im is None: bad.append(fn); continue
        im.save(p)
    except Exception as e: bad.append(fn+' '+repr(e)[:100])
print('DONE',len(names),'bad',len(bad)); [print('BAD',b) for b in bad]
