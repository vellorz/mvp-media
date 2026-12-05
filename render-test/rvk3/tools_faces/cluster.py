# cluster scanned Rick faces, compare with our 41 traces, sheet the novel ones
import json, numpy as np, sys
from PIL import Image, ImageDraw
from scipy import ndimage
O='/root/cc/faces'; rows=json.load(open(O+'/faces.json'))
def blur(m): return ndimage.gaussian_filter(m.astype(float),1.5)
def vec(m):
    b=blur(m).ravel(); b=b-b.mean(); n=np.linalg.norm(b); return b/n if n>0 else b
M=[np.unpackbits(np.array(r['d'],dtype=np.uint8))[:2304].reshape(48,48) for r in rows]
V=np.array([vec(m) for m in M])
# trace masks
T=json.load(open('/root/cc/src/rick_face_traces.json')); TV=[];TN=[]
for k,e in T.items():
    im=Image.new('L',(480,480),0); dr=ImageDraw.Draw(im)
    P=[p for p in e['polys'] if p.get('fill')=='K']
    if not P: continue
    xs=[q[0] for p in P for q in p['pts']]; ys=[q[1] for p in P for q in p['pts']]
    # head frame: assume traces in a 1000 box; map 0..1000 -> 0..480
    for p in P: dr.polygon([(q[0]*480/1024,q[1]*480/1024) for q in p['pts']],fill=255)
    m=np.asarray(im.resize((48,48)))>60; TV.append(vec(m)); TN.append(k)
TV=np.array(TV)
sim_t=V@TV.T; best=sim_t.argmax(1); bests=sim_t.max(1)
# greedy clustering on big enough heads
order=sorted(range(len(rows)),key=lambda i:-rows[i]['w'])
cl=[]; lab=-np.ones(len(rows),int)
for i in order:
    if rows[i]['w']<90: continue
    if cl:
        s=V[[c[0] for c in cl]]@V[i]; j=s.argmax()
        if s[j]>0.80: cl[j].append(i); lab[i]=j; continue
    cl.append([i]); lab[i]=len(cl)-1
info=[]
for j,c in enumerate(cl):
    r=c[0]; vids=sorted(set(rows[i]['f'].split('/')[-2] for i in c))
    info.append(dict(c=j,rep=r,n=len(c),vids=vids,near=TN[best[r]],sim=float(bests[r])))
json.dump(info,open(O+'/an/clusters.json','w'))
nov=[x for x in info if x['sim']<float(sys.argv[1] if len(sys.argv)>1 else 0.6)]
print(len(rows),'faces',len(cl),'clusters',len(nov),'novel')
# sheets of novel reps, 8x6 per sheet
from PIL import ImageFont
for s in range(0,len(nov),48):
    sh=Image.new('RGB',(8*170,6*190),'white'); d=ImageDraw.Draw(sh)
    for n,x in enumerate(nov[s:s+48]):
        im=Image.open(f"{O}/crop/{x['rep']:05d}.jpg"); X=(n%8)*170+5; Y=(n//8)*190+5
        sh.paste(im,(X,Y)); d.text((X,Y+162),f"c{x['c']} n{x['n']} {x['near'][:8]} {x['sim']:.2f}",fill='black')
    sh.save(f"{O}/an/novel_{s//48:02d}.jpg",quality=85)
