# Text-in-border margin probe (owner Nov 30 22:34Z): text inside a bordered panel must be centred with balanced margins.
# For each panel: ink bbox of pixels near the text colour; FAIL if top/bottom or left/right margins differ by > 8 % of the
# panel size, or any margin < 8 % of the panel size.
import numpy as np, sys
from PIL import Image
T='/root/cc/tex/'
P=[('book_cover.png',(100,140,924,364),(240,210,120),'SINT'),('book_cover.png',(100,350,924,560),(240,210,120),'NIKOLAAS'),('book_cover.png',(100,1197,924,1300),(240,210,120),'1850'),('cal4.png',(0,340,1024,1300),(40,34,40),'day'),
   ('cal5.png',(0,96,1024,340),(255,255,255),'month'),('cal5.png',(0,340,1024,1300),(40,34,40),'day'),
   ('sign_boek.png',(28,28,2020,392),(240,214,140),'text'),('sign_school.png',(28,28,2020,392),(240,226,190),'text'),
   ('sign_welkom.png',(28,28,2020,392),(255,250,240),'text'),('board_1850.png',(36,36,1500,860),(232,232,222),'lines')]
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
