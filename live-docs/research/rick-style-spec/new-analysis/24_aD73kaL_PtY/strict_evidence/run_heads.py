import sys,json
sys.path.insert(0,'/root/work/tools'); import strict_design as s
v=sys.argv[1]; spec=json.load(open(sys.argv[2])); out={}
for k,h in spec.items():
    if not h.get('bbox'): out[k]=dict(frame=h['frame'],note=h['note'],res=None); continue
    r=s.head_measure(s.get_frame(v,h['frame']),h['bbox'],'/root/work/strict/dbg/%s_H%s.png'%(v[:2],k),tuple(h.get('exclude',[])))
    out[k]=dict(frame=h['frame'],note=h['note'],exclude=h.get('exclude',[]),res=r)
    print(k,h['frame'],r['fill_pctW'],r['outer_px'],r['outer_pctW'],r['scans_px'],r['outline_px'],r['outer_method'],[ (kk,vv['px'],vv['why'][:25]) for kk,vv in r['scans'].items() if not vv['clean']])
json.dump(out,open('/root/work/strict/%s_heads.json'%v,'w'),indent=1,default=s._default)
