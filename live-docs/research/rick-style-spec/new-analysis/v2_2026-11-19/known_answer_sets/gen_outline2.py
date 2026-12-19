import numpy as np, cv2, json, os
rng=np.random.default_rng(771903)
W,H,SS=1080,1920,3
truth=[]; frames=[]
def tex(shape,base,amp):
    n=rng.normal(0,1,(shape[0]//8+2,shape[1]//8+2,3)).astype(np.float32)
    n=cv2.resize(n,(shape[1],shape[0]),interpolation=cv2.INTER_CUBIC)
    return np.clip(np.array(base,np.float32)+n*amp,0,255)
for i in range(100):
    fw=float(rng.uniform(70,440)); fh=fw*rng.uniform(0.85,1.15)
    ink=float(np.round(rng.uniform(2,max(3,min(22,fw*0.075)))*2)/2)
    cx=rng.uniform(fw/2+80,W-fw/2-80); cy=rng.uniform(500,1050)
    bgk=rng.choice(['sky','wall','dark','split'])
    big=(H*SS,W*SS)
    if bgk=='sky': bg=tex(big,(235,200,150),6)
    elif bgk=='wall': bg=tex(big,(110,140,160),14)
    elif bgk=='dark': bg=tex(big,(55,50,60),8)
    else:
        bg=tex(big,(200,210,190),8); bg[:, :int(cx*SS)]=tex((big[0],int(cx*SS)),(60,70,95),8)
    img=bg.copy()
    inkc=np.array(rng.choice([(28,26,30),(35,30,45),(30,40,60)]),np.float32)
    skin=np.array(rng.choice([(150,190,240),(245,245,248),(170,205,245),(250,250,250),(95,130,200)]),np.float32)
    C=(int(cx*SS),int(cy*SS)); ax=(int(fw/2*SS),int(fh/2*SS))
    # neck/body below
    cv2.rectangle(img,(C[0]-ax[0]//2,C[1]),(C[0]+ax[0]//2,C[1]+ax[1]*2),(60,60,150),-1)
    cv2.rectangle(img,(C[0]-ax[0]//2,C[1]),(C[0]+ax[0]//2,C[1]+ax[1]*2),inkc.tolist(),int(ink*SS))
    hair=rng.random()<0.7; hat=rng.random()<0.3
    hair_arc=None
    if hair:
        a0=rng.uniform(180,330); span=rng.uniform(60,170); th=rng.uniform(0.12,0.4)*fw
        hc=inkc if rng.random()<0.6 else np.array((40,70,150),np.float32)
        cv2.ellipse(img,C,(int(ax[0]+th*SS),int(ax[1]+th*SS)),0,a0,a0+span,hc.tolist(),-1)
        hair_arc=[a0,span,th,hc.tolist()]
    # ink ring then fill
    cv2.ellipse(img,C,(int(ax[0]+ink*SS),int(ax[1]+ink*SS)),0,0,360,inkc.tolist(),-1,cv2.LINE_AA)
    fill=np.zeros(big,np.uint8); cv2.ellipse(fill,C,ax,0,0,360,255,-1,cv2.LINE_AA)
    yy,xx=np.mgrid[0:big[0],0:big[1]]
    shade=1.0-0.18*np.clip((xx-C[0])/(ax[0]+1),-1,1)*rng.choice([-1,1])
    sk=np.clip(skin[None,None,:]*shade[...,None],0,255)
    m=(fill/255.0)[...,None]; img=img*(1-m)+sk*m
    if hat:
        hb=int(fh*0.18*SS); cv2.rectangle(img,(C[0]-ax[0]-int(20*SS),C[1]-ax[1]-hb//3),(C[0]+ax[0]+int(20*SS),C[1]-ax[1]+hb),(230,230,235),-1)
        cv2.rectangle(img,(C[0]-ax[0]-int(20*SS),C[1]-ax[1]+hb-int(8*SS)),(C[0]+ax[0]+int(20*SS),C[1]-ax[1]+hb),inkc.tolist(),-1)
    # eyes, brows, mouth
    for sx in(-1,1):
        e=(int(C[0]+sx*ax[0]*0.38),int(C[1]-ax[1]*0.1)); cv2.circle(img,e,int(ax[0]*0.16),(250,250,250),-1,cv2.LINE_AA); cv2.circle(img,e,int(ax[0]*0.16),inkc.tolist(),max(1,int(ink*SS*0.5)),cv2.LINE_AA); cv2.circle(img,e,int(ax[0]*0.06),inkc.tolist(),-1,cv2.LINE_AA)
    cv2.ellipse(img,(C[0],int(C[1]+ax[1]*0.5)),(int(ax[0]*0.3),int(ax[1]*0.12)),0,0,180,inkc.tolist(),max(1,int(ink*SS*0.5)),cv2.LINE_AA)
    small=cv2.resize(img.astype(np.uint8),(W,H),interpolation=cv2.INTER_AREA)
    small=cv2.GaussianBlur(small,(0,0),0.6)
    am=float(rng.uniform(0.3,1.6)); rad=float(rng.uniform(0.8,2.0)); bl=cv2.GaussianBlur(small,(0,0),rad).astype(np.float32); small=np.clip(small.astype(np.float32)*(1+am)-bl*am,0,255).astype(np.uint8)
    frames.append(small)
    truth.append(dict(item=i+1,frame=i*3+2,cx=round(cx),cy=round(cy),fill_w_px=round(fw,1),ink_px=ink,bg=str(bgk),hair=hair_arc,hat=bool(hat)))
os.makedirs('/root/known/outline2/tmp',exist_ok=True)
k=0
for f in frames:
    for r in range(3):
        k+=1; cv2.imwrite(f'/root/known/outline2/tmp/{k:04d}.png',f)
json.dump(truth,open('/tmp/claude-0/-home-user/f6806010-d28e-5681-afd5-e08d3a95df38/scratchpad/.kt_orch/outline2_truth.json','w'),indent=0)
json.dump([dict(item=t['item'],frame=t['frame'],cx=t['cx'],cy=t['cy']) for t in truth],open('/root/known/outline2/items.json','w'))
