"""face2 parser: split a trace into labelled parts (browL/R, eyeL/R, mouth, extra, stray) by raster components."""
import json, numpy as np, cv2
from PIL import Image, ImageDraw
def mask(polys, fillsel):
    m=Image.new('L',(1024,1024),0); d=ImageDraw.Draw(m)
    for i,p in enumerate(polys):
        if fillsel(p): d.polygon([tuple(q) for q in p['pts']],fill=255)
    return np.array(m)
def isK(p): return p['fill']=='K' or (isinstance(p['fill'],list) and sum(p['fill'][:3])<200)
def bbox_of(p):
    xs=[q[0] for q in p['pts']]; ys=[q[1] for q in p['pts']]; return min(xs),min(ys),max(xs),max(ys)
def comps(polys):
    m=mask(polys,isK); n,lab,st,cen=cv2.connectedComponentsWithStats((m>127).astype(np.uint8),8)
    C=[]
    for i in range(1,n):
        x,y,w,h,a=st[i]
        if a<40: continue
        C.append(dict(id=i,x0=x,y0=y,x1=x+w,y1=y+h,w=w,h=h,a=int(a),cx=float(cen[i][0]),cy=float(cen[i][1])))
    return C,lab
def ov(a,b,m=0): return not (a['x1']+m<b['x0'] or b['x1']+m<a['x0'] or a['y1']+m<b['y0'] or b['y1']+m<a['y0'])
def parse(t):
    P=[p for p in t['polys'] if len(p['pts'])>=3]
    C,lab=comps(P)
    # eye pair
    cand=[c for c in C if 400<c['cy']<720 and c['w']<260 and c['h']<200 and c['a']>150]
    best=None
    for i,a in enumerate(cand):
        for b in cand[i+1:]:
            L,R=(a,b) if a['cx']<b['cx'] else (b,a)
            dx=R['cx']-L['cx']; dy=abs(a['cy']-b['cy'])
            if not (110<dx<360 and dy<60 and L['cx']<560 and R['cx']>464): continue
            ar=max(a['a'],b['a'])/max(1,min(a['a'],b['a']))
            if ar>4: continue
            sc=(a['a']+b['a'])/(1+0.02*dy)/(1+0.3*(ar-1))-3*abs((L['cx']+R['cx'])/2-512)
            if best is None or sc>best[0]: best=(sc,L,R)
    role={}
    issues=[]
    if best:
        _,L,R=best; role[L['id']]='eyeL'; role[R['id']]='eyeR'
        ey=(L['cy']+R['cy'])/2; etop=min(L['y0'],R['y0']); ebot=max(L['y1'],R['y1']); mid=(L['cx']+R['cx'])/2
        for c in C:
            if c['id'] in role: continue
            for e,k in ((L,'eyeL'),(R,'eyeR')):
                if ov(c,e,4) and c['cy']>e['y0']-10: role[c['id']]=k; break
    else:
        issues.append('NO_EYE_PAIR'); ey=560; etop=520; ebot=600; mid=512
    # brows
    for c in C:
        if c['id'] in role: continue
        if ey-260<c['cy']<etop+8 and c['w']>=35 and c['w']>=0.9*c['h']:
            role[c['id']]='browL' if c['cx']<mid else 'browR'
    # mouth: largest below the eyes
    low=[c for c in C if c['id'] not in role and c['cy']>ebot+15]
    if low:
        m=max(low,key=lambda c:c['a']); role[m['id']]='mouth'
        grow=True
        while grow:
            grow=False
            mb=dict(x0=min(c['x0'] for c in C if role.get(c['id'])=='mouth'),y0=min(c['y0'] for c in C if role.get(c['id'])=='mouth'),
                    x1=max(c['x1'] for c in C if role.get(c['id'])=='mouth'),y1=max(c['y1'] for c in C if role.get(c['id'])=='mouth'))
            for c in low:
                if c['id'] not in role and ov(c,mb,12): role[c['id']]='mouth'; grow=True
    for c in C:
        if c['id'] not in role: role[c['id']]='stray'
    cnt={k:sum(1 for c in C if role[c['id']]==k) for k in ('browL','browR','eyeL','eyeR','mouth','stray')}
    if cnt['browL']!=1: issues.append(f"browL={cnt['browL']}")
    if cnt['browR']!=1: issues.append(f"browR={cnt['browR']}")
    if not cnt['mouth']: issues.append('NO_MOUTH')
    if cnt['stray']: issues.append(f"stray={cnt['stray']}")
    # assign polys to roles via the component under their centroid-ish pixels
    PR=[]
    for p in P:
        if isK(p):
            mm=mask([p],lambda q:True); ids,cn=np.unique(lab[mm>127],return_counts=True)
            ids=[(i,n) for i,n in zip(ids,cn) if i>0]
            r=role.get(max(ids,key=lambda z:z[1])[0],'stray') if ids else 'tiny'
        else:
            x0,y0,x1,y1=bbox_of(p); cx,cy=(x0+x1)/2,(y0+y1)/2
            # coloured fill: inside a K part's bbox -> that part, else extra
            r='extra'
            for c in C:
                if c['x0']-6<=cx<=c['x1']+6 and c['y0']-6<=cy<=c['y1']+6: r=role[c['id']]; break
        PR.append(r)
    return dict(C=C,role=role,issues=issues,ey=ey,mid=mid,polys=P,proles=PR)
