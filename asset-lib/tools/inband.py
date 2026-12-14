"""inband.py ID -> 'ok' if every measured lit material of the Rick-adjusted render is within L+-8, C+-max(8,25%) of the
effective Rick target (target(cls, raw) in calibrate.py), else the misses."""
import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import calibrate as CAL, measure_asset as MA
aid=sys.argv[1]; W=CAL.W; rc,dflt,over=CAL.SEED[aid][:3]
pr=json.load(open(f'{W}/params/{aid}.json')); m=MA.run(f'{W}/ld/rick/{aid}.exr'); bad=[]
for k,v in m.items():
    mat,side=k.split('|')
    if side!='lit' or v['px']<1500: continue
    cls=over.get(mat,dflt); raw=pr['materials'].get(mat,{}).get('meas_r0',v); t,_=CAL.target(cls,raw)
    if not t: continue
    if abs(v['L']-t[0])>8 or abs(v['C']-t[1])>max(8,.25*t[1]): bad.append(f"{mat}:L{v['L']:.0f}/{t[0]:.0f},C{v['C']:.0f}/{t[1]:.0f}")
print('ok' if not bad else ' '.join(bad))
