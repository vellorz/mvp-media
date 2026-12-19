import sys,subprocess,numpy as np,json
v=sys.argv[1]; W,H=270,480
p=subprocess.Popen(['ffmpeg','-v','quiet','-i',v,'-vf',f'scale={W}:{H},format=rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE)
L=[];P2=[];P98=[];S=[];V=[];i=0
yy,xx=np.mgrid[0:H,0:W]
cm=(((yy<H*0.1)|(yy>H*0.9))&((xx<W*0.1)|(xx>W*0.9)))
cen=((abs(yy-H/2)<H*0.15)&(abs(xx-W/2)<W*0.15))
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    i+=1
    if i%3: continue
    f=np.frombuffer(b,np.uint8).reshape(H,W,3).astype(np.float32)/255
    y=0.2126*f[...,0]+0.7152*f[...,1]+0.0722*f[...,2]
    mx=f.max(2);mn=f.min(2);s=np.where(mx>0,(mx-mn)/np.maximum(mx,1e-6),0)
    L.append(y.mean());P2.append(np.percentile(y,2));P98.append(np.percentile(y,98));S.append(s.mean())
    V.append(y[cm].mean()/max(y[cen].mean(),1e-3))
print(json.dumps(dict(v=v.split('/')[-1][:2],luma=round(float(np.mean(L)),3),minluma_1s=round(float(min(np.convolve(L,np.ones(10)/10,'valid'))),3),p2=round(float(np.median(P2)),3),p98=round(float(np.median(P98)),3),sat=round(float(np.mean(S)),3),vig=round(float(np.median(V)),3),vigmin=round(float(np.percentile(V,5)),3))))
