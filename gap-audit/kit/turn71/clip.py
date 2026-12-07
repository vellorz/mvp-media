from PIL import Image,ImageDraw
import glob
# our schedule (30 fps, on ones), from Rick #11 8.5 s: hold, blink+dip 2 f, open, 45/70/100 deg, back
S=[('te_+000',0,1),('te_+000',0,1),('tb_+000',-0.04,0.95),('tb_+000',-0.06,0.93),('te_+000',-0.02,0.98),('te_-045',0,1),('te_-070',0,1),('te_-100',0,1)]+[('te_-180',0,1)]*13
import os
if not os.path.exists('te_+180.png'): os.system('python3 sphere.py /root/cc/tex/teacher_h_neutral@F.png /root/cc/tex/teacher_h_back.png te 180 30')
R=sorted(glob.glob('rk/r_*.png'))
for k,(n,dy,sq) in enumerate(S):
    r=Image.open(R[min(k,len(R)-1)]).convert('RGB'); W,H=r.size
    o=Image.new('RGB',(W,H),(120,160,200)); h=Image.open(n+'.png').convert('RGBA'); hs=int(W*0.80)
    h=h.resize((int(hs*(2-sq)),int(hs*sq))); o.paste(h,((W-h.width)//2,int(H*0.08+H*(-dy)*1.0+hs*(1-sq))),h)
    t=Image.new('RGB',(W*2+6,H),'white'); t.paste(r,(0,0)); t.paste(o,(W+6,0)); ImageDraw.Draw(t).text((W+12,6),f'ours f{k}',fill=(0,0,0)); t.save(f'rk/c_{k:02d}.png')
