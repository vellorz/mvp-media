"""Talk cadence: mouth height series per valid track; peaks (prominence >= 3 px at 96 px head crop) in runs with
peak gaps <= 12 f = talk. Reports peak period, rise frames (trough->peak), share of frames that change height by >=1 px.
usage: talkstats.py FACESDIR VALID.json VID..."""
import numpy as np,json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mouth import mouth
from scipy.signal import find_peaks
fd,V=sys.argv[1],json.load(open(sys.argv[2])); per=[];rise=[];runs=[];tot=0;talkf=0;chg=[];hold=[]
for v in sys.argv[3:]:
    z=np.load(f"{fd}/strips{v}/crops.npz")
    for k in z.files:
        if np.mean(V[v][k])<0.6: continue
        h=np.array([mouth(c)[2] for c in z[k]],float); n=len(h); tot+=n
        p,_=find_peaks(h,prominence=3)
        if len(p)<2: continue
        grp=[[p[0]]]
        for a,b in zip(p[:-1],p[1:]):
            (grp[-1].append(b) if b-a<=12 else grp.append([b]))
        for g in grp:
            if len(g)<2: continue
            runs.append((v,k,int(g[0]),int(g[-1]))); per+=list(np.diff(g)); talkf+=g[-1]-g[0]
            seg=h[g[0]:g[-1]+1]; d=np.abs(np.diff(seg)); chg.append(float((d>=1).mean()))
            for pk in g:
                j=pk
                while j>0 and h[j-1]<h[j]: j-=1
                rise.append(pk-j)
print(f"frames {tot} talk runs {len(runs)} talk share {talkf/max(1,tot):.2f}")
if per: print("peak-to-peak f p25/50/75",np.percentile(per,[25,50,75]),"=> syllables/s",round(30/np.median(per),1))
if rise: print("rise frames (closed->open) dist",dict(zip(*np.unique(rise,return_counts=True))))
if chg: print("share of talk frames where mouth height changes >=1px: median",round(np.median(chg),2))
json.dump(runs,open(f"{fd}/talkruns_{'_'.join(sys.argv[3:5])}.json",'w'))
