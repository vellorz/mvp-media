import json,glob,os,sys
sys.path.insert(0,'/home/user/rickcap'); import changes
for d in sorted(glob.glob('/home/user/cap/b/*/')):
    if not os.path.exists(d+'job.json') or os.path.exists(d+'changes.json'): continue
    j=json.load(open(d+'job.json'))
    R=changes.run(d,j['f0'],j['f1'],float(j.get('hw_px',150)))
    json.dump(R,open(d+'changes.json','w')); print(j['id'],len(R),flush=True)
