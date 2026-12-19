import sys,json
sys.path.insert(0,'/root/work/tools'); import strict_design as s
v=sys.argv[1]; spec=json.load(open(sys.argv[2])); outf=sys.argv[3]
try: out=json.load(open(outf))
except Exception: out={}
s.extract(v,[h['frame'] for h in spec.values()])
for k,h in spec.items():
    if not h.get('bbox'): out[k]=dict(frame=h['frame'],note=h['note'],res=None); continue
    r=s.head_measure(s.get_frame(v,h['frame']),h['bbox'],'/root/work/strict/dbg/%s_H%s.png'%(v[:2],k),tuple(h.get('exclude',[])))
    out[k]=dict(frame=h['frame'],note=h['note'],bbox=h['bbox'],exclude=h.get('exclude',[]),res=r)
    if 'scans' not in r: print(k,r); continue
    print(k,h['frame'],'fill',r['fill_pctW'],'outer',r['outer_px'],r['outer_pctW'],r['scans_px'],r['outline_px'],r['outer_method'][:20],r.get('status'),[ (kk,vv['px'],vv['why'][:30]) for kk,vv in r['scans'].items() if not vv['clean']])
json.dump(out,open(outf,'w'),indent=1,default=s._default)
