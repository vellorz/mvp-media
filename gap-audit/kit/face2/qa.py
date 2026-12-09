"""face QA on FINAL cards (hair, hats, facial hair, glasses on top): every part visible, nothing stray.
usage: python3 qa.py OUTDIR ANG char1,char2,..   -> OUTDIR/qa_<ANG>_<chars>.json + saves cards"""
import sys, os, json, numpy as np, cv2
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),'/root/cc/src','/root/cc/kits/c16b','/root/cc/kits/faces154']; os.chdir('/root/cc/src')
os.environ.setdefault('HAIR16','1'); os.environ.setdefault('GLASSES16','1')
import cast, hair16, glasses16, faces152, face2
from PIL import Image
OUT=sys.argv[1]; ANG=sys.argv[2]; chars=sys.argv[3].split(',')
faces152.apply(cast, chars=tuple(cast.C)); hair16.apply(cast); glasses16.apply(cast); F2=face2.apply(cast)
os.makedirs(OUT,exist_ok=True)
PARTS=('browL','browR','eyeL','eyeR','mouth')
NEED={'browL':0.6,'browR':0.6,'eyeL':0.85,'eyeR':0.85,'mouth':0.85}
def arr(im): return np.asarray(im.convert('RGBA')).astype(np.int16)
def diff(a,b): return (np.abs(a-b).sum(-1)>60)
def blankkey(fk):
    tb=fk.split('@')[0]; return tb
res={}
for n in chars:
    ks=[k for k in cast.C[n]['faces'] if k.endswith('@'+ANG) and k.split('@')[0] in face2.SPEC and k.split('@')[0] not in face2.NO_FACE and (not os.environ.get('KEYS') or k.split('@')[0] in os.environ['KEYS'].split(','))]
    for fk in ks:
        full=cast.head(n,fk); full.save(f'{OUT}/{n}__{fk}.png')
        A=arr(full)
        tb=fk.split('@')[0]
        # skin colour: light median of the blank card's face area (features moved off with an empty face)
        sv=face2.build
        face2.build=lambda key,**P: dict(polys=[],src='blank')
        try: B0=arr(cast.head(n,fk))
        finally: face2.build=sv
        h,w=B0.shape[:2]; reg=B0[int(h*.3):int(h*.75),int(w*.3):int(w*.7),:3].reshape(-1,3)
        reg=reg[reg.sum(-1)>600]; SK=[int(v) for v in np.median(reg,0)]
        def mk(keep):
            def b(key,**P):
                t=sv(key,**P)
                if t is None: return t
                return dict(t,polys=[p if p.get('role')==keep else dict(p,fill=SK) for p in t['polys']])
            return b
        # B = same geometry (moustache fit, ex tokens identical), every part painted skin
        face2.build=mk('__none__')
        try: B=arr(cast.head(n,fk))
        finally: face2.build=sv
        V=diff(A,B); iss=[]; vis={}; U=np.zeros(V.shape,bool); EM={}
        for p in PARTS:
            face2.build=mk(p)
            try: P1=arr(cast.head(n,fk))
            finally: face2.build=sv
            E=diff(P1,B); EM[p]=E
            U|=cv2.dilate(E.astype(np.uint8),np.ones((9,9),np.uint8)).astype(bool)
            if E.sum()<30:
                if p!='mouth' and face2.SPEC[tb]['brows' if p.startswith('brow') else 'eyes'][0 if p.endswith('L') else 1]=='none': continue
                iss.append(f'{p}:EMPTY'); vis[p]=0; continue
            same=(np.abs(P1-A).sum(-1)<60)
            f=float((E&same).sum())/E.sum(); vis[p]=round(f,2)
            if f<NEED[p]: iss.append(f'{p}:hidden{int(100-100*f)}%')
        # touch: the mouth never touches an eye, and a brow never touches its own eye ink (Rick keeps clear skin between parts)
        k8=np.ones((9,9),np.uint8)
        for a,b in (('mouth','eyeL'),('mouth','eyeR'),('browL','eyeL'),('browR','eyeR')):
            if a in EM and b in EM and EM[a].any() and EM[b].any():
                if (cv2.dilate(EM[a].astype(np.uint8),k8).astype(bool)&EM[b]).sum()>20: iss.append(f'touch:{a}-{b}')
        # edge: Rick's features sit inside the head, never on the outline / hair edge
        dk=(B[...,:3].sum(-1)<330)&(B[...,3]>128)
        dist=cv2.distanceTransform((~dk).astype(np.uint8),cv2.DIST_L2,3)
        Fe=V&(A[...,:3].sum(-1)<330)
        if Fe.any():
            dmin=float(dist[Fe].min())
            if dmin<6: iss.append(f'edge:{dmin:.0f}px')
        S=V&~U
        nc,lab,st,_=cv2.connectedComponentsWithStats(S.astype(np.uint8),8)
        big=[int(st[i][4]) for i in range(1,nc) if st[i][4]>120]
        if big: iss.append(f'stray:{len(big)}({max(big)}px)')
        res[f'{n}|{fk}']=dict(issues=iss,vis=vis)
        if os.environ.get('VERB'): print(fk,iss,flush=True)
    print(n,len(ks),sum(1 for k,v in res.items() if k.startswith(n+'|') and v['issues']),flush=True)
json.dump(res,open(f'{OUT}/qa_{ANG}_{chars[0]}.json','w'),indent=0)
