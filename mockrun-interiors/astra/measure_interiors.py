import os,sys,json
os.environ.update(TEMP='D:/AI/mockrun/s2_astra/tmp',TMP='D:/AI/mockrun/s2_astra/tmp',OPENCV_OPENCL_RUNTIME='disabled')
from pathlib import Path
import cv2 as c,numpy as np
c.setNumThreads(1)
os.chdir(Path(__file__).parent)
videos=sorted(Path('D:/AI/rick-reference').glob('*.mp4'))
frames=Path('work/frames')
frames.mkdir(parents=True,exist_ok=True)
def detect(v):
    cap=c.VideoCapture(str(v),c.CAP_FFMPEG,[c.CAP_PROP_N_THREADS,2,c.CAP_PROP_OPEN_TIMEOUT_MSEC,240000,c.CAP_PROP_READ_TIMEOUT_MSEC,240000])
    fps=cap.get(5)
    step=max(1,round(fps/10))
    print(v.name,fps,cap.get(7),flush=True)
    scores=[]
    n=0
    while cap.grab():
        if n%step==0:
            a=c.resize(cap.retrieve()[1],(72,128))
            h=c.calcHist([a],[0,1,2],None,[8]*3,[0,256]*3).flatten()/9216
            if n:
                scores.append((float(.5*np.abs(h-last).sum()+c.absdiff(a,b).mean()/160),n))
            last,b=h,a
        n+=1
    assert n and abs(n-cap.get(7))<2, (n,cap.get(7))
    cap.release()
    Path('work/'+v.stem[:2]+'.json').write_text(json.dumps([fps,n,scores]))
    print(v.stem,[sum(s>t for s,i in scores) for t in [.35,.5,.65,.8]],flush=True)



def sample(v,t):
    k=v.name[:2]
    fps,n,scores=json.loads(Path('work/'+k+'.json').read_text())
    bounds=[0,n]
    for s,i in sorted(scores,reverse=True):
        if s<t: break
        if min(abs(i-j) for j in bounds)>=.32*fps: bounds.append(i)
    bounds.sort()
    cap=c.VideoCapture(str(v),c.CAP_FFMPEG,[c.CAP_PROP_N_THREADS,2,c.CAP_PROP_OPEN_TIMEOUT_MSEC,240000,c.CAP_PROP_READ_TIMEOUT_MSEC,240000])
    records=[]
    pos=0
    for j,(a,b) in enumerate(zip(bounds,bounds[1:]),1):
        mid=(a+b)//2
        while pos<=mid:
            assert cap.grab()
            pos+=1
        name=f'{k}_{j:02}'
        im=c.resize(cap.retrieve()[1],(480,854),interpolation=c.INTER_AREA)
        assert c.imwrite(str(frames/(name+'.jpg')),im,[1,96])
        assert c.imwrite('work/r'+name+'.jpg',c.resize(im,(108,192),interpolation=c.INTER_AREA))
        records.append(dict(id=name,video=v.name,start_frame=a,end_exclusive=b,fps=fps,timestamp_s=round(mid/fps,4),length_s=round((b-a)/fps,4)))
    cap.release()
    Path('work/'+k+'shots.json').write_text(json.dumps(records))
    print(k,len(records),flush=True)


threshold=.56


import subprocess,time
def ram():
    while True:
        p=subprocess.run(['powershell.exe','-NoProfile','-Command','(Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory'],capture_output=True)
        if not p.stdout.strip().isdigit() or int(p.stdout)>=3145728: return
        time.sleep(60)
def preview(v):
    cap=c.VideoCapture(str(v),c.CAP_FFMPEG,[c.CAP_PROP_N_THREADS,1])
    try:
        for j in range(6):
            cap.set(1,int(cap.get(7)*(j+.5)/6))
            ok,a=cap.read()
            assert ok
            assert c.imwrite('work/p'+v.name[:2]+str(j)+'.jpg',c.resize(a,(90,160),interpolation=c.INTER_AREA))
    finally: cap.release()
if len(sys.argv)>1 and sys.argv[1] in ('preview','prepare'):
    for v in videos:
        k=v.name[:2]
        if k not in sys.argv[2:]: continue
        ram()
        print(k,flush=True)
        if sys.argv[1]=='preview': preview(v)
        else:
            if not Path('work/'+k+'.json').exists(): detect(v)
            sample(v,threshold)


