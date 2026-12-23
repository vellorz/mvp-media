"""enqt.py A|B SET part ... : full-size chunks (1440x2560, 8 samples, jpg)"""
import json,os,shutil,sys
R='/mnt/project-files/mock-run-2026-12-22/'; F=R+'farm/'; film,o=sys.argv[1:3]; B=R+f'rebuild/blends/{film}/'; os.makedirs(F+'blends/'+o,exist_ok=True); P=json.load(open('/tmp/w/k%s/parts.json'%film)); q=json.load(open(F+'queue.json')); n=0
for p in sys.argv[3:]:
    a,b=P[p]; shutil.copyfile(B+p+'.blend',F+f'blends/{o}/{p}.blend')
    for x in range(a,b,12): q['chunks'].append(dict(id=f'{o}_{p}_{x}',blend=f'blends/{o}/{p}.blend',out=o,frames=list(range(x,min(b,x+12))),pct=100,w=1440,h=2560,spp=8,ext='jpg')); n+=1
json.dump(q,open(F+'queue.json.tmp','w')); os.replace(F+'queue.json.tmp',F+'queue.json'); print(film,'added',n)
