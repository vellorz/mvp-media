import sys,os,json
sys.argv=['x','/tmp/af','gent']
exec(open('/home/user/mm/costumes16/audit/fullcast/fullcast.py').read().split("OUT = sys.argv[1]")[0])
sys.path.insert(0,'/home/user/mm/costumes16/fhair'); import fh16
fh16.apply(cast,force=True)
from PIL import Image, ImageDraw
WHO=os.environ.get('WHO','sailor'); c=cast.C[WHO]; ks=list(c['faces'])
def pick(*c_):
    for k in c_:
        if k in ks: return k
    return ks[0]
FK=[pick('neutral@F','neutral','deadpan'), pick('shout','angry','smile_open','surprise','smile'), pick('neutral@L2','deadpan@L2','smile@L2'), pick('neutral@R2','smile@R2','deadpan@R2')]
print(FK)
CEN=json.load(open('/home/user/fh_census/census.json'))['styles']; crops={s['style']:s['best']['crop_path'] for s in CEN}
ONLY=os.environ.get('ONLY'); styles=ONLY.split(',') if ONLY else fh16.STYLES()
cs=230; rows=[]
for st in styles:
    os.environ['FH16']=st
    row=Image.new('RGB',(cs*5,cs+18),(205,215,230)); d=ImageDraw.Draw(row)
    cp=crops.get(st)
    if cp: r=Image.open(cp).convert('RGB'); r.thumbnail((cs,cs)); row.paste(r,(0,0))
    for j,fk in enumerate(FK):
        h=cast.head(WHO,fk); PT=0 if h.height==1024 else X.pads(c)[0]
        h=h.crop((0,max(0,PT-60),1024,min(h.height,PT+1024+260))); h.thumbnail((cs,cs)); row.paste(h,(cs*(j+1),0),h)
    d.text((4,cs+3),st+'  (Rick '+fh16.load()[st]['src']+')',fill=(0,0,0)); rows.append(row)
os.environ.pop('FH16')
half=(len(rows)+1)//2
S=Image.new('RGB',(cs*5*2+20,half*(cs+18)),(255,255,255))
for i,r in enumerate(rows): S.paste(r,((i//half)*(cs*5+20),(i%half)*(cs+18)))
S.save(os.environ.get('OUTF','/home/user/fh16/sheet_v1.jpg'),quality=88)
