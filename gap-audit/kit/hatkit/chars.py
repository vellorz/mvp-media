import csv,subprocess,glob,os,re,json
from PIL import Image, ImageDraw
A='/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-14-gap-audit/motion/catalog/ALL.tsv'
rows=[r for r in csv.reader(open(A),delimiter='\t') if len(r)>4]
seen={}; 
for r in rows:
    v=r[0]; who=re.sub(r'\s*\(.*?\)','',r[3]).strip().lower()
    who=re.split(r',| on | in | at | with | carrying | holding ',who)[0].strip()
    k=(v,who); good=len(r)>9 and r[9].startswith('yes')
    if k not in seen or (good and not seen[k][2]): seen[k]=(float(r[1]),r[3],good)
os.makedirs('ch',exist_ok=True); out=[]
for (v,who),(t,desc,g) in sorted(seen.items()):
    mp=glob.glob(f'/root/gap/rick/{v}_*.mp4')
    if not mp: continue
    fn=f"ch/{v}_{re.sub('[^a-z0-9]+','_',who)[:30]}.jpg"
    if not os.path.exists(fn): subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t+0.3),'-i',mp[0],'-frames:v','1','-vf','scale=360:640',fn])
    out.append(dict(v=v,who=who,t=t,desc=desc,img=fn))
json.dump(out,open('chars.json','w'),indent=0); print(len(out))
by={}
for o in out: by.setdefault(o['v'],[]).append(o)
for v,L in by.items():
    cols=8; rows_=(len(L)+cols-1)//cols; sh=Image.new('RGB',(360*cols,(640+30)*rows_),'white'); d=ImageDraw.Draw(sh)
    for i,o in enumerate(L):
        if not os.path.exists(o['img']): continue
        x=(i%cols)*360; y=(i//cols)*670; sh.paste(Image.open(o['img']),(x,y+30)); d.text((x+4,y+4),f"{i} {o['who'][:40]} @{o['t']}",fill=(0,0,0))
    sh.save(f'chsheet_{v}.jpg',quality=80)
