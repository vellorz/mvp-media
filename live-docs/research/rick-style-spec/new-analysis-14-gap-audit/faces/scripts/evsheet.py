"""Event verification sheets: each row = one event, crops from i-2 to i+n+2 (max 12), 80 px. usage: evsheet.py EVENTS.json FACESDIR OUTDIR SEED N"""
import json,sys,numpy as np,cv2,random,os
ev=json.load(open(sys.argv[1])); fd=sys.argv[2]; od=sys.argv[3]; os.makedirs(od,exist_ok=True)
random.seed(int(sys.argv[4])); smp=random.sample(range(len(ev)),int(sys.argv[5])); smp.sort(key=lambda k:(ev[k]['v'],ev[k]['t'],ev[k]['i']))
Z={}; rows=[]; meta=[]
for r,k in enumerate(smp):
    e=ev[k]
    if e['v'] not in Z: Z[e['v']]=np.load(f"{fd}/strips{e['v']}/crops.npz")
    z=Z[e['v']]; key=[x for x in z.files if x.startswith(f"t{e['t']:03d}_")][0]; c=z[key]
    a=max(0,e['i']-2); b=min(len(c),e['i']+e['n']+3, a+12)   # pair i = frames i,i+1
    tiles=[]
    for j in range(a,b):
        t=cv2.resize(c[j],(80,80)); 
        if e['i']<j<=e['i']+e['n']: cv2.rectangle(t,(0,0),(79,79),(0,0,255),2)
        tiles.append(t)
    tiles+= [np.zeros((80,80,3),np.uint8)]*(12-len(tiles))
    lab=np.zeros((80,90,3),np.uint8); cv2.putText(lab,f"{r}",(5,30),0,0.8,(255,255,255),2); cv2.putText(lab,f"{e['v']} n{e['n']}",(2,60),0,0.45,(200,200,200),1)
    rows.append(np.hstack([lab]+tiles)); meta.append(dict(row=r,**e))
for s in range(0,len(rows),10):
    cv2.imwrite(f"{od}/sheet{s//10}.jpg",np.vstack(rows[s:s+10]))
json.dump(meta,open(f"{od}/meta.json",'w'))
