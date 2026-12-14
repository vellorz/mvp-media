"""heldout.py: measure patches marked on NEW Rick videos (not used to set targets) and compare lit medians with calibrate.T.
usage: python3 heldout.py patches.json:framedir [...]"""
import sys,json,collections,numpy as np,cv2,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from patchmeas import meas
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'calibrate.py')).read()
T=eval(src[src.index('T={')+2:src.index('}',src.index('T={'))+1])
g=collections.defaultdict(list)
for arg in sys.argv[1:]:
    pj,fd=arg.split(':')
    for p in json.load(open(pj)):
        im=cv2.imread(fd+'/'+p['frame'])
        if im is None: continue
        x0,y0,x1,y1=map(int,p['box']); m=meas(im[y0:y1,x0:x1]); m['src']=os.path.basename(pj)
        g[(p['material'],'shade' if p['side']=='shade' else 'lit')].append(m)
print(f"{'material':15s}{'side':6s}{'n':>3s}{'L':>6s}{'C':>6s}  target L/C   dL   dC  (IQR L / C)")
out={}
for k in sorted(g):
    v=g[k]; L=[x['L'] for x in v]; C=[x['C'] for x in v]; t=T.get(k[0])
    s=f"{k[0]:15s}{k[1]:6s}{len(v):3d}{np.median(L):6.1f}{np.median(C):6.1f}"
    if t and k[1]=='lit': s+=f"  {t[0]:5.1f}/{t[1]:4.1f} {np.median(L)-t[0]:+5.1f}{np.median(C)-t[1]:+5.1f}"
    else: s+=" "*24
    s+=f"  ({np.percentile(L,25):.0f}-{np.percentile(L,75):.0f} / {np.percentile(C,25):.0f}-{np.percentile(C,75):.0f})"
    print(s); out['|'.join(k)]=dict(n=len(v),L=float(np.median(L)),C=float(np.median(C)))
json.dump(out,open('/home/user/rkpatch_new/heldout_summary.json','w'),indent=1)
