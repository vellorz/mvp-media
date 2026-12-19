# automatic fields per shot (no shots_master): caption (with neighbour search inside the shot), luma, camera
import sys,json
sys.path.insert(0,'/root/work/tools'); sys.path.insert(0,'/root/work/strict')
import strict_design as s
from shots2 import shots
from multiprocessing import Pool
v=sys.argv[1]; frames=json.loads(sys.argv[2]) if len(sys.argv)>2 else {}
capov=json.loads(sys.argv[3]) if len(sys.argv)>3 else {}
only=json.loads(sys.argv[4]) if len(sys.argv)>4 else None
SH=shots(v)
def one(k):
    a,b=SH[k-1]
    f=frames.get(str(k),(a+b)//2)
    im=s.get_frame(v,f)
    cf=capov.get(str(k),f)
    cr=s.cap_height(s.get_frame(v,cf), '/root/work/strict/dbg/%s_cap%d.png'%(v[:2],cf))
    tried=[(cf,cr['status'],cr.get('cap_height_px'))]
    if cr['status']!='ok' and str(k) not in capov:
        for d in [6,-6,12,-12,18,-18,24,-24,30,-30,40,-40,50,-50,60,-60]:
            g=f+d
            if g<a or g>b: continue
            r2=s.cap_height(s.get_frame(v,g), '/root/work/strict/dbg/%s_cap%d.png'%(v[:2],g))
            tried.append((g,r2['status'],r2.get('cap_height_px')))
            if r2['status']=='ok': cr=r2; cf=g; break
    cam=s.camera(v,a,b) if b>a else None
    rec=dict(shot=k,start_f=a,end_f=b,frame=f,cap_frame=cf,cap=cr,cap_tried=tried,mean_luma=round(s.mean_luma(im),4),
        cam=None if cam is None else {kk:cam[kk] for kk in ('fast_moves','all_moves','longest_static_f','static_gt45','fast_runs','all_runs','median_speed','median_top','median_sides','n_pairs','speed')})
    print(k,a,b,f,'cap',cr.get('cap_height_px'),cr.get('baseline_pct'),cr['status'],'@',cf,'luma',rec['mean_luma'],'cam',None if cam is None else (cam['fast_moves'],cam['all_moves'],cam['longest_static_f']),flush=True)
    return rec
ks=only or list(range(1,len(SH)+1))
# extract all needed full-res frames first in one ffmpeg call
need=set()
for k in ks:
    a,b=SH[k-1]; f=frames.get(str(k),(a+b)//2); need.add(f); need.add(capov.get(str(k),f))
    for d in [6,-6,12,-12,18,-18,24,-24,30,-30,40,-40,50,-50,60,-60]:
        if a<=f+d<=b: need.add(f+d)
s.extract(v,need)
with Pool(6) as p: out=p.map(one,ks)
fn='/root/work/strict/%s_auto.json'%v
if only:
    old={r['shot']:r for r in json.load(open(fn))}
    for r in out: old[r['shot']]=r
    out=[old[k] for k in sorted(old)]
json.dump(out,open(fn,'w'),indent=1,default=s._default)
