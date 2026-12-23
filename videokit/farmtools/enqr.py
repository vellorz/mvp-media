import json,os,shutil,sys
F='/mnt/project-files/mock-run-2026-12-22/farm/';film,o=sys.argv[1:3];B=f'/mnt/project-files/mock-run-2026-12-22/rebuild/blends/{film}/';os.makedirs(F+'blends/'+o,exist_ok=True)
q=json.load(open(F+'queue.json'));n=0
for r in sys.argv[3:]:
    p,a,b=r.split(':');a,b=int(a),int(b);shutil.copyfile(B+p+'.blend',F+f'blends/{o}/{p}.blend')
    for x in range(a,b,25):
        q['chunks'].append(dict(id=f'{o}_{p}_{x}',blend=f'blends/{o}/{p}.blend',out=o,frames=list(range(x,min(b,x+25))),pct=70)); n+=1
json.dump(q,open(F+'queue.json.tmp','w')); os.replace(F+'queue.json.tmp',F+'queue.json'); print('added',n)
