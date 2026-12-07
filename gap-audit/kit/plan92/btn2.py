import sys,glob,subprocess,numpy as np
sys.path.insert(0,'/root/mm/gap-audit/kit/plan92'); from verbplan import load_json3
W,H=90,160
def frames(v):
    f=glob.glob(f'/root/gap/rick/{v}_*.mp4')[0]
    r=subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-vf',f'fps=30,scale={W}:{H},format=gray','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,H,W).astype(np.float32)
cut=[];dis=[];dlen=[]
for v in sys.argv[1:]:
    F=frames(v); d1=np.abs(np.diff(F,axis=0)).mean((1,2)); d8=np.r_[np.zeros(8),np.abs(F[8:]-F[:-8]).mean((1,2))]; base=np.median(d1)
    w=load_json3(glob.glob(f'/root/gap/rick/{v}_*.json3')[0])
    for j,(t,x) in enumerate(w[:-1]):
        if not x.rstrip('"').endswith(('.','!','?')): continue
        f0=int(t*30)+6; nf=int(w[j+1][0]*30)
        for i in range(f0,min(f0+90,len(d1)-2)):
            if d1[i]>15 and d1[i]>4*max(d1[i-2],d1[i+2] if i+2<len(d1) else 0,0.5): cut.append(i-nf); break
            if d8[i]>28:
                # dissolve: walk back to where per-frame change first rises (start) and forward to where it settles (end)
                s=i-8
                while s<i and d1[s]<=max(2.5*base,1.5): s+=1
                while s>i-20 and d1[s-1]>max(2.5*base,1.5): s-=1
                e=i
                while e<len(d1)-1 and e<i+20 and d1[e]>max(2.5*base,1.5): e+=1
                dis.append(s-nf); dlen.append(e-s); break
p=lambda a:(np.median(a),np.percentile(a,25),np.percentile(a,75)) if a else None
print('hard cuts n',len(cut),'vs next word median/IQR',p(cut)); print('dissolves n',len(dis),'START vs next word',p(dis),'length',p(dlen))
