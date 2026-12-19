import sys,subprocess,numpy as np,json
v=sys.argv[1]; W,H=1080,1920
p=subprocess.Popen(['ffmpeg','-v','quiet','-i',v,'-vf',f'scale={W}:{H}:flags=bicubic,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE)
L=[];i=0
while True:
    b=p.stdout.read(W*H)
    if len(b)<W*H: break
    i+=1
    if i%15: continue
    f=np.frombuffer(b,np.uint8).reshape(H,W).astype(np.float32)
    lap=-4*f[1:-1,1:-1]+f[:-2,1:-1]+f[2:,1:-1]+f[1:-1,:-2]+f[1:-1,2:]
    L.append(lap.var())
print(json.dumps(dict(v=v.split('/')[-1][:12],lap1080_med=round(float(np.median(L)),1))))
