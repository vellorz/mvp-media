"""Sheets for events {v,k,i,n,type}: row = frames i-1 .. i+n+2 (max 14), 80 px. usage: evsheet2.py EV.json FACESDIR OUTDIR TYPE SEED N"""
import json,sys,numpy as np,cv2,random,os
E=json.load(open(sys.argv[1])); E=E['ev'] if isinstance(E,dict) else E
fd,od,ty=sys.argv[2],sys.argv[3],sys.argv[4]; os.makedirs(od,exist_ok=True)
E=[e for e in E if e['type']==ty]; random.seed(int(sys.argv[5])); smp=random.sample(E,min(int(sys.argv[6]),len(E)))
Z={}; rows=[]
for r,e in enumerate(smp):
    if e['v'] not in Z: Z[e['v']]=np.load(f"{fd}/strips{e['v']}/crops.npz")
    c=Z[e['v']][e['k']]; a=max(0,e['i']-1); b=min(len(c),e['i']+e['n']+3,a+14)
    tiles=[cv2.resize(c[j],(80,80)) for j in range(a,b)]
    for t,j in zip(tiles,range(a,b)):
        if e['i']<j<=e['i']+e['n']: cv2.rectangle(t,(0,0),(79,79),(0,0,255),2)
    tiles+=[np.zeros((80,80,3),np.uint8)]*(14-len(tiles))
    lab=np.zeros((80,70,3),np.uint8); cv2.putText(lab,str(r),(5,30),0,0.8,(255,255,255),2); cv2.putText(lab,f"{e['v']} {e['n']}",(2,60),0,0.45,(200,200,200),1)
    rows.append(np.hstack([lab]+tiles))
for s in range(0,len(rows),12): cv2.imwrite(f"{od}/{ty}{s//12}.jpg",np.vstack(rows[s:s+12]))
print(len(rows))
