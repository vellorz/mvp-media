# Grade raw style stills with post_sth.py's own chain (solve per frame, finish, floor, bloom, vignette, caption of that frame).
# python3 stylepost.py IN_DIR OUT_DIR    (IN files <shot>_<frame>.png at any scale)
import sys, os, glob, numpy as np, json
SCR={}
import pickle
GPF='/root/cc/gradeparams.pkl'; GP=pickle.load(open(GPF,'rb')) if os.path.exists(GPF) else {}
src=open('/root/cc/src/post_sth.py').read().split("if __name__=='__main__':")[0]
IN,OUTD=sys.argv[1],sys.argv[2]; os.makedirs(OUTD,exist_ok=True)
sys.argv=['post_sth.py','/nonexistent','/tmp/x.mp4','0.75']; g={'__name__':'stylepost'}; exec(src,g)
from PIL import Image
BOXES=json.load(open('/root/cc/boxes.json')); TGT={}; GAINS=(json.load(open('/root/cc/torsogain.json')) if os.environ.get('REUSE') and os.path.exists('/root/cc/torsogain.json') else {})
sys.path.insert(0,'/root/cc/lc_mask'); import lookcore as LC   # r25: the closed torso loop uses the official mask checker (a76lkz 4792674) and its torso-card mask
for p in sorted(glob.glob(f'{IN}/S*_*.png')):
    n,f=os.path.basename(p)[:-4].split('_'); f=int(f)
    raw=np.asarray(Image.open(p).convert('RGB').resize((g['W'],g['H']),Image.LANCZOS),np.float32)/255
    g['PROT'][0]=True; b=g['solve']([raw[::8,::8]],g['TINT'][n],g['LT'][n],g['VIG'][n])
    vk=g['VIG'][n]
    def chain(img,bb,vk_):
        o=g['finish'](g['apply'](img,bb))
        o=g['hifloor'](o) if n in g['HIFLOOR'] else g['hispike'](g['hifloor'](o,0.95,1.15))
        if n=='S17' and str(f) in g['PQ']: o=g['truepost'](o,g['PQ'][str(f)])
        o=g['floor_'](g['vig'](g['bloom'](g['floor_'](o),g['BLOOM']),vk_))
        o=g['redcap'](g['hicap'](g['toe'](g['hispike'](o,0.96),0.09)))
        if n=='S17': o=g['floor_'](g['hotcap'](o))
        return o
    if True:   # r11 (row 5): bisect the vignette on the WHOLE chain (finish/spike/bloom moved S05 from 0.83 to 0.70)
        lo_,hi_=(0.0 if n in g['INTR'] else -0.15),0.98; VT=(0.37 if n=='S14' else 0.36) if n in g['INTR'] else 0.80; sm=raw[::4,::4]
        for _ in range(12):
            k=(lo_+hi_)/2; r=g['vratio'](chain(sm,b[1],k))
            if r>VT: lo_=k
            else: hi_=k
        vk=(lo_+hi_)/2
    key=f'{n}_{f:04d}'
    if os.environ.get('REUSE') and key in GP: b=(b[0],GP[key][0])+tuple(b[2:]); vk=GP[key][1]   # seed-pair still: the shot's grade is fixed (as in the video), not re-solved
    else: GP[key]=(b[1],vk)
    o=chain(raw,b[1],vk)
    if n in g['EXPO']: o=np.clip(o*g['EXPO'][n],0,1)   # r20d (row 1)
    HB=[c['head'] for c in BOXES.get(key,[]) if not c.get('back')]
    if n=='S09' and 918<=f<=980: HB=[]   # r15: the rage-red hue-swap gag is not skin (lookcheck skips gag frames too)
    o2=g['skinfix'](g['outcap'](g['hicap'](g['deliver'](o))),HB); o2=g['skinfix'](g['outcap'](g['hispike'](o2,0.955,0.6)),HB)   # r13: the peach faces drop p98, re-spike the real highlights
    TB=[(c['torso'],c['key_side'],c['name']) for c in BOXES.get(key,[]) if c.get('torso') and not c.get('back')]
    pre=o2.copy(); TG={c[2]:0.135 for c in TB}
    def _tfm(x,b_,ks,tg_,sel):   # r25: torsofix on EXACTLY the checker's pixels (torso-card mask minus ink, modal colour tol 90, same column rule)
        H_,W_=x.shape[:2]; x0,y0,x1,y1=LC.box_px(b_)
        reg=x[y0:y1,x0:x1]; r8=np.clip(reg*255+0.5,0,255).astype(np.uint8); ink=LC.ink_mask(r8).astype(bool); sm=sel[y0:y1,x0:x1]&~ink
        if sm.sum()<50: return x
        k_,_=LC._modal_chroma(r8[sm].astype(np.float32)); keep=np.zeros(sm.shape,bool); keep[sm]=k_
        lum=LC.luma(r8).astype(np.float32); t=np.where(keep,lum,np.nan)
        ok=np.sum(keep,0)>=max(3,sel[y0:y1,x0:x1].sum(0).max()//5)
        if ok.sum()<6: return x
        idx=np.where(ok)[0]; cols=np.nanmedian(t[:,idx],0); hi=np.percentile(cols,90)
        u=(idx-idx[0])/max(1,idx[-1]-idx[0]); u=u if ks=='left' else 1-u
        T=hi*(1-tg_/0.8*u); gi=np.clip(T/np.maximum(cols,1e-3),0.4,2.0); gg=np.interp(np.arange(keep.shape[1]),idx,gi)   # r27: gain on every column (no lifted stripe)
        _k=max(3,(len(gg)//6)|1); gg=np.convolve(np.pad(gg,_k//2,mode='edge'),np.ones(_k)/_k,'valid'); REC.append((n_rec[0],int(x0),[float(v) for v in gg])); return _apply(x,x0,gg,sel)   # r27: whole torso-card height (no hard box edge)   # gain on the WHOLE torso card (a lighting falloff), so the modal subset cannot flip
    def _apply(x,x0,gg,sel):   # r27: one torso gain profile; pure red pixels (bow ties, row 25 red emissive) keep their own value
        gg=np.asarray(gg,np.float32); col=x[:,x0:x0+len(gg)]; red=(col[...,0]>0.35)&(col[...,1]<0.4*col[...,0])&(col[...,2]<0.4*col[...,0])
        m=(sel[:,x0:x0+len(gg)]&~red)[...,None].astype(np.float32); col[:]=np.clip(col*(1-m)+col*gg[None,:col.shape[1],None]*m,0,1); return x
    REC=[]; n_rec=['']
    def final(o2,stored=None):
        o2=o2.copy(); REC.clear()
        for b_,k_,n_ in TB:
            _s=_sel(n_,o2)
            if _s is None: continue
            n_rec[0]=n_
            if stored is not None:   # REUSE / seed pair / video: the main still's own gains, so render noise is not re-fitted (row 27)
                for nn_,x0_,gg_ in stored:
                    if nn_==n_: o2=_apply(o2,x0_,gg_,_s); REC.append((nn_,x0_,gg_))
            else:
                for _r in range(2): o2=_tfm(o2,b_,k_,TG[n_],_s)
        for _r in range(3): o2=g['torsofix'](o2,[(b_,k_,TG[n_]) for b_,k_,n_ in TB if _sel(n_,o2) is None])   # r20c (row 10); r22: 3 passes, the modal garment colour is re-read after each (overlapping torsos, shirt vs coat)
        _fm=f'/root/cc/blend/fgmask/fg_{f:04d}.png'
        if os.path.exists(_fm):   # r19b (row 16): defocused occluder stays soft: no delivery sharpen / noise inside its matte (lens blur after the grade)
            import cv2 as _cv; _m=np.clip(np.asarray(Image.open(_fm).convert("L").resize((o2.shape[1],o2.shape[0])),np.float32)[...,None]/255.0*1.8,0,1)
            o2=o2*(1-_m)+_cv.GaussianBlur(o2.astype(np.float32),(0,0),3.0*o2.shape[1]/1080)*_m   # r25 (row 16 edge measurer 5bd0bd6: 7 px on top of the lens blur read 15 px)
        im=Image.fromarray((np.clip(o2,0,1)*255+0.5).astype(np.uint8)).convert('RGBA')
        cur=[c for c in g['CAPS'] if c[0]<=f<c[2]] or [min(g['CAPS'],key=lambda c:abs(c[0]-f))]
        sb=g['plate_bright'](o); lay,_=g['cap_layer'](cur[0][1],sb); SCR[f'{n}_{f:04d}']=dict(scrim=sb,box=g['CAPBOX']); im.alpha_composite(lay)
        return im
    # r22 (row 10): closed loop on the FINAL frame (after the occluder blur and the caption), measured with the look check's own torso_falloff
    _MM=json.load(open('/root/cc/maskbox/maskmap.json')) if os.path.exists('/root/cc/maskbox/maskmap.json') else {}; _np=f'/root/cc/maskbox/{key}_ids.npy'
    def _sel(n_,A_):
        mid=_MM.get(key,{}).get(n_)
        if mid is None or not os.path.exists(_np): return None
        import cv2 as _cv; LC.W,LC.H=A_.shape[1],A_.shape[0]
        if LC.MASKS.get(key) is None or LC.MASKS[key].shape!=A_.shape[:2]: LC.MASKS[key]=_cv.resize(np.load(_np).astype(np.int16),(A_.shape[1],A_.shape[0]),interpolation=_cv.INTER_NEAREST)
        return LC.cmask(key,mid,1)
    best=None
    _st=GAINS.get(key) if os.environ.get('REUSE') else None
    for it_ in range(1 if _st is not None else 14):
        im=final(pre,_st); A_=np.asarray(im.convert('RGB')); bad=0; fos={}
        for b_,k_,n_ in TB:
            fo=LC.torso_falloff(A_,b_,_sel(n_,A_))['falloff']; fos[n_]=fo
            if not (0.105<=fo<=0.145):
                bad+=1; TG[n_]=float(np.clip(TG[n_]*0.125/fo,0.02,0.40)) if fo>0.005 else float(np.clip(TG[n_]*0.8,0.02,0.40))
        if best is None or bad<best[0]: best=(bad,im,dict(TG),fos,list(REC))
        if not bad: break
    im=best[1]; TG=best[2]; print('TORSO',key,{k:round(v,3) for k,v in best[3].items()},flush=True)
    TGT[key]=TG; GAINS[key]=best[4]
    im.convert('RGB').save(f'{OUTD}/{n}_{f:04d}.png'); print('GRADED',n,f,'vig',round(vk,3),flush=True)
if not os.environ.get('REUSE'): json.dump(SCR,open('/root/cc/scrim.json','w'))
if not os.environ.get('REUSE'): json.dump(GAINS,open('/root/cc/torsogain.json','w')); pickle.dump(GP,open(GPF,'wb')); json.dump(TGT,open('/root/cc/torsotgt.json','w'),indent=1)
