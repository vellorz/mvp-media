# Text-in-border margin probe (owner Nov 30 22:34Z): text inside a bordered panel must be centred with balanced margins.
# For each panel: ink bbox of pixels near the text colour; FAIL if top/bottom or left/right margins differ by > 8 % of the
# panel size, or any margin < 8 % of the panel size.
import numpy as np, sys
from PIL import Image
T='/root/cc/tex/'
P=[(f'cal{y}.png',(0,0,512,160),(250,240,220),'year') for y in (1897,1898,1899,1900)]+[(f'plq{k}.png',(50,50,974,250),(240,214,140),'text') for k in range(5)]
P+=[('dyn_label.png',(0,70,512,186),(120,30,30),'text'),('sign_bank.png',(50,50,1486,334),(240,220,160),'text'),('sign_hall.png',(50,50,1998,334),(246,222,140),'text'),('sign_club.png',(50,50,1998,334),(240,214,150),'text'),('banner1901.png',(50,50,1998,462),(246,222,140),'text')]
bad=0; out=[]
for f,(x0,y0,x1,y1),col,lab in P:
    a=np.asarray(Image.open(T+f).convert('RGB')).astype(int)[y0:y1,x0:x1]
    m=(np.abs(a-np.array(col)).sum(2)<70)
    # drop speckle: keep rows/cols with real ink
    ys=np.nonzero(m.sum(1)>max(3,m.shape[1]*0.004))[0]; xs=np.nonzero(m.sum(0)>max(3,m.shape[0]*0.004))[0]
    if not len(ys): out.append(f'NOINK {f} {lab}'); bad+=1; continue
    H,W=m.shape; t,b,l,r=ys[0]/H,(H-1-ys[-1])/H,xs[0]/W,(W-1-xs[-1])/W
    ok=abs(t-b)<=0.08 and abs(l-r)<=0.08 and min(t,b,l,r)>=0.08
    bad+=not ok; out.append(f'{"PASS" if ok else "FAIL"} {f} {lab}: margins top {t:.2f} bottom {b:.2f} left {l:.2f} right {r:.2f}')
print('\n'.join(out)); print('RESULT','PASS' if not bad else f'FAIL ({bad})')
