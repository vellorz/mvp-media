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
BOXES=json.load(open('/root/cc/boxes.json'))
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
    o2=g['torsofix'](o2,[(c['torso'],c['key_side']) for c in BOXES.get(key,[]) if c.get('torso') and not c.get('back')])   # r20c (row 10)
    _fm=f'/root/cc/blend/fgmask/fg_{f:04d}.png'
    if os.path.exists(_fm):   # r19b (row 16): defocused occluder stays soft: no delivery sharpen / noise inside its matte (lens blur after the grade)
        import cv2 as _cv; _m=np.clip(np.asarray(Image.open(_fm).convert("L").resize((o2.shape[1],o2.shape[0])),np.float32)[...,None]/255.0*1.8,0,1)
        o2=o2*(1-_m)+_cv.GaussianBlur(o2.astype(np.float32),(0,0),7.0*o2.shape[1]/1080)*_m
    im=Image.fromarray((o2*255+0.5).astype(np.uint8)).convert('RGBA')
    cur=[c for c in g['CAPS'] if c[0]<=f<c[2]] or [min(g['CAPS'],key=lambda c:abs(c[0]-f))]
    sb=g['plate_bright'](o); lay,_=g['cap_layer'](cur[0][1],sb); SCR[f'{n}_{f:04d}']=dict(scrim=sb,box=g['CAPBOX']); im.alpha_composite(lay)
    im.convert('RGB').save(f'{OUTD}/{n}_{f:04d}.png'); print('GRADED',n,f,'vig',round(vk,3),flush=True)
if not os.environ.get('REUSE'): json.dump(SCR,open('/root/cc/scrim.json','w'))
if not os.environ.get('REUSE'): pickle.dump(GP,open(GPF,'wb'))
