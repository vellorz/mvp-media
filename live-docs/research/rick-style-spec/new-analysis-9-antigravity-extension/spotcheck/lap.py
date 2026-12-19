import sys,subprocess,numpy as np,json
v=sys.argv[1]; W,H=540,960
p=subprocess.Popen(['ffmpeg','-v','quiet','-i',v,'-vf',f'scale={W}:{H},format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE)
L=[];i=0
while True:
    b=p.stdout.read(W*H)
    if len(b)<W*H: break
    i+=1
    if i%6: continue
    f=np.frombuffer(b,np.uint8).reshape(H,W).astype(np.float32)
    f=f[:int(H*0.68)]  # above caption band
    lap=-4*f[1:-1,1:-1]+f[:-2,1:-1]+f[2:,1:-1]+f[1:-1,:-2]+f[1:-1,2:]
    L.append(lap.var())
print(json.dumps(dict(v=v.split('/')[-1][:12],lap540_med=round(float(np.median(L)),1),p25=round(float(np.percentile(L,25)),1),p75=round(float(np.percentile(L,75)),1))))
