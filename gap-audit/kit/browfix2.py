"""G58: repair face traces after the Dec 5 brow fix, which COPIED polys instead of mirroring them
(proud, sad, determined, ... rendered with one brow; owner rule: every face keeps both brows).
python3 browfix2.py rick_face_traces.json [--dry]   (writes .bak_g58 first; idempotent via 'g58' key)
Per face: drop exact duplicate polys; find eyes (K polys in the eye band) and brows (wide flat K polys above the
eye tops); if brows sit on one side only, add the mirror of that brow about the eye centre line."""
import json,sys,shutil,os
def bb(p):
    xs=[q[0] for q in p['pts']]; ys=[q[1] for q in p['pts']]; return min(xs),min(ys),max(xs),max(ys)
def fix(f):
    P=f['polys']; seen=set(); out=[]
    for p in P:
        s=json.dumps(p['pts'])
        if s in seen: continue
        seen.add(s); out.append(p)
    K=[p for p in out if p.get('fill')=='K']
    if not K: return out,'nok'
    # eyes: K polys whose centre y is in 470-680 and roughly round/compact (not the mouth = lowest wide one)
    info=[(p,)+bb(p) for p in K]
    eyes=[t for t in info if 470<(t[2]+t[4])/2<660 and (t[3]-t[1])<200 and (t[4]-t[2])>18]
    if len(eyes)<2: return out,'eyes?'
    eyes=sorted(eyes,key=lambda t:(t[1]+t[3])/2)
    eL,eR=eyes[0],eyes[-1]; cx=((eL[1]+eL[3])/2+(eR[1]+eR[3])/2)/2; etop=min(eL[2],eR[2])
    brows=[t for t in info if t[4]<=etop+25 and (t[3]-t[1])>1.8*(t[4]-t[2]) and (t[3]-t[1])>50]
    sides={('L' if (t[1]+t[3])/2<cx else 'R') for t in brows}
    if len(brows)==0: return out,'no brows'
    if len(sides)==2: return out,'ok'
    src=max(brows,key=lambda t:t[3]-t[1])[0]
    m=dict(src); m['pts']=[[round(2*cx-x,1),y] for x,y in src['pts']]
    mx0,my0,mx1,my1=bb(m)
    for t in info:   # an existing stroke already sits where the mirror would go -> the face has its second brow (or a mark there)
        x0,y0,x1,y1=t[1:]
        ix=max(0,min(x1,mx1+30)-max(x0,mx0-30)); iy=max(0,min(y1,my1+40)-max(y0,my0-40))
        if ix*iy>0.15*(mx1-mx0)*(my1-my0) and t[0] is not src: return out,'ok(other side marked)'
    out.append(m); return out,'mirrored'
if __name__=='__main__':
    p=sys.argv[1]; d=json.load(open(p)); rep={}
    for k,v in d.items():
        if not isinstance(v,dict) or 'polys' not in v or v.get('g58'): continue
        new,st=fix(v); rep[k]=(st,len(v['polys']),len(new))
        if '--dry' not in sys.argv: v['polys']=new; v['g58']=st
    for k,r in sorted(rep.items()): print(k,*r)
    if '--dry' not in sys.argv:
        if not os.path.exists(p+'.bak_g58'): shutil.copy(p,p+'.bak_g58')
        json.dump(d,open(p,'w'))
