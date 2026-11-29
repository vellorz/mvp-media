"""Rule 430 comic gag textures (Amsterdam builder, shared via handoff/2026-11-29_sunday-run/shared-rig/).
Face / head hue swaps are DRAWN INTO THE HEAD CARD (never made by the post grade): skin pixels of an existing head texture are
re-coloured toward a tone; ink, eyes, teeth, mouth, hair and hats are untouched. Run AFTER cast.py, same tex folder.
  python3 gag_tex.py CHAR:FACE:TONE[:STEPS] ...      e.g. teach:embarrassed:blush:5  friend:shock:rage:2
Writes {char}_h_{face}~{tone}{k}.png for k=1..STEPS (k=STEPS = full tone) and the same for the char's 'blink' face, plus
gag_neck.json (neck disc colour per step) for gags.py. Tones from the Antigravity extension EG-19 / vocabulary #10 (Rick #31 blush
#ced1de -> #e37a73, #03 plum fury #7e4089, #31 sage sickness #98b5a1, #16 crimson rage)."""
import sys, json, os
import numpy as np
from PIL import Image
T='/root/cc/tex/'
TONES={'blush':(227,122,115),'rage':(214,58,52),'plum':(126,64,137),'sick':(152,181,161),'envy':(132,186,112)}
C=json.load(open('/root/cc/src/cast.json'))
def skin_of(n):
    s=C[n].get('skin',(251,244,241))
    if isinstance(s,str):
        import expressions as X; s=X.SKIN.get(s,(251,244,241))
    return np.array(s[:3],float)
def tint(path,skin,tone,k):
    im=np.array(Image.open(path).convert('RGBA')).astype(float); rgb=im[...,:3]; a=im[...,3]
    r=rgb/np.maximum(skin,1)                        # per-channel ratio to the skin colour
    lum=r.mean(-1); spread=r.max(-1)-r.min(-1)
    m=(a>8)&(spread<0.05)&(lum>0.70)&(lum<1.03)    # skin-shaded pixels only (shading keeps the ratio equal on all channels)
    tgt=skin+(np.array(tone,float)-skin)*k          # the new skin colour for this step
    out=rgb.copy(); out[m]=np.clip(lum[m,None]*tgt,0,255)
    im[...,:3]=out; return Image.fromarray(im.astype(np.uint8)),int(m.sum())
NECK={}
for arg in sys.argv[1:]:
    p=arg.split(':'); n,fk,tone=p[0],p[1],p[2]; steps=int(p[3]) if len(p)>3 else 1
    sk=skin_of(n)
    for i in range(1,steps+1):
        k=i/steps
        for f in {fk,'blink'}:
            src=f'{T}{n}_h_{f}.png'
            if not os.path.exists(src): continue
            im,cnt=tint(src,sk,TONES[tone],k); im.save(f'{T}{n}_h_{f}~{tone}{i}.png')
            if f==fk: print('GAGTEX',n,f,tone,i,'skin px',cnt)
        NECK[f'{n}~{tone}{i}']=[int(v) for v in sk+(np.array(TONES[tone])-sk)*k]
old=json.load(open(T+'gag_neck.json')) if os.path.exists(T+'gag_neck.json') else {}
old.update(NECK); json.dump(old,open(T+'gag_neck.json','w'),indent=0); print('GAGTEX_OK',len(NECK))
