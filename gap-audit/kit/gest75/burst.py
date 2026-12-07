import numpy as np,cv2,subprocess,glob,json,sys
def fr(v,t0,t1):
    f=glob.glob(f'/root/gap/rick/{v}_*.mp4')[0]
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-t',str(t1-t0),'-i',f,'-vf','scale=270:480,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(b,np.uint8).reshape(-1,480,270).astype(np.float32)
G=[('01',19.2,21.0,'shrug out'),('06',25.8,27.4,'shrug both'),('07',30.8,32.2,'wave'),('08',31.8,33.0,'hand to head'),('13',49.6,50.6,'hand to beanie'),('02',20.3,22.0,'show watch'),('11',29.2,31.2,'wave congrats'),('13',53.2,54.2,'key up'),('06',21.0,23.0,'hand up fingers'),('13',27.8,29.2,'stretch arm up'),('03',36.8,37.8,'wipe brow'),('09',2.8,3.8,'shrug+point')]
out={}
for v,t0,t1,name in G:
    a=fr(v,t0,t1); res=[]
    for i in range(len(a)-1):
        w=np.eye(2,3,dtype=np.float32)
        try:_,w=cv2.findTransformECC(a[i],a[i+1],w,cv2.MOTION_AFFINE,(3,50,1e-4),None,3)
        except cv2.error:pass
        pw=cv2.warpAffine(a[i],w,(270,480))
        res.append(float((np.abs(pw-a[i+1])[24:-24,16:-16]>30).mean()*100))
    out[f'{v}@{t0} {name}']=res
    print(f'#{v} {t0} {name:16s}',' '.join(f'{x:.0f}' if x>=0.5 else '.' for x in res))
json.dump(out,open('burst.json','w'))
