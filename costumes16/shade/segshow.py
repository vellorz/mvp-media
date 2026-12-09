import json,sys,cv2,numpy as np
from PIL import Image,ImageDraw
from seg import segment
S=json.load(open('seeds.json')); KK=json.load(open('kern.json')) if __import__('os').path.exists('kern.json') else {}
keys=list(S)[int(sys.argv[1]):int(sys.argv[2])]; tiles=[]
for k in keys:
    f=k.split(':')[0]; rgb=np.asarray(Image.open('rk/%s.png'%f).convert('RGB')); H,W=rgb.shape[:2]
    sx,sy=int(S[k][0]*W),int(S[k][1]*H); r,base=segment(rgb,(sx,sy),KK.get(k,5))
    ys,xs=np.nonzero(r); x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max(); pad=40
    ov=rgb.copy(); ov[base]=(ov[base]*0.6+np.array([255,0,255])*0.4).astype(np.uint8)
    e=r^cv2.erode(r.astype(np.uint8),np.ones((7,7))).astype(bool); ov[e]=(0,255,0)
    c=Image.fromarray(ov[max(0,y0-pad):y1+pad,max(0,x0-pad):x1+pad]); c=c.resize((max(1,int(c.width*300/c.height)),300))
    ImageDraw.Draw(c).text((2,2),k,fill=(255,255,0)); tiles.append(c)
Sh=Image.new('RGB',(sum(t.width+6 for t in tiles),300),'white'); x=0
for t in tiles: Sh.paste(t,(x,0)); x+=t.width+6
Sh.save(sys.argv[3],quality=85)
