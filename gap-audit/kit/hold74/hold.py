import sys,subprocess,numpy as np,glob,os,json
from PIL import Image
V='/root/gap/rick'
def frames(vid,t0,t1):
    f=glob.glob(f'{V}/{vid}_*.mp4')[0]
    cmd=['ffmpeg','-v','error','-ss',str(t0),'-t',str(t1-t0),'-i',f,'-vf','scale=270:480,format=gray','-f','rawvideo','-']
    b=subprocess.run(cmd,capture_output=True).stdout
    a=np.frombuffer(b,np.uint8).reshape(-1,480,270).astype(np.float32)
    return a
out={}
for vid,t0,t1 in [('05',9.6,10.6),('08',49.8,51.8),('11',39.8,43.2),('17',39.2,40.2),('22',48.3,50.8),('25',29.3,30.8),('25',33.3,35.2)]:
    a=frames(vid,t0,t1)
    d=np.abs(np.diff(a,axis=0))
    m=(d>12).mean(axis=(1,2))  # share of pixels changed
    ch=[i for i,x in enumerate(m) if x>0.002]
    out[f'{vid}@{t0}']=dict(n=len(a),changed=len(ch),idx=ch,share=[round(float(x),4) for x in m])
    print(vid,t0,'frames',len(a),'changed',len(ch),'of',len(m),'idx',ch)
    print('  ',' '.join(f'{x*100:.1f}' for x in m))
json.dump(out,open('hold.json','w'))
