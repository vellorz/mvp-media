# Hand-traced Rick characters: hair/hat polys picked on the gridded crops (view coords), mapped onto our egg
# (head box xl..xr, top..chin of Rick's skull -> x 114..910, y 182..950), colours sampled from his frame.
import json, sys, numpy as np
from PIL import Image
S=json.load(open('/root/cc/chars/hand.json')); OUT='/root/cc/src/rick_outfits.json'; O=json.load(open(OUT))
def samp(F,p):
    x,y=int(p[0]),int(p[1]); a=np.asarray(F)[max(0,y-3):y+4,max(0,x-3):x+4].reshape(-1,3); return [int(v) for v in np.median(a,0)]
for e in S:
    F=Image.open(e['frame']).convert('RGB'); ox,oy=e.get('o',[0,0]); s=e.get('s',1.0)
    fr=lambda p:(ox+p[0]/s,oy+p[1]/s)
    xl,xr,tp,ch=e['head']; xl,tp=fr((xl,tp)); xr,ch=fr((xr,ch))
    hm=lambda p:[round(114+(fr(p)[0]-xl)/(xr-xl)*796,1),round(182+(fr(p)[1]-tp)/(ch-tp)*768,1)]
    sx=796/(xr-xl)
    col=lambda c: c if isinstance(c,list) and len(c)==3 and not isinstance(c[0],list) else samp(F,fr(c[0]))
    top=[]
    for p in e.get('top',[]):
        if 'ell' in p: cx,cy,rx,ry=p['ell']; pts=[(cx+rx*np.cos(t),cy+ry*np.sin(t)) for t in np.linspace(0,2*np.pi,24,endpoint=False)]
        else: pts=p['pts']
        top.append({'poly':[hm(q) for q in pts],'fill':col(p['fill']),'ink':p.get('ink',12),'smooth':not p.get('sharp',False)})
    r={'src':e['src'],'base':col(e['base']),'details':e.get('details',[]),'top':top}
    if 'glasses' in e:
        g=e['glasses']; G={'w':g.get('w',12),'col':g.get('col',[0,0,0])}
        if 'polys' in g: G['polys']=[[hm(q) for q in P] for P in g['polys']]
        else:
            for k in 'lr': x,y,rr=g[k]; G[k]=hm((x,y))+[round(rr/s*sx,1)]
            if g.get('shape'): G['shape']=g['shape']
        # glasses sit on OUR eyes: keep Rick's lens size/shape relative to his eye spacing, re-centred on our eye line (x 390/610, y 540)
        if 'polys' in G: C=[np.mean(P,0) for P in G['polys']]
        else: C=[np.array(G['l'][:2]),np.array(G['r'][:2])]
        k=220/max(60,abs(C[1][0]-C[0][0])); M=(C[0]+C[1])/2; T=np.array([500,540])
        f=lambda q:[round(float(T[0]+(q[0]-M[0])*k),1),round(float(T[1]+(q[1]-M[1])*k),1)]
        if 'polys' in G: G['polys']=[[f(q) for q in P] for P in G['polys']]
        else:
            for kk in 'lr': G[kk]=f(G[kk][:2])+[round(G[kk][2]*k,1)]
        r['glasses']=G
    O[e['id']]=r; print(e['id'],'base',r['base'],'fills',[t['fill'] for t in top])
json.dump(O,open(OUT,'w'))
