import bpy, sys, json, numpy as np, collections
# usage: blender -b --python trace2.py -- OUTJSON name:png:x:y [name:png:x:y ...]
a=sys.argv[sys.argv.index('--')+1:]; outj=a[0]; res={}; import os; LT=float(os.environ.get('LT','165')); LD=float(os.environ.get('LD','140'))
def sh(m,dy,dx):
    r=np.zeros_like(m)
    ys=slice(max(dy,0),m.shape[0]+min(dy,0)); yd=slice(max(-dy,0),m.shape[0]+min(-dy,0))
    xs=slice(max(dx,0),m.shape[1]+min(dx,0)); xd=slice(max(-dx,0),m.shape[1]+min(-dx,0))
    r[ys,xs]=m[yd,xd]; return r
for spec in a[1:]:
    p=spec.split('|'); name,png,sx,sy=p[:4]; sx=int(sx); sy=int(sy); mode=p[4] if len(p)>4 else 'lum'
    im=bpy.data.images.load(png); W,H=im.size
    px=np.array(im.pixels[:],dtype=np.float32).reshape(H,W,4)[::-1,:,:3]*255
    cream=(px[:,:,0]>225)&(px[:,:,1]>200)&(px[:,:,2]>170)&((px[:,:,0]-px[:,:,2])<75)
    # snap seed to nearest cream pixel
    ys_,xs_=np.where(cream[max(0,sy-60):sy+60,max(0,sx-60):sx+60]); 
    if len(ys_)==0: res[name]={'error':'no cream near seed'}; continue
    ys_=ys_+max(0,sy-60); xs_=xs_+max(0,sx-60); k=np.argmin((ys_-sy)**2+(xs_-sx)**2); sy,sx=int(ys_[k]),int(xs_[k])
    lumf=px.mean(axis=2); ok=(np.abs(px-px[sy,sx]).sum(axis=2)<45) if mode=='col' else (lumf>LT)
    mask=np.zeros((H,W),bool); q=collections.deque([(sy,sx)]); mask[sy,sx]=True
    while q:
        y,x=q.popleft()
        for ny,nx in((y+1,x),(y-1,x),(y,x+1),(y,x-1)):
            if 0<=ny<H and 0<=nx<W and ok[ny,nx] and not mask[ny,nx]: mask[ny,nx]=True; q.append((ny,nx))
    ys=np.where(mask.any(axis=1))[0]; xs=np.where(mask.any(axis=0))[0]
    iw=xs.max()-xs.min()+1; ih=ys.max()-ys.min()+1
    # close holes per row (features): fill between row extents
    filled=np.zeros_like(mask)
    for y in ys:
        r=np.where(mask[y])[0]; filled[y,r.min():r.max()+1]=True
    lum=px.mean(axis=2); dark=lum<LD
    m=filled.copy(); lim=int(round(0.06*iw))
    for i in range(lim):
        n=m.copy()
        for dy,dx in((1,0),(-1,0),(0,1),(0,-1)): n|=sh(m,dy,dx)&dark
        if (n==m).all(): break
        m=n
    oy=np.where(m.any(axis=1))[0]; y0,y1=oy.min(),oy.max(); hh=y1-y0+1
    ext=[]
    for y in range(y0,y1+1):
        r=np.where(m[y])[0]; ext.append((int(r.min()),int(r.max())))
    wid=np.array([e[1]-e[0]+1 for e in ext],float); wmax=wid.max(); wy=int(np.argmax(wid))
    samp=[float(wid[min(hh-1,int(round(k/50*(hh-1))))]/wmax) for k in range(51)]
    # edge-clean: crown/chin samples can be 0 -> keep
    res[name]={'H/W':hh/wmax,'widest':wy/(hh-1),'inner_HW':ih/iw,'ink_px':float(wmax-iw)/2,'iw':int(iw),'seed':[sx,sy],'area_ratio':float(filled.sum())/(wmax*hh),'samples':samp,'box':[int(min(e[0] for e in ext)),int(y0),int(wmax),int(hh)]}
    print(name,'H/W %.3f widest %.2f inner %.3f ink %.1f area %.2f'%(hh/wmax,wy/(hh-1),ih/iw,(wmax-iw)/2,filled.sum()/(wmax*hh)),flush=True)
    # overlay crop
    pad=40; x0=max(0,int(min(e[0] for e in ext))-pad); x1=min(W,x0+int(wmax)+2*pad); cy0=max(0,y0-pad); cy1=min(H,y1+pad)
    o=px/255.0
    for k,(y,e) in enumerate(zip(range(y0,y1+1),ext)): o[y,e[0]]=[1,0,0]; o[y,e[1]]=[1,0,0]
    o[y0,ext[0][0]:ext[0][1]+1]=[1,0,0]
    crop=o[cy0:cy1,x0:x1]; h,w,_=crop.shape
    b=np.concatenate([crop[::-1],np.ones((h,w,1),np.float32)],axis=2)
    im2=bpy.data.images.new('ov'+name,w,h); im2.pixels=b.ravel().tolist(); im2.filepath_raw=outj.replace('.json','_'+name+'.png'); im2.file_format='PNG'; im2.save()
json.dump(res,open(outj,'w'))



