# automatic fields per shot: caption (with neighbour search), luma, camera
import sys,json
sys.path.insert(0,'/root/work/tools'); sys.path.insert(0,'/root/work/strict')
import strict_design as s
from shots import shots, R
v=sys.argv[1]; frames=json.loads(sys.argv[2]) if len(sys.argv)>2 else {}
capov=json.loads(sys.argv[3]) if len(sys.argv)>3 else {}
m=json.load(open(R+v+'/shots_master.json'))
caps=m['captions']
def captext(n):
    for c in caps:
        if c['on']<=n<=c['off']: return c
    return None
out=[]
for k,(a,b) in enumerate(shots(v),1):
    f=frames.get(str(k),(a+b)//2)
    im=s.get_frame(v,f)
    cf=capov.get(str(k),f)
    cr=s.cap_height(s.get_frame(v,cf), '/root/work/strict/dbg/%s_cap%d.png'%(v[:2],cf))
    tried=[cf]
    if cr['status']!='ok':
        # neighbouring caption events within the shot, nearest first
        evs=sorted([c for c in caps if c['off']>=a and c['on']<=b], key=lambda c: abs((c['on']+c['off'])//2-f))
        for c in evs:
            g=min(max((c['on']+c['off'])//2,a),b)
            if g in tried: continue
            tried.append(g)
            r2=s.cap_height(s.get_frame(v,g), '/root/work/strict/dbg/%s_cap%d.png'%(v[:2],g))
            if r2['status']=='ok': cr=r2; cf=g; break
    ct=captext(f); ct2=captext(cf)
    cam=s.camera(v,a,b)
    out.append(dict(shot=k,start_f=a,end_f=b,frame=f,cap_frame=cf,cap=cr,cap_text_frame=ct['text'] if ct else None,
        cap_text_capframe=ct2['text'] if ct2 else None, mean_luma=round(s.mean_luma(im),4),
        cam={kk:cam[kk] for kk in ('fast_moves','all_moves','longest_static_f','static_gt45','fast_runs','all_runs','median_speed','median_top','median_sides')}))
    print(k,a,b,f,'cap',cr.get('cap_height_px'),cr.get('baseline_pct'),cr['status'],'@',cf,repr(out[-1]['cap_text_frame']),repr(out[-1]['cap_text_capframe']),'luma',out[-1]['mean_luma'],'cam',cam['fast_moves'],cam['all_moves'],cam['longest_static_f'],flush=True)
json.dump(out,open('/root/work/strict/%s_auto.json'%v,'w'),indent=1)
