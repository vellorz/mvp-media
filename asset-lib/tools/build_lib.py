"""Build catalog.json, blueprints/<id>.md and sheets/<id>.jpg from seed classes, Poly Haven info,
params/<id>.json (calibration record) and look-dev renders. python3 build_lib.py OUTDIR"""
import os as _os; W=_os.environ.get('ALIB_WORK','/home/user/alib'); RK=_os.environ.get('RICK_FRAMES','/home/user/rk')
import json,os,sys,glob,cv2,numpy as np,collections,hashlib
A=W+''; OUT=sys.argv[1]; os.makedirs(OUT+'/blueprints',exist_ok=True); os.makedirs(OUT+'/sheets',exist_ok=True)
sys.path.insert(0,A+'/tools'); import calibrate as CAL
SEED=json.load(open(A+'/seed_classes.json'))
P=[dict(p,src=os.path.basename(f)) for f in glob.glob(W+'/rick-measure/*.json') for p in json.load(open(f))]
ALIAS={'barrel':['barrel','drum','washtub','tub'],'crate':['crate','box'],'chest':['chest','case','trunk','suitcase'],'lantern':['lantern'],
 'lamp post':['lamp post','light','post'],'chair':['chair','seat','stool'],'stool':['stool','seat','chair'],'table':['table','desk','counter'],'desk':['desk','table','counter'],
 'bench':['bench'],'cabinet':['cabinet','shelf'],'shelf':['shelf','cabinet','board'],'sofa':['seat','sofa','bench','bed'],'bed':['bed'],'tree':['tree'],
 'washtub':['washtub','tub','barrel','bucket'],'basket':['basket','crate'],'ladder':['ladder'],'tool':['tool','pickaxe','shovel','knife'],'jar':['jar','jug','cup','pot'],
 'pot':['pot','pan','kettle','jar'],'bottle':['bottle','jar'],'clock':['clock','cabinet'],'radio':['radio','phone','monitor'],'door':['door','gate'],
 'street prop':['sign','post','fence'],'tool rack':['tool rack','cart'],'cart':['cart','minecart','truck']}
def refs(rc,n=4):
    keys=ALIAS.get(rc,[rc]); out=[]
    for k in keys:
        out+= [p for p in P if k in p['cls'].lower() and p not in out]
    seen=set(); res=[]
    for p in out:
        if p['frame'] in seen: continue
        seen.add(p['frame']); res.append(p)
    return res[:n]
def crop(p,S=240):
    im=cv2.imread(RK+'/'+p['frame']); x0,y0,x1,y1=p['box']; cx,cy=(x0+x1)//2,(y0+y1)//2; r=max(x1-x0,y1-y0,90)
    c=im[max(0,cy-r):cy+r,max(0,cx-r):cx+r]; c=cv2.resize(c,(S,S)); cv2.putText(c,p['frame'][:-4],(4,S-6),0,.45,(255,255,255),1); return c
def panel(f,S=(360,480)):
    if not os.path.exists(f): return np.full((S[1],S[0],3),40,np.uint8)
    im=cv2.imread(f); return cv2.resize(im[180:1180],S)
cat={'version':1,'about':'Rick-matched asset library: free downloaded 3D assets, each Rick-adjusted by measured calibration. Use api/alib.py.',
     'targets':{k:(dict(zip(('L','C','hf'),v)) if v else None) for k,v in CAL.T.items()},'hue_targets':CAL.HUE,'assets':{}}
rows=[]
for aid,sv in SEED.items():
    rc,dflt,over=sv[:3]; own=len(sv)>3
    info=json.load(open(f'{A}/phinfo/{aid}.json')) if os.path.exists(f'{A}/phinfo/{aid}.json') else {}
    pr=json.load(open(f'{A}/params/{aid}.json')) if os.path.exists(f'{A}/params/{aid}.json') else None
    final={}
    rickexr=f'{A}/ld/own/{aid}.exr' if own else f'{A}/ld/rick/{aid}.exr'
    if os.path.exists(rickexr) and (own or os.path.exists(f'{A}/ld/rick/{aid}.r1.done')):
        import measure_asset as MA
        try: final=MA.run(rickexr)
        except Exception: final={}
    rawm={}
    if os.path.exists(f'{A}/ld/raw/{aid}.exr'):
        import measure_asset as MA
        try: rawm=MA.run(f'{A}/ld/raw/{aid}.exr')
        except Exception: rawm={}
    mats={}
    for key,v in final.items():
        mat,side=key.split('|')
        if side!='lit': continue
        cls=over.get(mat,dflt); t=CAL.T.get(cls)
        r=rawm.get(key,{})
        mats[mat]=dict(mat=mat,cls=cls,target=dict(zip(('L','C','hf'),t)) if t else None,raw={k:round(r[k],1) for k in('L','C','hf','hue')} if r else None,
                       rick={k:round(v[k],1) for k in('L','C','hf','hue')})
    def close(m):
        t=m['target']; r=m['rick']
        tg=(pr or {}).get('materials',{}).get(m['mat'],{}).get('tgt')
        if tg: t=dict(L=tg[0],C=tg[1],hf=t['hf'] if t else 0); m['target']=t
        if own and t:   # own-built: effective target (calibrate.target: whites stay white, brass/coloured paint keep chroma)
            et,_=CAL.target(m['cls'],dict(L=r['L'],C=r['C'],hf=r['hf'],hue=r['hue']))
            if et: t=dict(L=et[0],C=et[1],hf=et[2]); m['target']=t
        if not t: return True
        return abs(r['L']-t['L'])<=8 and abs(r['C']-t['C'])<=max(8,.25*t['C'])
    import subprocess
    if not mats: status='pending'
    elif own:
        miss=[f"{m['mat']}:L{m['rick']['L']:.0f}/{m['target']['L']:.0f},C{m['rick']['C']:.0f}/{m['target']['C']:.0f}" for m in mats.values() if not close(m)]
        status='ok' if not miss else 'near'; ib=' '.join(miss)
    else:
        ib=subprocess.run([sys.executable,A+'/tools/inband.py',aid],capture_output=True,text=True).stdout.strip()
        status='ok' if ib=='ok' else 'near'
        if ib!='ok': e_note=ib
    e=dict(rick_class=rc,source='own-built' if own else 'Poly Haven',url=('ownbuilt/ownbuilt.py' if own else f'https://polyhaven.com/a/{aid}'),license='own (MVP), no credit needed' if own else 'CC0 1.0',authors=list(info.get('authors',{}).keys()),
           name=info.get('name',aid),dimensions_mm=info.get('dimensions'),polycount=info.get('polycount'),default_material_class=dflt,material_classes=over,
           fetch=(f'blender -b -P ownbuilt/ownbuilt.py -- BUILT {aid}' if own else f'phfetch.py model {aid} 1k'),params=f'params/{aid}.json',status=status,blueprint=f'blueprints/{aid}.md',sheet=f'sheets/{aid}.jpg')
    gfp=f'{A}/genfit.json'
    if os.path.exists(gfp):
        gf=json.load(open(gfp)).get(aid)
        if gf: e['genfit']=gf   # INFERRED survival-in-AI-video score (tools/genfit.py), keyframe-safe >= 70
    if status=='near': e['near_note']='outside Rick band after 3 rounds (kept own identity or clamp): '+ib
    cat['assets'][aid]=e
    R=refs(rc)
    # sheet: raw | rick | up to 4 Rick refs (2x2)
    rr=[crop(p) for p in R]+[np.full((240,240,3),40,np.uint8)]*(4-len(R))
    grid=np.vstack([np.hstack(rr[:2]),np.hstack(rr[2:4])])
    sheet=np.hstack([panel(f'{A}/ld/raw/{aid}.png'),panel(f'{A}/ld/own/{aid}.png' if own else f'{A}/ld/rick/{aid}.png'),grid])
    for x,t in ((5,'RAW scan (CC0)' if not own else 'own-built (no scan)'),(365,'RICK-ADJUSTED'),(725,'Rick refs: '+rc)): cv2.putText(sheet,t,(x,22),0,.6,(255,255,255),2)
    cv2.imwrite(f'{OUT}/sheets/{aid}.jpg',sheet,[cv2.IMWRITE_JPEG_QUALITY,82])
    L=[f'# {e["name"]} (`{aid}`)  status: **{status}**','',
       f'- Source: {e["url"]} ({e["license"]}, by {", ".join(e["authors"]) or "?"}); fetch: `{e["fetch"]}`',
       f'- Size (mm): {e["dimensions_mm"]}; polycount {e["polycount"]}',
       f'- Rick parallel: **{rc}** (T029 census class); default material class `{dflt}`' + (f'; overrides {over}' if over else ''),
       f'- Use: `alib.place("{aid}", loc=(x,y,0), rot=deg)` or `alib.place_class("{rc}", ...)`','',
       '## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)']
    L+= [f'- {p["frame"]} box {p["box"]}: {p["cls"]}, {p["material"]}, {p["colour"]}, wear {p.get("wear")}, grain {p.get("grain")}, gloss {p.get("gloss")}' for p in R] or ['- none in the 265-patch set yet (INFERRED class match only)']
    L+=['','## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)','','| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |','|---|---|---|---|---|']
    for mat,m in mats.items():
        t=m['target']; L.append(f"| {mat} | {m['cls']} | {'%.0f/%.0f/%.1f'%(t['L'],t['C'],t['hf']) if t else '-'} | {'%s/%s/%s/%s'%tuple(m['raw'].values()) if m['raw'] else '-'} | {'%s/%s/%s/%s'%tuple(m['rick'].values())} |")
    if pr:
        L+=['','## Adjustment applied (params/'+aid+'.json)','']
        for mat,v in pr['materials'].items():
            L.append(f"- {mat}: " + ', '.join(f'{k} {v[k]}' for k in ('cls','Lgain','Cgain','Dgain','smooth','hue') if k in v))
    L+=['','## Notes','- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.',
        '- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).',
        f'- Sheet: sheets/{aid}.jpg']
    open(f'{OUT}/blueprints/{aid}.md','w').write('\n'.join(L)+'\n')
    rows.append((aid,rc,status))
json.dump(cat,open(f'{OUT}/catalog.json','w'),indent=1)
print(collections.Counter(r[2] for r in rows)); [print(*r) for r in rows if r[2]!='ok']
