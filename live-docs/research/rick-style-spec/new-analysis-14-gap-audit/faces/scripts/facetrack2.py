"""Rick face-change cadence v2. usage: facetrack2.py VIDEO OUTJSON [STRIPDIR]
Seeds heads (heads.py, w>=70 px at 540x960) and follows each by template matching frame to frame (ends when
match score < .80 or box leaves frame). For each consecutive pair: crops 64x64 grey, best shift within +-3 px,
mean abs diff inside the face disc (r .38) -> 'd'. Face swaps/talk flaps = spikes over the track's noise floor."""
import cv2,numpy as np,sys,json,subprocess,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from heads import heads
vid,out=sys.argv[1],sys.argv[2]; strip=sys.argv[3] if len(sys.argv)>3 else None
W,H=540,960
p=subprocess.Popen(['ffmpeg','-v','error','-i',vid,'-vf',f'scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
yy,xx=np.mgrid[0:64,0:64]; disc=((xx-31.5)**2+(yy-31.5)**2)<(0.38*64)**2
def crop(g,b):
    x,y,w,h=b; return cv2.resize(g[y:y+h,x:x+w],(64,64),interpolation=cv2.INTER_AREA).astype(np.float32)
def adiff(a,b):
    best=1e9
    for dy in range(-3,4):
        for dx in range(-3,4):
            s=np.roll(np.roll(b,dy,0),dx,1); best=min(best,np.abs(a-s)[disc].mean())
    return best
act=[]; done=[]; f=0; frames={}
while True:
    buf=p.stdout.read(W*H*3)
    if len(buf)<W*H*3: break
    im=np.frombuffer(buf,np.uint8).reshape(H,W,3); g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    keep=[]
    for t in act:
        x,y,w,h=t['box'][-1]; m=int(0.25*w)
        x0,y0=max(0,x-m),max(0,y-m); x1,y1=min(W,x+w+m),min(H,y+h+m)
        win=g[y0:y1,x0:x1]
        if win.shape[0]<h or win.shape[1]<w: done.append(t); continue
        r=cv2.matchTemplate(win,t['tpl'],cv2.TM_CCOEFF_NORMED); _,sc,_,loc=cv2.minMaxLoc(r)
        if sc<0.80 or len(t['box'])>600: done.append(t); continue
        nb=(x0+loc[0],y0+loc[1],w,h); c=crop(g,nb)
        if np.percentile(c[disc],60)<150: done.append(t); continue
        t['d'].append(round(float(adiff(t['c'],c)),2)); t['sc'].append(round(float(sc),3))
        t['box'].append(nb); t['c']=c; t['tpl']=g[nb[1]:nb[1]+h,nb[0]:nb[0]+w].copy()
        if strip: t['crops'].append(cv2.resize(im[nb[1]:nb[1]+h,nb[0]:nb[0]+w],(96,96)))
        keep.append(t)
    act=keep
    if f%5==0:
        for hd in heads(im):
            x,y,w,h=[int(v) for v in hd[:4]]
            if w<70 or x<0 or y<0 or x+w>W or y+h>H: continue
            if any(abs(t['box'][-1][0]-x)<w*0.5 and abs(t['box'][-1][1]-y)<h*0.5 for t in act): continue
            act.append(dict(start=f,box=[(x,y,w,h)],d=[],sc=[],c=crop(g,(x,y,w,h)),tpl=g[y:y+h,x:x+w].copy(),
                            crops=[cv2.resize(im[y:y+h,x:x+w],(96,96))] if strip else []))
    f+=1
done+=act
res=[t for t in done if len(t['box'])>=20]
if strip:
    os.makedirs(strip,exist_ok=True)
    for i,t in enumerate(res[:40]):
        cs=t['crops'][:60]; rows=[np.hstack(cs[k:k+15]+[np.zeros((96,96,3),np.uint8)]*(15-len(cs[k:k+15]))) for k in range(0,len(cs),15)]
        cv2.imwrite(f"{strip}/t{i:02d}_f{t['start']}.jpg",np.vstack(rows))
    np.savez_compressed(f"{strip}/crops.npz",**{f"t{i:03d}_{t['start']}":np.array(t['crops'],np.uint8) for i,t in enumerate(res)})
json.dump(dict(video=os.path.basename(vid),frames=f,tracks=[dict(start=t['start'],box=t['box'],d=t['d'],sc=t['sc']) for t in res]),open(out,'w'))
print(os.path.basename(vid),f,'frames',len(res),'tracks >=20 f', sum(len(t['d']) for t in res),'pairs')
