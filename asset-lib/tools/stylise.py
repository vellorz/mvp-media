"""Rick-adjust a glTF asset's textures (system python). 
python3 stylise.py ASSET_ID PARAMS.json  -> /home/user/alib/rick/ID/ID.gltf
PARAMS: {"materials": {gltf_mat_name: {"cls":..., "Lgain":1, "Cgain":1, "Dgain":1, "degrime":.5, "rough":.5, "roughflat":.6, "nor":.5}}}
Albedo ops (in LAB): de-grime = flatten low-frequency luminance blotches (sigma ~6 % of map) toward the map median;
detail gain Dgain = scale (L - blur_sigma2) high-frequency detail; Lgain multiplies linear luminance; Cgain scales a*/b*.
ARM (R=AO,G=rough,B=metal): roughness pulled to profile mean, variance x(1-roughflat). Normal: lerp to flat by (1-nor)."""
import os as _os; W=_os.environ.get('ALIB_WORK','/home/user/alib'); RK=_os.environ.get('RICK_FRAMES','/home/user/rk')
import sys,os,json,shutil,numpy as np,cv2
PROF={ # class: rough, roughflat, nor, degrime  (Rick gloss/wear shares from 265 patches, guide-level)
 'raw wood':(.75,.5,.85,.6),'painted wood':(.55,.7,.5,.65),'car paint':(.18,.9,.2,1.),'painted metal':(.38,.6,.45,.5),
 'bare metal':(.22,.6,.5,.5),'fabric':(.9,.6,.6,.8),'leather':(.6,.6,.6,.6),'paper':(.85,.8,.3,.9),'plastic':(.35,.8,.3,.9),
 'glass':(.05,1.,.1,1.),'foliage':(.6,.4,.8,.2),'stone':(.8,.4,.8,.4),'rope':(.9,.4,.85,.3),'rubber':(.8,.6,.6,.8)}
CLEAN={'painted wood':.8,'painted metal':.85,'plastic':.85,'car paint':1.,'leather':.6,'fabric':.5,'paper':.6,'bare metal':.5,
       'raw wood':.5,'tree trunk':.3,'foliage':0.,'stone':.3,'rubber':.7,'glass':0.}
def srgb2lin(x): return np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)
def lin2srgb(x): x=np.clip(x,0,1); return np.where(x<=.0031308,x*12.92,1.055*x**(1/2.4)-.055)
def albedo(path,out,p,mask=None,mp=None):
    if mask is not None and mask.mean()>0.01:
        a1=_alb(path,p); a2=_alb(path,dict(p,**(mp or {}),degrime=p.get('degrime',0)*.5))
        if a1.shape[:2]!=mask.shape: mask=cv2.resize(mask,a1.shape[1::-1])
        mk=cv2.GaussianBlur(mask,(0,0),1.5)[...,None]; o=(a1*(1-mk)+a2*mk+.5).astype(np.uint8)
        cv2.imwrite(out,o,[cv2.IMWRITE_JPEG_QUALITY,95]); return
    cv2.imwrite(out,_alb(path,p),[cv2.IMWRITE_JPEG_QUALITY,95])
def _alb(path,p):
    im=cv2.imread(path,cv2.IMREAD_UNCHANGED); alpha=None
    if im.ndim==3 and im.shape[2]==4: alpha=im[...,3]; im=im[...,:3]
    f=im.astype(np.float32)/255; lab=cv2.cvtColor(f,cv2.COLOR_BGR2LAB); L,a,b=cv2.split(lab)
    s=max(im.shape[:2])
    if p.get('degrime',0)>0:
        low=cv2.GaussianBlur(L,(0,0),s*.06); med=np.median(L)
        L=L-p['degrime']*(low-med)*(low<med)   # lift only DARK blotches (grime/AO stains), keep bright paint
    if p.get('clean',0)>0:   # v2 (Dec 14, in-context tells): Rick props are clean painterly surfaces -> remove rust/stain/chip
        k=p['clean']; sm_=max(3,int(s*.004)|1)
        def lmed(x):   # edge-preserving base: median at 512 px, kernel 11 (~2 %): removes thin rust streaks, chips, speckle;
            h,w_=x.shape; sm=cv2.resize(x,(512,512),interpolation=cv2.INTER_AREA); lo,hi=float(sm.min()),float(sm.max())   # keeps UV-island step edges
            u=((sm-lo)/max(hi-lo,1e-3)*255).astype(np.uint8); u=cv2.medianBlur(cv2.medianBlur(u,11),7)
            return cv2.resize(u.astype(np.float32)/255*(hi-lo)+lo,(w_,h),interpolation=cv2.INTER_LINEAR)
        bL,ba,bb=lmed(L),lmed(a),lmed(b)
        hue=np.degrees(np.arctan2(b,a)); C=np.sqrt(a*a+b*b); h0=np.degrees(np.arctan2(bb,ba)); dh=np.abs((hue-h0+180)%360-180)
        stain=((C>12)&(hue>15)&(hue<75)&(dh>30))|(np.abs(L-bL)>14)
        if p.get('cls') in ('raw wood','tree trunk','foliage','stone'): stain=np.abs(L-bL)>25
        st=cv2.GaussianBlur(stain.astype(np.float32),(0,0),sm_)*k
        L=L*(1-st)+bL*st; a=a*(1-st)+ba*st; b=b*(1-st)+bb*st
        if p.get('cls') in ('painted wood','painted metal','plastic','car paint','leather','rubber'):   # flatten soft mottling inside each paint area
            h,w_=L.shape; lab3=cv2.resize(cv2.merge([L,a+128,b+128]).astype(np.float32),(512,512),interpolation=cv2.INTER_AREA)
            for _ in range(3): lab3=cv2.bilateralFilter(lab3,15,10,12)
            fl=cv2.resize(lab3,(w_,h),interpolation=cv2.INTER_LINEAR); kf=k*.7
            L=L*(1-kf)+fl[...,0]*kf; a=a*(1-kf)+(fl[...,1]-128)*kf; b=b*(1-kf)+(fl[...,2]-128)*kf
        ab_s=max(2.,s/200); a=a*(1-k*.6)+cv2.GaussianBlur(a,(0,0),ab_s)*k*.6; b=b*(1-k*.6)+cv2.GaussianBlur(b,(0,0),ab_s)*k*.6   # unify hue mottling
    if p.get('smooth',0)>0:   # edge-preserving: removes scan scratches/speckle, keeps plank seams
        k=p['smooth']; d=max(3,int(s/256)*2+1)
        sm=cv2.bilateralFilter(L,d,8+20*k,d*2); L=L*(1-k)+sm*k
    if p.get('Dgain',1)!=1:
        bl=cv2.GaussianBlur(L,(0,0),max(1.,s/512)); L=bl+(L-bl)*p['Dgain']
    if p.get('Lgain',1)!=1:
        Y=srgb2lin(np.clip(L/100,0,1)); L=lin2srgb(Y*p['Lgain'])*100   # approx: treat L/100 as display value
    a=a*p.get('Cgain',1); b=b*p.get('Cgain',1)
    if 'recolor' in p:   # Rick-style recolour of a neutral upholstery/fabric area: pixels with L>Lmin and C<Cmax get target a/b (and mean L)
        rc=p['recolor']; C0=np.sqrt(a*a+b*b); lmin=rc.get('Lmin',45)
        if lmin=='auto':   # Otsu split of a bimodal texture (light upholstery vs dark frame); unimodal -> whole map
            u=np.clip(L*2.55,0,255).astype(np.uint8); th,_=cv2.threshold(u,0,255,cv2.THRESH_BINARY+cv2.THRESH_OTSU); th=th/2.55
            lo,hi=L[L<=th],L[L>th]; split=lo.size>.08*L.size and hi.size>.08*L.size and hi.mean()-lo.mean()>18
            sel=(L>th if hi.size>=lo.size else L<=th) if split else np.ones(L.shape,bool)   # recolour the MAJORITY group (upholstery), keep the frame
        else: sel=L>lmin
        m=(sel&(C0<rc.get('Cmax',14))).astype(np.float32)
        m=cv2.GaussianBlur(m,(0,0),max(1.,s/400)); lm=float(L[m>.5].mean()) if (m>.5).any() else 50.
        Lr=rc['L']+(L-lm)*.4; L=L*(1-m)+Lr*m; a=a*(1-m)+rc['a']*m; b=b*(1-m)+rc['b']*m   # L variation compressed (Rick upholstery is flat)
    if 'hue' in p:   # rotate a*/b* by degrees
        t=np.radians(p['hue']); a,b=a*np.cos(t)-b*np.sin(t),a*np.sin(t)+b*np.cos(t)
    o=cv2.cvtColor(cv2.merge([np.clip(L,0,100).astype(np.float32),a.astype(np.float32),b.astype(np.float32)]),cv2.COLOR_LAB2BGR); o=(np.clip(o,0,1)*255+.5).astype(np.uint8)
    if alpha is not None: o=np.dstack([o,alpha])
    return o.astype(np.float32)
def arm(path,out,p,mp=None):
    im=cv2.imread(path).astype(np.float32)/255  # BGR: B=metal G=rough R=AO
    r=im[...,1].copy(); met=im[...,0]>.5; k=1-p.get('roughflat',.5)
    nm=~met if met.any() else np.ones_like(met)
    if nm.any(): m=r[nm].mean(); im[...,1][nm]=np.clip(p.get('rough',m)+(r[nm]-m)*k,.02,1)
    if met.any() and mp is not None: m=r[met].mean(); im[...,1][met]=np.clip(mp.get('rough',.3)+(r[met]-m)*.5,.02,1)
    im[...,2]=1-(1-im[...,2])*.5   # halve baked AO (Rick props read clean)
    cv2.imwrite(out,(im*255+.5).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95])
def normal(path,out,p):
    im=cv2.imread(path).astype(np.float32); flat=np.array([255,128,128],np.float32)  # BGR
    k=p.get('nor',.6); cv2.imwrite(out,(flat+(im-flat)*k).clip(0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95])
RECOLOR={   # Rick fabric/leather seat colours (patch notes #21/#23: teal-green, tan, red-brown; rugs crimson); LAB L,a,b
 'recolor_teal':{'Armchair_01':dict(L=50,a=-24,b=-4,Lmin=48,Cmax=14)},
 'recolor_tan':{'Armchair_01':dict(L=58,a=10,b=30,Lmin=48,Cmax=14)},
 'recolor_crimson':{'Armchair_01':dict(L=40,a=48,b=22,Lmin=48,Cmax=14)}}
GENCOL={   # generic Rick upholstery/paint colours (sets blind Dec 15: coloured seats beat grey 12/12; readers ranked crimson > teal > tan)
 'crimson':dict(L=40,a=48,b=22),'teal':dict(L=50,a=-24,b=-4),'tan':dict(L=58,a=10,b=30),'green':dict(L=38,a=-26,b=16),
 'mustard':dict(L=66,a=6,b=52),'royal':dict(L=38,a=8,b=-44),'burgundy':dict(L=30,a=34,b=10)}
TONES={'dark':(40.,.72),'light':(69.,1.3)}   # Rick wood/paint IQR ends (raw wood lit L 38-69, C 23-44): (target L, chroma mult)
def tone(params,name):
    """Tone variant: shift every non-glass material from its class median toward Rick's IQR end."""
    import copy; p=copy.deepcopy(params)
    if name=='deep':   # IN-SET variant (sets blind Dec 15 harbour: readers 3/3 picked raw scans over the studio-calibrated ones as
        # 'washed out, pale tan/olive'; Rick props read deep + saturated). Never lighten (set grade already lifts), keep chroma >= raw.
        for m,v in p.get('materials',{}).items():
            if v.get('cls')=='glass': continue
            v['Lgain']=min(v.get('Lgain',1),1.0); v['Cgain']=min(max(v.get('Cgain',1),1.15),1.6)
            if v.get('cls') not in ('raw wood','tree trunk','foliage'): v.pop('hue',None)
        return p
    if name.startswith('recolor'):   # recolor_<asset-specific key>: RECOLOR[name] = {material: {L,a,b,Lmin,Cmax}} on top of deep
        p=tone(p,'deep')
        spec={m:dict(GENCOL[name.split('_',1)[1]],Lmin='auto',Cmax=16) for m,v in p.get('materials',{}).items() if v.get('cls') not in ('glass','trim')}
        spec.update({m:rc for m,rc in RECOLOR.get(name,{}).items() if m in spec})   # hand-tuned per-asset entries win
        for m,rc in spec.items():
            if m in p.get('materials',{}): p['materials'][m]['recolor']=rc
        return p
    tl,cm=TONES[name]; Y=lambda L:((L+16)/116)**3
    for m,v in p.get('materials',{}).items():
        if v.get('cls')=='glass': continue
        v['Lgain']=v.get('Lgain',1)*(Y(tl)/Y(56.))**.85; v['Cgain']=v.get('Cgain',1)*cm
    return p
def run(aid,params,src_dir=None,dst_root=W+'/rick',variant=None):
    if variant: params=tone(params,variant)
    src_dir=src_dir or f'{W}/cache/model/{aid}_1k'
    g=[f for f in os.listdir(src_dir) if f.endswith('.gltf')][0]; G=json.load(open(f'{src_dir}/{g}'))
    dst=f'{dst_root}/{aid}'+(f'__{variant}' if variant else ''); shutil.rmtree(dst,ignore_errors=True); os.makedirs(dst+'/textures')
    for f in os.listdir(src_dir):
        if f.endswith('.bin'): shutil.copy(f'{src_dir}/{f}',dst)
    texuri=lambda ti: G['images'][G['textures'][ti]['source']]['uri']
    done={}
    for m in G['materials']:
        p=dict(params.get('default',{})); p.update(params.get('materials',{}).get(m['name'],{}))
        cls=p.get('cls','raw wood'); pr=PROF.get(cls,PROF['raw wood'])
        for k,v in zip(('rough','roughflat','nor','degrime'),pr): p.setdefault(k,v)
        p.setdefault('clean',CLEAN.get(cls,.5) if os.environ.get('ALIB_CLEAN','1')=='1' else 0); p['cls']=cls
        pbr=m.get('pbrMetallicRoughness',{})
        jobs=[]
        if 'baseColorTexture' in pbr: jobs.append((texuri(pbr['baseColorTexture']['index']),albedo))
        if 'metallicRoughnessTexture' in pbr: jobs.append((texuri(pbr['metallicRoughnessTexture']['index']),arm))
        if 'normalTexture' in m: jobs.append((texuri(m['normalTexture']['index']),normal))
        if 'baseColorTexture' not in pbr and 'baseColorFactor' in pbr:   # untextured: adjust factor
            c=np.array(pbr['baseColorFactor'][:3],np.float32); lab=cv2.cvtColor(lin2srgb(c).reshape(1,1,3)[...,::-1].astype(np.float32),cv2.COLOR_BGR2LAB)[0,0]
            lab[1:]*=p.get('Cgain',1); o=cv2.cvtColor(lab.reshape(1,1,3),cv2.COLOR_LAB2BGR)[0,0][::-1]
            pbr['baseColorFactor'][:3]=[float(x) for x in srgb2lin(np.clip(o,0,1))*p.get('Lgain',1)]
        armuri=texuri(pbr['metallicRoughnessTexture']['index']) if 'metallicRoughnessTexture' in pbr else None
        for uri,fn in jobs:
            if uri in done: continue   # shared texture: first material wins (log it)
            if fn is albedo and armuri and p.get('metalsplit',1):
                mm=cv2.imread(f'{src_dir}/{armuri}')
                fn(f'{src_dir}/{uri}',f'{dst}/{uri}',p,mask=mm[...,0].astype(np.float32)/255,mp=params.get('metal',{}))
            elif fn is arm:
                fn(f'{src_dir}/{uri}',f'{dst}/{uri}',p,mp=params.get('metal',{}))
            else: fn(f'{src_dir}/{uri}',f'{dst}/{uri}',p)
            done[uri]=m['name']
        if 'roughnessFactor' in pbr and 'metallicRoughnessTexture' not in pbr: pbr['roughnessFactor']=p['rough']
    for im in G.get('images',[]):   # copy every texture we did not process (emissive, occlusion, extra maps)
        u=im.get('uri')
        if u and not os.path.exists(f'{dst}/{u}'):
            os.makedirs(os.path.dirname(f'{dst}/{u}'),exist_ok=True); shutil.copy(f'{src_dir}/{u}',f'{dst}/{u}')
    G.setdefault('asset',{}).setdefault('extras',{})['rickify']=params
    json.dump(G,open(f'{dst}/{aid}.gltf','w'))
    return dst
if __name__=='__main__':
    import argparse; ap=argparse.ArgumentParser(); ap.add_argument('aid'); ap.add_argument('params',nargs='?')
    ap.add_argument('--src'); ap.add_argument('--variant'); ap.add_argument('--dst',default=W+'/rick'); a=ap.parse_args()
    run(a.aid,json.load(open(a.params)) if a.params else {},src_dir=a.src,dst_root=a.dst,variant=a.variant)
