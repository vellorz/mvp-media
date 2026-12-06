"""Hand-label sheets: per selected valid track, all valid-run frames, 12 per row at 90 px, row label = local frame no.
usage: labelsheets.py FACESDIR VALID.json OUTDIR PERVID MAXFR VID...   writes sheetNN.jpg + index.json"""
import numpy as np,cv2,json,sys,os
fd,vf,od=sys.argv[1],sys.argv[2],sys.argv[3]; per,maxfr=int(sys.argv[4]),int(sys.argv[5]); os.makedirs(od,exist_ok=True)
V=json.load(open(vf)); idx=[]; rows=[]
def longest(ok):
    best=(0,0); s=None
    for i,o in enumerate(ok+[False]):
        if o and s is None: s=i
        if not o and s is not None:
            if i-s>best[1]-best[0]: best=(s,i)
            s=None
    return best
for v in sys.argv[6:]:
    z=np.load(f"{fd}/strips{v}/crops.npz")
    cand=sorted(((longest(o),k) for k,o in V[v].items()),key=lambda x:-(x[0][1]-x[0][0]))[:per]
    for (a,b),k in cand:
        if b-a<20: continue
        b=min(b,a+maxfr); c=z[k]
        for r0 in range(a,b,12):
            tiles=[cv2.resize(c[j],(90,90)) for j in range(r0,min(b,r0+12))]
            tiles+=[np.full((90,90,3),40,np.uint8)]*(12-len(tiles))
            lab=np.zeros((90,110,3),np.uint8); cv2.putText(lab,f"{v}{k[:4]}",(4,30),0,0.6,(255,255,255),2); cv2.putText(lab,f"f{r0}",(4,65),0,0.7,(0,255,255),2)
            rows.append(np.hstack([lab]+tiles))
        rows.append(np.full((8,110+90*12,3),(0,0,160),np.uint8)); idx.append(dict(v=v,k=k,a=a,b=b))
sh=[]; cur=[]; h=0
for r in rows:
    cur.append(r); h+=r.shape[0]
    if h>=720: sh.append(cur); cur=[]; h=0
if cur: sh.append(cur)
for i,s in enumerate(sh): cv2.imwrite(f"{od}/sheet{i:02d}.jpg",np.vstack(s),[cv2.IMWRITE_JPEG_QUALITY,88])
json.dump(idx,open(f"{od}/index.json",'w')); print(len(idx),'tracks',len(sh),'sheets',sum(i['b']-i['a'] for i in idx),'frames')
