# Grade raw style stills with post_sth.py's own chain (solve per frame, finish, floor, bloom, vignette, caption of that frame).
# python3 stylepost.py IN_DIR OUT_DIR    (IN files <shot>_<frame>.png at any scale)
import sys, os, glob, numpy as np, json
SCR={}
src=open('/root/cc/src/post_sth.py').read().split("if __name__=='__main__':")[0]
IN,OUTD=sys.argv[1],sys.argv[2]; os.makedirs(OUTD,exist_ok=True)
sys.argv=['post_sth.py','/nonexistent','/tmp/x.mp4','0.75']; g={'__name__':'stylepost'}; exec(src,g)
from PIL import Image
for p in sorted(glob.glob(f'{IN}/S*_*.png')):
    n,f=os.path.basename(p)[:-4].split('_'); f=int(f)
    raw=np.asarray(Image.open(p).convert('RGB').resize((g['W'],g['H']),Image.LANCZOS),np.float32)/255
    g['PROT'][0]=True; b=g['solve']([raw[::8,::8]],g['TINT'][n],g['LT'][n],g['VIG'][n])
    vk=g['VIG'][n]
    if True:
        lo_,hi_=0.0,0.9; VT=0.38 if n in g['INTR'] else 0.80
        for _ in range(14):
            k=(lo_+hi_)/2; r=g['vratio'](g['vig'](g['apply'](raw[::8,::8],b[1]),k))
            if r>VT: lo_=k
            else: hi_=k
        vk=(lo_+hi_)/2; b=g['solve']([raw[::8,::8]],g['TINT'][n],g['LT'][n],vk)
    o=g['finish'](g['apply'](raw,b[1]))
    o=g['hifloor'](o) if n in g['HIFLOOR'] else g['hispike'](g['hifloor'](o,0.95,1.15))
    if n=='S17' and str(f) in g['PQ']: o=g['truepost'](o,g['PQ'][str(f)])
    o=g['floor_'](g['vig'](g['bloom'](g['floor_'](o),g['BLOOM']),vk))
    if n=='S17': o=g['floor_'](g['hotcap'](o))
    im=Image.fromarray((g['deliver'](o)*255+0.5).astype(np.uint8)).convert('RGBA')
    cur=[c for c in g['CAPS'] if c[0]<=f<c[2]] or [min(g['CAPS'],key=lambda c:abs(c[0]-f))]
    sb=g['plate_bright'](o); SCR[f'{n}_{f:04d}']=sb; lay,_=g['cap_layer'](cur[0][1],sb); im.alpha_composite(lay)
    im.convert('RGB').save(f'{OUTD}/{n}_{f:04d}.png'); print('GRADED',n,f,'vig',round(vk,3),flush=True)
json.dump(SCR,open('/root/cc/scrim.json','w'))
